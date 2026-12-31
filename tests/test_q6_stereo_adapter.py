import numpy as np
import pytest

from src.q6_stereo_adapter import (
    MiddleburyCalibration, bilinear_sample_rgb, build_stereo_candidate_pairs,
    candidate_match_targets, decode_q6_scalar, dual_frame_coordinates,
    encode_stereo_correspondences, pinhole_rays, read_middlebury_calibration,
    soft_q6_state_probabilities,
    q6_stereo_model_forward, q6_fano_posterior_features,
    pool_q6_stereo_fano_features, middlebury_right_coordinates,
    middlebury_depth_from_disparity,
)


def calibration():
    K0 = np.array([[100.0, 0, 50], [0, 100.0, 40], [0, 0, 1]])
    K1 = np.array([[100.0, 0, 52], [0, 100.0, 40], [0, 0, 1]])
    return MiddleburyCalibration(K0, K1, doffs=2.0, baseline=100.0, width=100, height=80, ndisp=32)


def test_calib_txt_parser(tmp_path):
    p = tmp_path / "calib.txt"
    p.write_text("cam0=[100 0 50; 0 100 40; 0 0 1]\ncam1=[100 0 52; 0 100 40; 0 0 1]\ndoffs=2\nbaseline=100\nwidth=100\nheight=80\nndisp=32\ndyavg=0.25\ndymax=1.5\n")
    c = read_middlebury_calibration(p)
    assert np.allclose(c.cam0, calibration().cam0)
    assert np.allclose(c.cam1, calibration().cam1)
    assert c.ndisp == 32 and c.width == 100
    assert c.dyavg == 0.25 and c.dymax == 1.5


def test_pinhole_rays_are_unit_and_centered():
    c = calibration()
    rays = pinhole_rays(np.array([[50, 40], [52, 40]]), c.cam0)
    assert np.allclose(np.linalg.norm(rays, axis=1), 1.0)
    assert np.allclose(rays[0], [0, 0, 1])


def test_soft_q6_probabilities_are_normalized_and_continuous():
    l = np.array([[0.2, -0.3, 0.9], [0.21, -0.3, 0.9]])
    r = np.array([[-0.1, 0.4, 0.8], [-0.1, 0.4, 0.8]])
    p = soft_q6_state_probabilities(l, r, temperature=0.15)
    assert p.shape == (2, 64)
    assert np.all(p >= 0)
    assert np.allclose(p.sum(axis=1), 1.0)
    assert not np.allclose(p[0], p[1])


def test_stereo_adapter_keeps_continuous_ray_and_colour_features():
    c = calibration()
    L = np.array([[100, 110, 120], [100, 110, 120]], dtype=float)
    R = np.array([[98, 109, 119], [98, 109, 119]], dtype=float)
    lx = np.array([[50, 40], [51, 40]], dtype=float)
    rx = np.array([[48, 40], [49, 40]], dtype=float)
    features, p = encode_stereo_correspondences(L, R, lx, rx, c)
    assert features.shape == (2, 64, 18)
    assert p.shape == (2, 64)
    # Sum over states recovers the original unweighted descriptor.
    assert np.allclose(features[:, :, :17].sum(axis=1)[:, 9:12],
                       pinhole_rays(lx, c.cam0))
    assert np.allclose(features[:, :, 17], p)


def test_decoder_is_partition_of_unity():
    p = np.full((3, 64), 1 / 64)
    values = np.arange(3 * 64, dtype=float).reshape(3, 64)
    decoded = decode_q6_scalar(values, p)
    assert np.allclose(decoded, values.mean(axis=1))


def test_candidate_targets_support_imperfect_rectification():
    target = candidate_match_targets(
        np.array([10.0, 10.0]), np.array([10.0, 11.5]),
        gt_dy=np.array([0.0, 1.0]), candidate_dy=np.array([0.0, 1.0]),
        tolerance=1.0,
    )
    assert target.tolist() == [1.0, 0.0]


def test_rejects_mismatched_vertical_target():
    with pytest.raises(ValueError):
        candidate_match_targets(np.array([1.0]), np.array([1.0]), gt_dy=np.array([0.0]))


def test_bilinear_sampling_and_nonzero_vertical_candidate():
    image = np.zeros((4, 5, 3), dtype=np.uint8)
    for y in range(4):
        for x in range(5):
            image[y, x] = [x * 10, y * 20, x + y]
    sample, valid = bilinear_sample_rgb(image, np.array([[1.5, 1.5], [8, 2]]))
    assert valid.tolist() == [True, False]
    assert np.allclose(sample[0], [15, 30, 3])
    L, R, lx, rx, keep = build_stereo_candidate_pairs(
        image, image, np.array([[2.0, 2.0], [0.0, 0.0]]),
        np.array([[1.0, 1.0], [1.0, 0.0]])
    )
    assert keep.tolist() == [True, False]
    assert np.allclose(lx[0] - rx[0], [1.0, 1.0])


def test_model_forward_decodes_q6_state_scalar():
    class ConstantModel:
        def forward(self, x):
            return np.ones((x.shape[0], 64, 1), dtype=float) * 3.5
    posterior = np.full((2, 64), 1 / 64)
    features = np.zeros((2, 64, 18))
    assert np.allclose(q6_stereo_model_forward(ConstantModel(), features, posterior), 3.5)


def test_primal_dual_oblique_frame_preserves_pairing_exactly():
    E = np.array([[1.0, 0.0, -1.0],
                  [0.0, 1.0, -1.0],
                  [0.2, 0.2, 0.6]])
    left = np.array([[0.1, -0.2, 0.97], [-0.3, 0.1, 0.95]])
    right = np.array([[0.2, 0.1, 0.97], [0.1, -0.2, 0.97]])
    v, phi = dual_frame_coordinates(left, right, E)
    assert np.allclose(np.sum(v * phi, axis=1), np.sum(left * right, axis=1))
    posterior = soft_q6_state_probabilities(left, right, axis_frame=E)
    assert np.allclose(posterior.sum(axis=1), 1.0)


def test_rejects_non_oriented_or_singular_axis_frame():
    rays = np.array([[0.0, 0.0, 1.0]])
    with pytest.raises(ValueError):
        dual_frame_coordinates(rays, rays, np.diag([1.0, 1.0, -1.0]))
    with pytest.raises(ValueError):
        dual_frame_coordinates(rays, rays, np.zeros((3, 3)))


def test_soft_posterior_uses_canonical_interleaved_q6_state_order():
    # One nearly deterministic sign pattern: L=(+,-,+), R=(-,+,-).
    left = np.array([[0.8, -0.8, 0.8]])
    right = np.array([[-0.8, 0.8, -0.8]])
    p = soft_q6_state_probabilities(left, right, temperature=0.01)
    # Canonical bits are (X_L,X_R,Y_L,Y_R,Z_L,Z_R) = (1,0,0,1,1,0).
    expected_state = 1 | (1 << 3) | (1 << 4)
    assert int(np.argmax(p[0])) == expected_state
    assert p[0, expected_state] > 0.999


def test_soft_q6_posterior_maps_to_fourteen_fano_expectations():
    uniform = np.full((2, 64), 1 / 64)
    features = q6_fano_posterior_features(uniform)
    assert features.shape == (2, 14)
    assert np.allclose(features, 0.5)

    deterministic = np.zeros((1, 64))
    deterministic[0, 25] = 1.0  # (X_L,X_R,Y_L,Y_R,Z_L,Z_R)=(1,0,0,1,1,0)
    fano = q6_fano_posterior_features(deterministic)
    expected = []
    left_bits, right_bits = (1, 0, 1), (0, 1, 0)
    for bits in (left_bits, right_bits):
        expected.extend([
            sum(((phi >> axis) & 1) * bits[axis] for axis in range(3)) % 2
            for phi in range(1, 8)
        ])
    assert np.array_equal(fano[0], np.asarray(expected, dtype=float))


def test_pooling_appends_fano_without_losing_continuous_descriptor():
    posterior = np.full((2, 64), 1 / 64)
    descriptor = np.arange(2 * 17, dtype=float).reshape(2, 17)
    state_features = np.zeros((2, 64, 18))
    state_features[:, :, :17] = posterior[:, :, None] * descriptor[:, None, :]
    state_features[:, :, 17] = posterior
    pooled = pool_q6_stereo_fano_features(state_features, posterior)
    assert pooled.shape == (2, 31)
    assert np.allclose(pooled[:, :17], descriptor)
    assert np.allclose(pooled[:, 17:], 0.5)


def test_expected_fano_features_intertwine_all_168_diagonal_gl32_actions():
    import itertools

    rng = np.random.default_rng(20261231)
    posterior = rng.dirichlet(np.ones(64), size=3)
    source_features = q6_fano_posterior_features(posterior)

    def apply_g(vector, columns):
        out = 0
        for axis, column in enumerate(columns):
            if (vector >> axis) & 1:
                out ^= column
        return out

    def transform_state(state, columns, exchange=False):
        bits = [(state >> i) & 1 for i in range(6)]
        left = bits[0] | (bits[2] << 1) | (bits[4] << 2)
        right = bits[1] | (bits[3] << 1) | (bits[5] << 2)
        new_left = apply_g(left, columns)
        new_right = apply_g(right, columns)
        if exchange:
            new_left, new_right = new_right, new_left
        out = 0
        for axis in range(3):
            out |= ((new_left >> axis) & 1) << (2 * axis)
            out |= ((new_right >> axis) & 1) << (2 * axis + 1)
        return out

    checked = 0
    for columns in itertools.product(range(1, 8), repeat=3):
        vectors = {
            (columns[0] if a else 0)
            ^ (columns[1] if b else 0)
            ^ (columns[2] if c else 0)
            for a, b, c in itertools.product((0, 1), repeat=3)
        }
        if len(vectors) != 8:
            continue
        for exchange in (False, True):
            transformed = np.zeros_like(posterior)
            for state in range(64):
                target = transform_state(state, columns, exchange)
                transformed[:, target] = posterior[:, state]
            actual = q6_fano_posterior_features(transformed)
            expected = np.empty_like(source_features)
            for channel in range(2):
                source_channel = channel ^ int(exchange)
                for covector in range(1, 8):
                    pulled_back = sum(
                        ((covector & columns[axis]).bit_count() & 1) << axis
                        for axis in range(3)
                    )
                    expected[:, channel * 7 + covector - 1] = (
                        source_features[:, source_channel * 7 + pulled_back - 1]
                    )
            assert np.allclose(actual, expected, atol=1e-12)
            checked += 1
    assert checked == 336



def test_middlebury_doffs_is_used_for_depth_not_pixel_correspondence():
    c = calibration()
    left_xy = np.array([[100.0, 40.0], [200.0, 80.0]])
    disparity = np.array([10.0, 25.0])
    dy = np.array([0.5, -0.25])
    right_xy = middlebury_right_coordinates(left_xy, disparity, dy)
    assert np.allclose(right_xy, [[90.0, 39.5], [175.0, 80.25]])
    # doffs=2 changes depth but must not shift the right-image coordinates.
    depth = middlebury_depth_from_disparity(disparity, c)
    assert np.allclose(depth, 100.0 * 100.0 / (disparity + 2.0))
    c_without_offset = MiddleburyCalibration(c.cam0, c.cam1, doffs=0.0, baseline=100.0)
    assert np.array_equal(
        middlebury_right_coordinates(left_xy, disparity, dy),
        right_xy,
    )
    assert not np.allclose(depth, middlebury_depth_from_disparity(disparity, c_without_offset))


def test_middlebury_correspondence_rejects_nonfinite_or_mismatched_inputs():
    with pytest.raises(ValueError):
        middlebury_right_coordinates(np.zeros((2, 2)), np.zeros(1))
    with pytest.raises(ValueError):
        middlebury_right_coordinates(np.zeros((1, 2)), np.array([np.nan]))

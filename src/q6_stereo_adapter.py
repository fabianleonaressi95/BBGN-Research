"""Continuous binocular observations lifted softly to the 64 Q6 states.

The six bits are sign sectors in canonical interleaved order
(X_L, X_R, Y_L, Y_R, Z_L, Z_R). The blocked pair (v, phi) is mapped to this order. Rectified Middlebury camera rays share aligned axes;
the right ray is lowered by the Euclidean metric and expressed in the dual
basis. A configurable oriented primal frame E gives v=E^-1 r_L and
phi=E^T r_R, preserving the continuous pairing exactly. This is not a
coordinate-free identification V ~= V* for arbitrary stereo rigs.

Continuous rays, RGB observations, photometric residuals and candidate
displacements remain in every state feature. The 64-state assignment is a
soft partition of unity, not hard binarization of the image data.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import re
import numpy as np

@dataclass(frozen=True)
class MiddleburyCalibration:
    cam0: np.ndarray
    cam1: np.ndarray
    doffs: float | None = None
    baseline: float | None = None
    width: int | None = None
    height: int | None = None
    ndisp: int | None = None
    dyavg: float | None = None
    dymax: float | None = None


def _parse_matrix(text: str, key: str) -> np.ndarray:
    match = re.search(rf"(?m)^\s*{re.escape(key)}\s*=\s*\[([^\]]+)\]", text)
    if match is None:
        raise ValueError(f"missing {key} matrix in calib.txt")
    rows = []
    for row in match.group(1).split(";"):
        values = [float(x) for x in row.split()]
        if len(values) != 3:
            raise ValueError(f"{key} must be a 3x3 matrix")
        rows.append(values)
    matrix = np.asarray(rows, dtype=float)
    if matrix.shape != (3, 3) or not np.all(np.isfinite(matrix)):
        raise ValueError(f"invalid {key} matrix")
    if abs(np.linalg.det(matrix)) < 1e-12:
        raise ValueError(f"{key} matrix must be invertible")
    return matrix


def read_middlebury_calibration(path: str | Path) -> MiddleburyCalibration:
    text = Path(path).read_text(encoding="utf-8")
    cam0, cam1 = _parse_matrix(text, "cam0"), _parse_matrix(text, "cam1")
    scalars = {}
    for key in ("doffs", "baseline", "width", "height", "ndisp", "dyavg", "dymax"):
        match = re.search(rf"(?m)^\s*{key}\s*=\s*([-+0-9.eE]+)", text)
        if match:
            value = float(match.group(1))
            scalars[key] = int(value) if key in ("width", "height", "ndisp") else value
    return MiddleburyCalibration(cam0, cam1, **scalars)


def middlebury_right_coordinates(
    left_xy: np.ndarray, disparity: np.ndarray,
    vertical_disparity: np.ndarray | None = None,
) -> np.ndarray:
    """Map left pixels to right pixels using Middlebury's PFM disparity convention.

    The PFM disparity is d = u_L - u_R. Therefore u_R = u_L - d.
    Likewise, for dy = v_L - v_R, v_R = v_L - dy. The principal-point
    offset doffs is NOT added to image coordinates; it is used only in
    Z = baseline * fx / (d + doffs).
    """
    xy = np.asarray(left_xy, dtype=float)
    dx = np.asarray(disparity, dtype=float)
    if xy.ndim != 2 or xy.shape[1] != 2 or dx.shape != (len(xy),):
        raise ValueError("left_xy must be (N,2) and disparity must be (N,)")
    if not np.all(np.isfinite(xy)) or not np.all(np.isfinite(dx)):
        raise ValueError("coordinates and disparities must be finite")
    if vertical_disparity is None:
        dy = np.zeros(len(xy), dtype=float)
    else:
        dy = np.asarray(vertical_disparity, dtype=float)
        if dy.shape != (len(xy),) or not np.all(np.isfinite(dy)):
            raise ValueError("vertical_disparity must be finite with shape (N,)")
    return xy - np.column_stack((dx, dy))


def middlebury_depth_from_disparity(
    disparity: np.ndarray, calibration: MiddleburyCalibration,
) -> np.ndarray:
    """Convert PFM disparity to depth using Middlebury's d + doffs formula."""
    d = np.asarray(disparity, dtype=float)
    if calibration.baseline is None or calibration.doffs is None:
        raise ValueError("baseline and doffs are required for depth conversion")
    denominator = d + float(calibration.doffs)
    if not np.all(np.isfinite(d)) or np.any(denominator <= 0):
        raise ValueError("disparity + doffs must be finite and positive")
    return float(calibration.baseline) * float(calibration.cam0[0, 0]) / denominator


def pinhole_rays(pixel_xy: np.ndarray, intrinsic: np.ndarray) -> np.ndarray:
    """Map (...,2) pixel coordinates to unit bearing vectors in camera axes."""
    xy = np.asarray(pixel_xy, dtype=float)
    K = np.asarray(intrinsic, dtype=float)
    if xy.shape[-1] != 2 or K.shape != (3, 3):
        raise ValueError("pixel_xy must end in 2 and intrinsic must be 3x3")
    if not np.all(np.isfinite(xy)) or not np.all(np.isfinite(K)):
        raise ValueError("pixel coordinates and intrinsics must be finite")
    homogeneous = np.concatenate((xy, np.ones(xy.shape[:-1] + (1,))), axis=-1)
    rays = homogeneous @ np.linalg.inv(K).T
    norms = np.linalg.norm(rays, axis=-1, keepdims=True)
    if np.any(norms <= 1e-12):
        raise ValueError("cannot normalize a zero camera ray")
    return rays / norms


def dual_frame_coordinates(
    left_rays: np.ndarray, right_rays_common_frame: np.ndarray,
    axis_frame: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Return vector coordinates and dual covector coordinates in an oriented frame.

    If E has the primal basis vectors as columns, v=E^{-1}r_L and
    phi=E^T r_R after Euclidean lowering. Therefore phi^T v = r_R^T r_L
    exactly. E must be an oriented nonsingular 3x3 frame.
    """
    l = np.asarray(left_rays, dtype=float)
    r = np.asarray(right_rays_common_frame, dtype=float)
    E = np.eye(3) if axis_frame is None else np.asarray(axis_frame, dtype=float)
    if l.shape != r.shape or l.ndim != 2 or l.shape[1] != 3:
        raise ValueError("left and right rays must both have shape (N,3)")
    if E.shape != (3, 3) or not np.all(np.isfinite(E)):
        raise ValueError("axis_frame must be a finite 3x3 matrix")
    det = float(np.linalg.det(E))
    if det <= 1e-10:
        raise ValueError("axis_frame must be nonsingular and orientation-preserving")
    left_coordinates = l @ np.linalg.inv(E).T
    right_covector_coordinates = r @ E
    return left_coordinates, right_covector_coordinates


def soft_q6_state_probabilities(
    left_rays: np.ndarray, right_rays_common_frame: np.ndarray, *,
    temperature: float = 0.5, axis_frame: np.ndarray | None = None,
) -> np.ndarray:
    """Return P(q|rL,rR) in canonical interleaved Q6 vertex order, summing to one per pair.

    Each coordinate sign is a Bernoulli bit with sigmoid(x/temperature).
    The right ray is lowered by the common rectified Euclidean metric, then
    expressed in the dual basis. For primal basis E, coordinates are
    v=E^{-1}r_L and phi=E^T r_R; their continuous pairing is exactly preserved.
    """
    l = np.asarray(left_rays, dtype=float)
    r = np.asarray(right_rays_common_frame, dtype=float)
    if not np.all(np.isfinite(l)) or not np.all(np.isfinite(r)):
        raise ValueError("rays must be finite")
    l, r = dual_frame_coordinates(l, r, axis_frame)
    if not np.isfinite(temperature) or temperature <= 0:
        raise ValueError("temperature must be finite and positive")
    # Stable sigmoid; input is clipped only for numerical evaluation.
    pl = 1.0 / (1.0 + np.exp(-np.clip(l / temperature, -60.0, 60.0)))
    pr = 1.0 / (1.0 + np.exp(-np.clip(r / temperature, -60.0, 60.0)))
    # Canonical repository order is interleaved:
    # (X_L, X_R, Y_L, Y_R, Z_L, Z_R), not blocked (L_X,L_Y,L_Z,R_X,R_Y,R_Z).
    # Iterate canonical Q6 states so every downstream graph/Fano layer sees
    # exactly the same vertex index as neural_network.q6_geometry.bits_of.
    probs = np.empty((len(l), 64), dtype=float)
    for state in range(64):
        bits = tuple((state >> i) & 1 for i in range(6))
        weight = np.ones(len(l), dtype=float)
        for axis in range(3):
            pv = pl[:, axis]
            pp = pr[:, axis]
            weight *= pv if bits[2 * axis] else (1.0 - pv)
            weight *= pp if bits[2 * axis + 1] else (1.0 - pp)
        probs[:, state] = weight
    # Correct accumulated floating-point drift while preserving positivity.
    probs /= probs.sum(axis=1, keepdims=True)
    return probs


def encode_stereo_correspondences(
    left_rgb: np.ndarray, right_rgb: np.ndarray,
    left_xy: np.ndarray, right_xy: np.ndarray,
    calibration: MiddleburyCalibration, *,
    candidate_scale: float = 200.0, temperature: float = 0.5,
    axis_frame: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Encode N proposed correspondences as (N,64,18) features and P(q).

    Input RGB arrays are N x 3 uint8/float values in [0,255]. Coordinates are
    pixel (x,y) pairs. The feature channels are: weighted left RGB (3), right
    RGB (3), absolute RGB residual (3), left ray (3), right ray (3), candidate
    displacement dx/dy (2), and state posterior (1).
    """
    L, R = np.asarray(left_rgb, dtype=float), np.asarray(right_rgb, dtype=float)
    lx, rx = np.asarray(left_xy, dtype=float), np.asarray(right_xy, dtype=float)
    if L.ndim != 2 or L.shape[1] != 3 or R.shape != L.shape:
        raise ValueError("left_rgb and right_rgb must both have shape (N,3)")
    if lx.shape != (len(L), 2) or rx.shape != lx.shape:
        raise ValueError("left_xy and right_xy must both have shape (N,2)")
    if not np.all(np.isfinite(L)) or not np.all(np.isfinite(R)):
        raise ValueError("RGB values must be finite")
    if np.any((L < 0) | (L > 255) | (R < 0) | (R > 255)):
        raise ValueError("RGB values must lie in [0,255]")
    left_rays = pinhole_rays(lx, calibration.cam0)
    right_rays = pinhole_rays(rx, calibration.cam1)
    left_coordinates, right_covector_coordinates = dual_frame_coordinates(
        left_rays, right_rays, axis_frame
    )
    posterior = soft_q6_state_probabilities(
        left_rays, right_rays, temperature=temperature, axis_frame=axis_frame
    )
    if not np.isfinite(candidate_scale) or candidate_scale <= 0:
        raise ValueError("candidate_scale must be finite and positive")
    displacement = (lx - rx) / float(candidate_scale)
    descriptor = np.concatenate((
        L / 255.0, R / 255.0, np.abs(L - R) / 255.0,
        left_coordinates, right_covector_coordinates, displacement,
    ), axis=1)
    # 17 descriptor channels plus posterior channel = 18.
    features = np.concatenate((
        posterior[:, :, None] * descriptor[:, None, :],
        posterior[:, :, None],
    ), axis=2)
    return features, posterior


def decode_q6_scalar(state_values: np.ndarray, posterior: np.ndarray) -> np.ndarray:
    """Posterior barycentre: (N,64[,C]) -> (N[,C])."""
    values = np.asarray(state_values, dtype=float)
    probs = np.asarray(posterior, dtype=float)
    if values.ndim not in (2, 3) or values.shape[:2] != probs.shape or probs.ndim != 2 or probs.shape[1] != 64:
        raise ValueError("state_values must be (N,64[,C]) and posterior (N,64)")
    if not np.all(np.isfinite(values)) or not np.all(np.isfinite(probs)):
        raise ValueError("values and posterior must be finite")
    if np.any(probs < 0) or not np.allclose(probs.sum(axis=1), 1.0, atol=1e-8):
        raise ValueError("posterior rows must be probability distributions")
    return np.einsum("nq,nq...->n...", probs, values)


def candidate_match_targets(
    gt_dx: np.ndarray, candidate_dx: np.ndarray, *,
    gt_dy: np.ndarray | None = None, candidate_dy: np.ndarray | None = None,
    tolerance: float = 1.0,
) -> np.ndarray:
    """Binary candidate labels; caller supplies one consistent disparity sign convention."""
    gx, cx = np.asarray(gt_dx, dtype=float), np.asarray(candidate_dx, dtype=float)
    if gx.shape != cx.shape or not np.all(np.isfinite(gx)) or not np.all(np.isfinite(cx)):
        raise ValueError("horizontal GT and candidate disparities must be finite and same-shaped")
    if tolerance <= 0 or not np.isfinite(tolerance):
        raise ValueError("tolerance must be finite and positive")
    error2 = (gx - cx) ** 2
    if (gt_dy is None) != (candidate_dy is None):
        raise ValueError("provide both vertical GT and candidate disparity, or neither")
    if gt_dy is not None:
        gy, cy = np.asarray(gt_dy, dtype=float), np.asarray(candidate_dy, dtype=float)
        if gy.shape != gx.shape or cy.shape != gx.shape or not np.all(np.isfinite(gy)) or not np.all(np.isfinite(cy)):
            raise ValueError("vertical GT and candidate disparities must be finite and same-shaped")
        error2 += (gy - cy) ** 2
    return (np.sqrt(error2) <= tolerance).astype(np.float32)


def bilinear_sample_rgb(image: np.ndarray, pixel_xy: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Bilinearly sample an RGB image; return samples and an in-bounds mask."""
    img = np.asarray(image)
    xy = np.asarray(pixel_xy, dtype=float)
    if img.ndim != 3 or img.shape[2] != 3 or xy.ndim != 2 or xy.shape[1] != 2:
        raise ValueError("image must be HxWx3 and pixel_xy must be Nx2")
    if not np.all(np.isfinite(xy)):
        raise ValueError("pixel coordinates must be finite")
    h, w, _ = img.shape
    valid = ((xy[:, 0] >= 0) & (xy[:, 0] <= w - 1) &
             (xy[:, 1] >= 0) & (xy[:, 1] <= h - 1))
    samples = np.zeros((len(xy), 3), dtype=float)
    ids = np.flatnonzero(valid)
    if ids.size:
        x, y = xy[ids, 0], xy[ids, 1]
        x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
        x1, y1 = np.minimum(x0 + 1, w - 1), np.minimum(y0 + 1, h - 1)
        ax, ay = (x - x0)[:, None], (y - y0)[:, None]
        top = (1 - ax) * img[y0, x0, :] + ax * img[y0, x1, :]
        bottom = (1 - ax) * img[y1, x0, :] + ax * img[y1, x1, :]
        samples[ids] = (1 - ay) * top + ay * bottom
    return samples, valid


def build_stereo_candidate_pairs(
    left_image: np.ndarray, right_image: np.ndarray,
    left_xy: np.ndarray, candidate_displacements: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Sample candidate correspondences using (dx,dy) = left_pixel - right_pixel.

    This explicitly supports nonzero vertical disparity in imperfectly
    rectified pairs. Returns only in-bounds samples plus the original-row mask.
    """
    points = np.asarray(left_xy, dtype=float)
    disp = np.asarray(candidate_displacements, dtype=float)
    if points.ndim != 2 or points.shape[1] != 2 or disp.shape != points.shape:
        raise ValueError("left_xy and candidate_displacements must both be Nx2")
    left_rgb, valid_left = bilinear_sample_rgb(left_image, points)
    right_xy = points - disp
    right_rgb, valid_right = bilinear_sample_rgb(right_image, right_xy)
    valid = valid_left & valid_right
    return left_rgb[valid], right_rgb[valid], points[valid], right_xy[valid], valid


def q6_stereo_model_forward(model, state_features: np.ndarray,
                            posterior: np.ndarray) -> np.ndarray:
    """Apply a trained Q6 state model and decode its scalar output per pair."""
    state_output = model.forward(state_features)
    if state_output.ndim != 3 or state_output.shape[2] != 1:
        raise ValueError("stereo matching head must return shape (N,64,1)")
    return decode_q6_scalar(state_output, posterior)


def q6_fano_posterior_features(posterior: np.ndarray) -> np.ndarray:
    """Map a soft canonical Q6 posterior to 14 expected Fano evaluations.

    Output order is seven nonzero covectors on L, followed by seven on R.
    For each covector phi, the feature is P(phi(u)=1) under the posterior.
    This is the exact linear expectation of the Fano simplex evaluation map;
    it does not replace the posterior by a hard state.
    """
    probs = np.asarray(posterior, dtype=float)
    if probs.ndim != 2 or probs.shape[1] != 64:
        raise ValueError("posterior must have shape (N,64)")
    if not np.all(np.isfinite(probs)) or np.any(probs < 0):
        raise ValueError("posterior must be finite and nonnegative")
    if not np.allclose(probs.sum(axis=1), 1.0, atol=1e-8):
        raise ValueError("posterior rows must sum to one")
    states = np.arange(64, dtype=np.int64)
    result = np.empty((len(probs), 14), dtype=float)
    for channel in range(2):
        for covector in range(1, 8):
            parity = np.zeros(64, dtype=np.int8)
            for axis in range(3):
                if (covector >> axis) & 1:
                    parity ^= ((states >> (2 * axis + channel)) & 1).astype(np.int8)
            result[:, channel * 7 + covector - 1] = probs[:, parity == 1].sum(axis=1)
    return result


def pool_q6_stereo_fano_features(
    state_features: np.ndarray, posterior: np.ndarray
) -> np.ndarray:
    """Pool (N,64,18) stereo observations and append 14 soft Fano features.

    The first 17 channels are posterior-weighted descriptors, so summing over
    states recovers the continuous observation descriptor. The final state
    channel is the posterior itself and is deliberately not pooled as a feature.
    Output shape is (N,31): 17 continuous binocular descriptors + 14 Fano
    evaluation probabilities.
    """
    features = np.asarray(state_features, dtype=float)
    probs = np.asarray(posterior, dtype=float)
    if features.ndim != 3 or features.shape[1:] != (64, 18):
        raise ValueError("state_features must have shape (N,64,18)")
    if probs.shape != features.shape[:2]:
        raise ValueError("posterior must have shape (N,64)")
    if not np.all(np.isfinite(features)):
        raise ValueError("state_features must be finite")
    descriptor = features[:, :, :17].sum(axis=1)
    fano = q6_fano_posterior_features(probs)
    return np.concatenate((descriptor, fano), axis=1)

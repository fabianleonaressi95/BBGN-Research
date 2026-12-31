import itertools
import numpy as np
import pytest

from src.q6_fano_mpnn import (
    Q6FanoEncoder, Q6FanoMPNN, f2_pairing, fano_incidence_matrix,
    permute_state_features, synthetic_incidence_target,
)


def test_fano_incidence_is_7_by_7_three_regular():
    N = fano_incidence_matrix()
    assert N.shape == (7, 7)
    assert np.array_equal(N.sum(axis=0), np.full(7, 3))
    assert np.array_equal(N.sum(axis=1), np.full(7, 3))
    assert np.array_equal(N @ N.T, 2*np.eye(7) + np.ones((7, 7)))


def test_encoder_shapes_and_six_direction_metric():
    x = np.random.default_rng(1).normal(size=(5, 64, 2))
    z = Q6FanoEncoder().encode(x)
    assert z.raw.shape == (5, 64, 2)
    assert z.metric_by_direction.shape == (5, 64, 6, 2)
    assert z.metric.shape == (5, 64, 2)
    assert z.incident.shape == z.nonincident.shape == x.shape
    assert np.all(z.incident[:, :8, :] == 0)
    assert np.all(z.nonincident[:, :8, :] == 0)


def test_equivariance_under_all_six_simultaneous_axis_permutations():
    rng = np.random.default_rng(22)
    x = rng.normal(size=(3, 64, 2))
    encoder = Q6FanoEncoder()
    base = encoder.encode(x)
    for p in itertools.permutations(range(3)):
        xp = permute_state_features(x, p)
        zp = encoder.encode(xp)
        assert np.allclose(zp.metric, permute_state_features(base.metric, p))
        assert np.allclose(zp.incident, permute_state_features(base.incident, p))
        assert np.allclose(zp.nonincident, permute_state_features(base.nonincident, p))


def test_trainable_layer_output_and_metric_ablation_shapes():
    x = np.random.default_rng(3).normal(size=(4, 64, 2))
    full = Q6FanoMPNN(2, 5, seed=4).forward(x)
    metric = Q6FanoMPNN(2, 5, include_fano=False, seed=4).forward(x)
    assert full.shape == metric.shape == (4, 64, 5)
    assert np.all(full >= 0) and np.all(metric >= 0)


def test_synthetic_incidence_task_is_fano_separable():
    rng = np.random.default_rng(31)
    train = rng.normal(size=(256, 64, 1))
    test = rng.normal(size=(64, 64, 1))
    y_train = synthetic_incidence_target(train)
    y_test = synthetic_incidence_target(test)
    encoder = Q6FanoEncoder()
    x_train = encoder.encode(train)
    x_test = encoder.encode(test)
    # Exact Fano message is an explicit feature; this is a controlled
    # structural sanity benchmark, not a natural-image performance claim.
    design = x_train.concatenate(include_fano=True).reshape(-1, 4)
    target = y_train.reshape(-1, 1)
    w = np.linalg.solve(design.T @ design + 1e-6*np.eye(4),
                        design.T @ target)
    pred = x_test.concatenate(include_fano=True) @ w
    mse = np.mean((pred - y_test)**2)
    assert mse < 1e-8


def test_rejects_bad_feature_shapes():
    with pytest.raises(ValueError):
        Q6FanoEncoder().encode(np.zeros((64, 1)))

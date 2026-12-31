import itertools
import random

import pytest

from src.q6_fano_stereo import fano_orbit_linear


def transform(features, permutation, exchange=False):
    out = [0.0] * 14
    for channel in range(2):
        source_channel = channel ^ int(exchange)
        for point in range(7):
            out[channel * 7 + permutation[point]] = features[source_channel * 7 + point]
    return tuple(out)


def test_four_orbit_fano_map_commutes_with_all_point_permutations_and_channel_swap():
    rng = random.Random(20261231)
    features = tuple(rng.uniform(-1, 1) for _ in range(14))
    weights = (0.7, -0.2, 0.35, 0.1)
    bias = 0.13
    base = fano_orbit_linear(features, weights, bias)
    checks = 0
    for permutation in itertools.permutations(range(7)):
        for exchange in (False, True):
            lhs = fano_orbit_linear(transform(features, permutation, exchange), weights, bias)
            rhs = transform(base, permutation, exchange)
            assert lhs == pytest.approx(rhs, abs=1e-12)
            checks += 1
    assert checks == 10080


def test_torch_fano_stereo_head_shapes_and_gradients():
    torch = pytest.importorskip("torch")
    from src.q6_fano_stereo import FanoOrbitLinear, Q6FanoStereoHead

    layer = FanoOrbitLinear()
    head = Q6FanoStereoHead(hidden=16)
    x = torch.randn(8, 14, requires_grad=True)
    y = layer(x)
    assert y.shape == (8, 14)
    pooled = torch.randn(8, 31)
    scores = head(pooled)
    assert scores.shape == (8,)
    scores.square().mean().backward()
    assert head.fano.orbit_weights.grad is not None
    assert torch.isfinite(head.fano.orbit_weights.grad).all()
    assert head.readout[0].weight.grad is not None

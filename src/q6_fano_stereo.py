"""Fano-equivariant stereo scoring head for soft continuous Q6 observations.

The 14-dimensional input is the expected Fano evaluation map extracted from
the canonical interleaved Q6 posterior. The four-orbit core is exactly
equivariant to a common permutation of the seven Fano points in both channels
and to global channel exchange. The final ordered-view readout is task-specific
and is not claimed to be channel-exchange invariant.
"""
from __future__ import annotations

from typing import Sequence


def fano_orbit_linear(
    features: Sequence[float], orbit_weights: Sequence[float], bias: float = 0.0
) -> tuple[float, ...]:
    """Apply the exact four-orbit paired-Fano linear intertwiner."""
    x = tuple(float(v) for v in features)
    w = tuple(float(v) for v in orbit_weights)
    if len(x) != 14 or len(w) != 4:
        raise ValueError("expected fourteen features and four orbit weights")
    out = []
    for channel in range(2):
        own = x[channel * 7:(channel + 1) * 7]
        other = x[(1 - channel) * 7:(2 - channel) * 7]
        own_sum, other_sum = sum(own), sum(other)
        for point in range(7):
            out.append(
                w[0] * own[point]
                + w[1] * (own_sum - own[point])
                + w[2] * other[point]
                + w[3] * (other_sum - other[point])
                + float(bias)
            )
    return tuple(out)


try:
    import torch
    from torch import nn

    class FanoOrbitLinear(nn.Module):
        """Four trainable orbit weights and one shared bias."""
        def __init__(self) -> None:
            super().__init__()
            self.orbit_weights = nn.Parameter(torch.tensor([1., 0., 0., 0.]))
            self.bias = nn.Parameter(torch.zeros(()))

        def forward(self, features):
            if features.shape[-1] != 14:
                raise ValueError("expected (...,14) paired Fano features")
            x = features.reshape(*features.shape[:-1], 2, 7)
            own_sum = x.sum(dim=-1, keepdim=True)
            other = x.flip(dims=(-2,))
            other_sum = other.sum(dim=-1, keepdim=True)
            a, b, c, d = self.orbit_weights.unbind()
            y = a * x + b * (own_sum - x) + c * other + d * (other_sum - other) + self.bias
            return y.reshape(*features.shape[:-1], 14)


    class Q6FanoStereoHead(nn.Module):
        """Candidate match scorer: 17 continuous descriptors + soft Fano core."""
        def __init__(self, hidden: int = 32) -> None:
            super().__init__()
            self.fano = FanoOrbitLinear()
            self.readout = nn.Sequential(
                nn.Linear(19, hidden),
                nn.GELU(),
                nn.Linear(hidden, 1),
            )

        def forward(self, pooled_features):
            if pooled_features.shape[-1] != 31:
                raise ValueError("expected (N,31): 17 descriptors + 14 Fano features")
            descriptor = pooled_features[..., :17]
            fano = self.fano(pooled_features[..., 17:])
            fano_summary = fano.reshape(*fano.shape[:-1], 2, 7).mean(dim=-1)
            return self.readout(torch.cat((descriptor, fano_summary), dim=-1)).squeeze(-1)

except ImportError:  # pragma: no cover - optional PyTorch dependency
    class FanoOrbitLinear:  # type: ignore[no-redef]
        def __init__(self) -> None:
            raise ImportError("PyTorch is required for FanoOrbitLinear")

    class Q6FanoStereoHead:  # type: ignore[no-redef]
        def __init__(self, hidden: int = 32) -> None:
            raise ImportError("PyTorch is required for Q6FanoStereoHead")

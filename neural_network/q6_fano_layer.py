"""Fixed Q6-to-Fano encoder and exact Fano-equivariant real feature layer.

The binary encoder is a lookup of the exact GF(2) evaluation map.
The real-valued linear layer is the most general linear map commuting with
the diagonal GL(3,2) action on the two Fano blocks and global channel exchange.
PyTorch is optional for the repository's dependency-free algebraic tests.
"""
from __future__ import annotations

from typing import Iterable, Sequence

from neural_network.q6_fano_equivariance import q6_to_fano

FANO_FEATURES = 14
Q6_BITS = 6


def fano_orbit_linear(
    features: Iterable[float],
    weights: Sequence[float],
    bias: float = 0.0,
) -> tuple[float, ...]:
    """Apply the four-orbit linear intertwiner to one 14-feature vector.

    Orbit classes for ordered input/output coordinate pairs are:
      0: same channel, same Fano point;
      1: same channel, different Fano point;
      2: opposite channel, same Fano point;
      3: opposite channel, different Fano point.
    """
    x = tuple(features)
    w = tuple(weights)
    if len(x) != FANO_FEATURES:
        raise ValueError("expected fourteen paired Fano features")
    if len(w) != 4:
        raise ValueError("exactly four orbit weights are required")
    out = []
    for channel in range(2):
        own = x[channel * 7:(channel + 1) * 7]
        other = x[(1 - channel) * 7:(2 - channel) * 7]
        own_total = sum(own)
        other_total = sum(other)
        for point in range(7):
            value = (
                w[0] * own[point]
                + w[1] * (own_total - own[point])
                + w[2] * other[point]
                + w[3] * (other_total - other[point])
                + bias
            )
            out.append(value)
    return tuple(out)


def q6_state_table() -> tuple[tuple[int, ...], ...]:
    """Rows are J(q) for all 64 Q6 states, in integer state order."""
    rows = []
    for state in range(64):
        q = tuple((state >> i) & 1 for i in range(6))
        # Module bit order is interleaved; convert to channel order.
        channel_order = (q[0], q[2], q[4], q[1], q[3], q[5])
        rows.append(q6_to_fano(channel_order))
    return tuple(rows)


try:
    import torch
    from torch import nn

    class Q6FanoEncoder(nn.Module):
        """Fixed lookup lift from binary Q6 states or 64-state distributions."""

        def __init__(self) -> None:
            super().__init__()
            table = torch.tensor(q6_state_table(), dtype=torch.float32)
            self.register_buffer("evaluation_table", table)

        def forward(self, value):
            if value.shape[-1] == Q6_BITS:
                if torch.any((value != 0) & (value != 1)):
                    raise ValueError("Q6FanoEncoder expects binary six-bit states")
                powers = torch.tensor(
                    (1, 2, 4, 8, 16, 32),
                    dtype=torch.long,
                    device=value.device,
                )
                indices = (value.to(torch.long) * powers).sum(dim=-1)
                return self.evaluation_table[indices]
            if value.shape[-1] == 64:
                # A probability/logit-derived distribution over the 64 states.
                return value @ self.evaluation_table
            raise ValueError("input must end in six bits or 64 state weights")


    class FanoEquivariantLinear(nn.Module):
        """Five-parameter linear intertwiner for diag(GL(3,2)) x channel C2."""

        def __init__(self) -> None:
            super().__init__()
            self.orbit_weights = nn.Parameter(torch.tensor((1.0, 0.0, 0.0, 0.0)))
            self.bias = nn.Parameter(torch.zeros(()))

        def forward(self, value):
            if value.shape[-1] != FANO_FEATURES:
                raise ValueError("FanoEquivariantLinear expects fourteen features")
            x = value.reshape(*value.shape[:-1], 2, 7)
            other = x.flip(dims=(-2,))
            own_other_sum = x.sum(dim=-1, keepdim=True) - x
            cross_other_sum = other.sum(dim=-1, keepdim=True) - other
            w = self.orbit_weights
            result = (
                w[0] * x
                + w[1] * own_other_sum
                + w[2] * other
                + w[3] * cross_other_sum
                + self.bias
            )
            return result.reshape(*value.shape[:-1], FANO_FEATURES)


    class Q6FanoEquivariantBlock(nn.Module):
        """Fixed Q6/Fano lift followed by an exactly equivariant real layer."""

        def __init__(self) -> None:
            super().__init__()
            self.encoder = Q6FanoEncoder()
            self.linear = FanoEquivariantLinear()

        def forward(self, value):
            return torch.nn.functional.gelu(self.linear(self.encoder(value)))

except ImportError:  # pragma: no cover - exercised only without optional PyTorch
    class Q6FanoEncoder:  # type: ignore[no-redef]
        def __init__(self) -> None:
            raise ImportError("PyTorch is required for Q6FanoEncoder")

    class FanoEquivariantLinear:  # type: ignore[no-redef]
        def __init__(self) -> None:
            raise ImportError("PyTorch is required for FanoEquivariantLinear")

    class Q6FanoEquivariantBlock:  # type: ignore[no-redef]
        def __init__(self) -> None:
            raise ImportError("PyTorch is required for Q6FanoEquivariantBlock")

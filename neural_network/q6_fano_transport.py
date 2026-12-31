"""Flat-transport finite-difference block on the canonical Q6/Fano bundle.

The six Q6 edge directions are the three named Cartesian axes in two
hemispheric channels. Fibres use one fixed global Fano frame, so edge
parallel transport is exactly the identity. The resulting summed covariant
difference is equivariant under named-axis permutations S3 and global
hemisphere exchange C2. This module does not claim equivariance under the
full GL(3,2) action on the six edge labels.
"""
from __future__ import annotations

from itertools import permutations
from typing import Sequence

from neural_network.q6_fano_layer import FANO_FEATURES, fano_orbit_linear
from neural_network.q6_geometry import N_STATES, bits_of, state_of

N_DIRECTIONS = 6


def q6_axis_channel_action(state: int, axis_permutation: Sequence[int],
                           exchange_channels: bool = False) -> int:
    """Apply a named-axis permutation and optional global L/R exchange."""
    if sorted(axis_permutation) != [0, 1, 2]:
        raise ValueError("axis_permutation must be a permutation of (0,1,2)")
    source = bits_of(state)
    target = [0] * 6
    for axis in range(3):
        for hemi in range(2):
            target[2 * axis_permutation[axis] + (hemi ^ int(exchange_channels))] = (
                source[2 * axis + hemi]
            )
    return state_of(target)


def fano_feature_action(features: Sequence[float], axis_permutation: Sequence[int],
                        exchange_channels: bool = False) -> tuple[float, ...]:
    """Induced permutation on the two seven-point Fano feature blocks."""
    if len(features) != FANO_FEATURES:
        raise ValueError("expected fourteen paired Fano features")
    if sorted(axis_permutation) != [0, 1, 2]:
        raise ValueError("axis_permutation must be a permutation of (0,1,2)")
    # A covector phi on transformed coordinates pulls back to
    # psi[a] = phi[axis_permutation[a]] on the original coordinates.
    def transform_covector(phi: int) -> int:
        psi = 0
        for axis in range(3):
            if (phi >> axis) & 1:
                psi |= 1 << axis_permutation[axis]
        return psi

    out = [0.0] * FANO_FEATURES
    for channel in range(2):
        source_channel = channel ^ int(exchange_channels)
        for target_phi in range(1, 8):
            old_phi = transform_covector(target_phi)
            out[channel * 7 + target_phi - 1] = float(
                features[source_channel * 7 + old_phi - 1]
            )
    return tuple(out)


def flat_parallel_transport(features: Sequence[float]) -> tuple[float, ...]:
    """Transport between adjacent Q6 fibres in the fixed global Fano frame.

    The canonical frame is shared by all vertices; hence every edge transport
    matrix is exactly I_14. Returning a copy makes this identity explicit.
    """
    if len(features) != FANO_FEATURES:
        raise ValueError("expected fourteen Fano features")
    return tuple(float(value) for value in features)


def q6_covariant_difference(signal: Sequence[Sequence[float]]) -> tuple[
    tuple[float, ...], ...
]:
    """Sum six oriented edge differences after exact flat transport.

    For each state q and direction k, the oriented edge is q -> q xor 2^k.
    The covariant difference is transported_signal(q xor e_k)-signal(q);
    transport is I_14 in the canonical Fano frame. The sum is normalized by 6.
    """
    if len(signal) != N_STATES or any(len(row) != FANO_FEATURES for row in signal):
        raise ValueError("signal must have shape (64,14)")
    rows = []
    for state in range(N_STATES):
        base = tuple(float(v) for v in signal[state])
        total = [0.0] * FANO_FEATURES
        for direction in range(N_DIRECTIONS):
            neighbor = flat_parallel_transport(signal[state ^ (1 << direction)])
            for j in range(FANO_FEATURES):
                total[j] += neighbor[j] - base[j]
        rows.append(tuple(value / N_DIRECTIONS for value in total))
    return tuple(rows)


def q6_fano_transport_block(
    signal: Sequence[Sequence[float]],
    orbit_weights: Sequence[float],
    bias: float = 0.0,
    transport_strength: float = 1.0,
) -> tuple[tuple[float, ...], ...]:
    """Apply the exact four-orbit Fano map to signal + strength * covariant diff."""
    if len(signal) != N_STATES or any(len(row) != FANO_FEATURES for row in signal):
        raise ValueError("signal must have shape (64,14)")
    gradient = q6_covariant_difference(signal)
    return tuple(
        fano_orbit_linear(
            (float(v) + transport_strength * float(d)
             for v, d in zip(row, grad)),
            orbit_weights,
            bias,
        )
        for row, grad in zip(signal, gradient)
    )


def transform_q6_signal(signal: Sequence[Sequence[float]],
                         axis_permutation: Sequence[int],
                         exchange_channels: bool = False) -> tuple[tuple[float, ...], ...]:
    """Apply the induced node permutation and Fano-fibre permutation."""
    if len(signal) != N_STATES or any(len(row) != FANO_FEATURES for row in signal):
        raise ValueError("signal must have shape (64,14)")
    out = [None] * N_STATES
    for state in range(N_STATES):
        target = q6_axis_channel_action(state, axis_permutation, exchange_channels)
        out[target] = fano_feature_action(signal[state], axis_permutation,
                                          exchange_channels)
    return tuple(out)  # type: ignore[return-value]



try:
    import torch
    from torch import nn

    class Q6FanoTransportBlock(nn.Module):
        """Differentiable (batch,64,14) flat-transport Fano block.

        The only learned transport coefficient is a shared scalar. The edge
        transport itself remains the exact identity in the fixed global frame.
        """
        def __init__(self) -> None:
            super().__init__()
            neighbors = torch.tensor(
                [[state ^ (1 << direction) for direction in range(N_DIRECTIONS)]
                 for state in range(N_STATES)],
                dtype=torch.long,
            )
            self.register_buffer("neighbor_index", neighbors)
            self.transport_strength = nn.Parameter(torch.ones(()))
            from neural_network.q6_fano_layer import FanoEquivariantLinear
            self.fano = FanoEquivariantLinear()

        def forward(self, signal):
            if signal.shape[-2:] != (N_STATES, FANO_FEATURES):
                raise ValueError("expected (...,64,14) Q6 Fano sections")
            flat_indices = self.neighbor_index.reshape(-1)
            neighbors = signal.index_select(-2, flat_indices).reshape(
                *signal.shape[:-2], N_STATES, N_DIRECTIONS, FANO_FEATURES
            )
            covariant_difference = (neighbors - signal.unsqueeze(-2)).mean(dim=-2)
            return self.fano(signal + self.transport_strength * covariant_difference)

except ImportError:  # pragma: no cover - optional PyTorch dependency
    class Q6FanoTransportBlock:  # type: ignore[no-redef]
        def __init__(self) -> None:
            raise ImportError("PyTorch is required for Q6FanoTransportBlock")


def audit_named_frame_equivariance() -> dict[str, object]:
    """Exhaust all 12 named-frame symmetries on a deterministic asymmetric signal."""
    signal = tuple(
        tuple(((state + 3) * (j + 5) % 29 - 14) / 7.0 for j in range(FANO_FEATURES))
        for state in range(N_STATES)
    )
    weights = (0.7, -0.2, 0.35, 0.1)
    checks = 0
    for perm in permutations(range(3)):
        for exchange in (False, True):
            lhs = q6_fano_transport_block(
                transform_q6_signal(signal, perm, exchange), weights, 0.13, 0.4
            )
            rhs = transform_q6_signal(
                q6_fano_transport_block(signal, weights, 0.13, 0.4), perm, exchange
            )
            if any(abs(lhs[s][j] - rhs[s][j]) > 1e-10
                   for s in range(N_STATES) for j in range(FANO_FEATURES)):
                raise AssertionError((perm, exchange))
            checks += N_STATES * FANO_FEATURES
    return {
        "named_frame_group": "S3 x C2",
        "group_order": 12,
        "scalar_intertwining_checks": checks,
        "edge_directions": 6,
        "transport": "EXACT_IDENTITY_IN_FIXED_GLOBAL_FANO_FRAME",
        "equivariance": "EXACT_CERTIFICATE",
        "full_GL3_2_equivariance_of_six_edge_operator": "NOT_CLAIMED",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_named_frame_equivariance(), indent=2))

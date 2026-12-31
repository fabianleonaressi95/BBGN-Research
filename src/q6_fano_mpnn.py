"""Q6 metric + Fano-incidence message passing.

State convention is channel-major q = v | (phi << 3), with v,phi in F_2^3.
The six cube directions are kept typed in the intermediate metric messages.
The Fano branch uses the projective incidence relation phi(v)=0 on nonzero
vectors/covectors. This module is NumPy-only and deliberately claims S3
coordinate-permutation equivariance, not full GL(3,2) equivariance of the
combined Hamming-metric architecture.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
import numpy as np

N_STATES = 64
N_AXES = 3
N_DIRECTIONS = 6


def f2_pairing(v: int, phi: int) -> int:
    if not (0 <= v < 8 and 0 <= phi < 8):
        raise ValueError("v and phi must be 3-bit words")
    return (v & phi).bit_count() & 1


def fano_incidence_matrix() -> np.ndarray:
    """7x7 point-line incidence matrix, with rows/columns indexed 1..7."""
    return np.asarray(
        [[int(f2_pairing(v, phi) == 0) for phi in range(1, 8)]
         for v in range(1, 8)],
        dtype=float,
    )


def q6_edges_by_direction() -> tuple[tuple[tuple[int, int], ...], ...]:
    return tuple(
        tuple((q, q ^ (1 << direction))
              for q in range(N_STATES) if not (q & (1 << direction)))
        for direction in range(N_DIRECTIONS)
    )


def permute_state_axes(state: int, permutation: tuple[int, int, int]) -> int:
    """Apply the same coordinate permutation to v and phi."""
    if sorted(permutation) != [0, 1, 2]:
        raise ValueError("permutation must be a permutation of (0,1,2)")
    v, phi = state & 7, (state >> 3) & 7
    vp = sum(((v >> permutation[i]) & 1) << i for i in range(3))
    pp = sum(((phi >> permutation[i]) & 1) << i for i in range(3))
    return vp | (pp << 3)


def permute_state_features(x: np.ndarray,
                           permutation: tuple[int, int, int]) -> np.ndarray:
    """Relabel the 64 state axis by a simultaneous vector/covector S3 action."""
    arr = np.asarray(x)
    if arr.ndim < 2 or arr.shape[-2] != N_STATES:
        raise ValueError("state axis must be the penultimate axis of length 64")
    out = np.empty_like(arr)
    for state in range(N_STATES):
        out[..., permute_state_axes(state, permutation), :] = arr[..., state, :]
    return out


@dataclass(frozen=True)
class Q6FanoFeatures:
    raw: np.ndarray
    metric_by_direction: np.ndarray
    metric: np.ndarray
    incident: np.ndarray
    nonincident: np.ndarray

    def concatenate(self, include_fano: bool = True) -> np.ndarray:
        pieces = [self.raw, self.metric]
        if include_fano:
            pieces.extend((self.incident, self.nonincident))
        return np.concatenate(pieces, axis=-1)


class Q6FanoEncoder:
    """Fixed, geometry-defined Q6/Fano message-passing feature extractor."""

    def __init__(self) -> None:
        self.incidence = fano_incidence_matrix()
        self.direction_edges = q6_edges_by_direction()
        self._incident_points = tuple(
            tuple(phi for phi in range(1, 8) if self.incidence[v-1, phi-1])
            for v in range(1, 8)
        )
        self._incident_covectors = tuple(
            tuple(v for v in range(1, 8) if self.incidence[v-1, phi-1])
            for phi in range(1, 8)
        )
        self._nonincident_points = tuple(
            tuple(phi for phi in range(1, 8) if not self.incidence[v-1, phi-1])
            for v in range(1, 8)
        )
        self._nonincident_covectors = tuple(
            tuple(v for v in range(1, 8) if not self.incidence[v-1, phi-1])
            for phi in range(1, 8)
        )

    @staticmethod
    def _validate(x: np.ndarray) -> np.ndarray:
        arr = np.asarray(x, dtype=float)
        if arr.ndim != 3 or arr.shape[1] != N_STATES or arr.shape[2] < 1:
            raise ValueError("features must have shape (batch,64,channels>=1)")
        if not np.all(np.isfinite(arr)):
            raise ValueError("features must be finite")
        return arr

    def encode(self, x: np.ndarray) -> Q6FanoFeatures:
        arr = self._validate(x)
        batch, _, channels = arr.shape

        # Six typed Hamming directions, each with 32 undirected edges.
        directional = np.empty((batch, N_STATES, N_DIRECTIONS, channels))
        states = np.arange(N_STATES)
        for direction in range(N_DIRECTIONS):
            directional[:, :, direction, :] = arr[:, states ^ (1 << direction), :]
        metric = directional.mean(axis=2)

        incident = np.zeros_like(arr)
        nonincident = np.zeros_like(arr)
        for v in range(1, 8):
            for phi in range(1, 8):
                state = v | (phi << 3)
                if self.incidence[v-1, phi-1]:
                    p = arr[:, [v | (other << 3)
                                for other in self._incident_points[v-1]], :].mean(axis=1)
                    c = arr[:, [other | (phi << 3)
                                for other in self._incident_covectors[phi-1]], :].mean(axis=1)
                    incident[:, state, :] = 0.5 * (p + c)
                else:
                    p = arr[:, [v | (other << 3)
                                for other in self._nonincident_points[v-1]], :].mean(axis=1)
                    c = arr[:, [other | (phi << 3)
                                for other in self._nonincident_covectors[phi-1]], :].mean(axis=1)
                    nonincident[:, state, :] = 0.5 * (p + c)

        return Q6FanoFeatures(arr.copy(), directional, metric, incident, nonincident)


class Q6FanoMPNN:
    """One trainable shared-channel layer on top of the exact geometry encoder.

    The learnable maps mix channels, while all spatial aggregation is fixed by
    Q6 Hamming adjacency and Fano incidence. Set include_fano=False for the
    metric-only ablation with identical nonlinear/readout structure.
    """

    def __init__(self, in_channels: int, out_channels: int, *,
                 include_fano: bool = True, seed: int = 0,
                 activation: str = "relu") -> None:
        if in_channels < 1 or out_channels < 1:
            raise ValueError("channel dimensions must be positive")
        if activation not in ("relu", "linear"):
            raise ValueError("activation must be relu or linear")
        self.in_channels = in_channels
        self.out_channels = out_channels
        self.include_fano = include_fano
        self.activation = activation
        self.encoder = Q6FanoEncoder()
        rng = np.random.default_rng(seed)
        n_blocks = 4 if include_fano else 2
        scale = np.sqrt(2.0 / (n_blocks * in_channels))
        self.weight = rng.normal(0.0, scale, (n_blocks * in_channels, out_channels))
        self.bias = np.zeros(out_channels, dtype=float)

    def forward(self, x: np.ndarray) -> np.ndarray:
        arr = self.encoder._validate(x)
        if arr.shape[-1] != self.in_channels:
            raise ValueError("input channel count does not match layer")
        features = self.encoder.encode(arr).concatenate(self.include_fano)
        out = features @ self.weight + self.bias
        return np.maximum(out, 0.0) if self.activation == "relu" else out


def fit_ridge_readout(features: np.ndarray, targets: np.ndarray, *,
                      alpha: float = 1e-6) -> np.ndarray:
    """Fit a shared linear readout; samples and states are pooled as rows."""
    x = np.asarray(features, dtype=float)
    y = np.asarray(targets, dtype=float)
    if x.ndim != 3 or y.shape != x.shape[:2] + (1,):
        raise ValueError("features (B,64,C) and targets (B,64,1) required")
    if alpha < 0:
        raise ValueError("alpha must be nonnegative")
    design = x.reshape(-1, x.shape[-1])
    response = y.reshape(-1, 1)
    gram = design.T @ design
    return np.linalg.solve(gram + alpha * np.eye(gram.shape[0]),
                           design.T @ response)


def apply_readout(features: np.ndarray, weights: np.ndarray) -> np.ndarray:
    return np.asarray(features, dtype=float) @ np.asarray(weights, dtype=float)


def synthetic_incidence_target(x: np.ndarray) -> np.ndarray:
    """Held-out toy target: the Fano incident-neighbour message of each state."""
    return Q6FanoEncoder().encode(x).incident

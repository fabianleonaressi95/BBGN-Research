"""Finite Q6 geometry for the BBGN geometric-learning prototype.

Canonical bit order: (x_L, x_R, y_L, y_R, z_L, z_R).
Only exact finite combinatorics are asserted here. The cut-and-project
coordinates are a candidate numerical embedding, not a canonical icosahedral
projection and not an acceptance-window model set.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from math import sqrt
from typing import Iterable, Iterator

N_BITS = 6
N_STATES = 1 << N_BITS
AXES = ("X", "Y", "Z")
HEMISPHERES = ("L", "R")
BIT_LABELS = tuple(
    f"{axis}_{hemi}" for axis in AXES for hemi in HEMISPHERES
)
TAU = (1.0 + sqrt(5.0)) / 2.0
_GOLDEN_NORM = sqrt(1.0 + TAU * TAU)


@dataclass(frozen=True)
class Q6Node:
    state: int
    bits: tuple[int, int, int, int, int, int]
    physical: tuple[float, float, float]
    internal: tuple[float, float, float]


@dataclass(frozen=True)
class Q6Edge:
    source: int
    target: int
    bit_index: int
    label: str
    axis: str
    hemisphere: str


def bits_of(state: int) -> tuple[int, int, int, int, int, int]:
    if not 0 <= state < N_STATES:
        raise ValueError(f"Q6 state must be in [0, {N_STATES - 1}]")
    return tuple((state >> i) & 1 for i in range(N_BITS))  # type: ignore[return-value]


def state_of(bits: Iterable[int]) -> int:
    values = tuple(bits)
    if len(values) != N_BITS or any(v not in (0, 1) for v in values):
        raise ValueError("expected exactly six binary coordinates")
    return sum(int(v) << i for i, v in enumerate(values))


def paired_golden_projection(bits: Iterable[int]) -> tuple[
    tuple[float, float, float], tuple[float, float, float]
]:
    """Apply the pairwise orthogonal golden transform axis by axis."""
    q = tuple(bits)
    if len(q) != N_BITS or any(v not in (0, 1) for v in q):
        raise ValueError("expected six binary coordinates")
    physical, internal = [], []
    for axis_index in range(3):
        left, right = q[2 * axis_index], q[2 * axis_index + 1]
        physical.append((left + TAU * right) / _GOLDEN_NORM)
        internal.append((-TAU * left + right) / _GOLDEN_NORM)
    return tuple(physical), tuple(internal)  # type: ignore[return-value]


def make_node(state: int) -> Q6Node:
    bits = bits_of(state)
    physical, internal = paired_golden_projection(bits)
    return Q6Node(state, bits, physical, internal)


def vertices() -> tuple[Q6Node, ...]:
    return tuple(make_node(s) for s in range(N_STATES))


def edges() -> tuple[Q6Edge, ...]:
    result = []
    for state in range(N_STATES):
        for bit_index in range(N_BITS):
            target = state ^ (1 << bit_index)
            if state < target:
                axis_index, hemi_index = divmod(bit_index, 2)
                result.append(Q6Edge(
                    state, target, bit_index, BIT_LABELS[bit_index],
                    AXES[axis_index], HEMISPHERES[hemi_index]
                ))
    return tuple(result)


def squares() -> tuple[tuple[int, int, int, int], ...]:
    """Return each 2-face once, encoded by its four vertex states."""
    faces = []
    for state in range(N_STATES):
        for i, j in combinations(range(N_BITS), 2):
            if state & (1 << i) or state & (1 << j):
                continue
            faces.append((state, state | (1 << i),
                          state | (1 << i) | (1 << j),
                          state | (1 << j)))
    return tuple(faces)


def exchange_hemispheres(state: int) -> int:
    """Swap L and R within each of X, Y, Z; not antipodality."""
    b = bits_of(state)
    swapped = (b[1], b[0], b[3], b[2], b[5], b[4])
    return state_of(swapped)


def flip_channel(state: int, axis: int, hemisphere: int) -> int:
    """Toggle one labelled bit; this is not the global antipodal map."""
    if axis not in range(3) or hemisphere not in range(2):
        raise ValueError("axis must be 0..2 and hemisphere 0..1")
    return state ^ (1 << (2 * axis + hemisphere))


def antipode(state: int) -> int:
    """Global sign-cube antipode: complement all six parity bits."""
    bits_of(state)  # validate
    return state ^ (N_STATES - 1)


def golden_exchange_matrix() -> tuple[tuple[float, float], tuple[float, float]]:
    """Matrix of L/R exchange in (physical, internal) coordinates."""
    d = 1.0 + TAU * TAU
    return ((2.0 * TAU / d, -TAU / d),
            (-TAU / d, -2.0 * TAU / d))


def audit() -> dict[str, object]:
    nodes, es, fs = vertices(), edges(), squares()
    assert len(nodes) == 64
    assert len(es) == 192
    assert len(fs) == 240
    assert all(exchange_hemispheres(exchange_hemispheres(s)) == s
               for s in range(N_STATES))
    assert all(antipode(antipode(s)) == s for s in range(N_STATES))
    assert all(exchange_hemispheres(s) != antipode(s)
               for s in range(1, N_STATES - 1))
    # Orthogonality of each 2x2 golden transform, checked numerically.
    for b in ((0, 0), (1, 0), (0, 1), (1, 1)):
        p, w = paired_golden_projection((*b, 0, 0, 0, 0))
        assert abs(p[0] * p[0] + w[0] * w[0] - sum(b)) < 1e-12
    return {
        "states": len(nodes),
        "edges": len(es),
        "squares": len(fs),
        "degree": 6,
        "hemisphere_exchange_involution": True,
        "antipode_involution": True,
        "golden_transform_orthogonal_numeric": True,
        "acceptance_window": "NOT_DEFINED",
        "sixty_state_reduction": "OPEN_NOT_APPLIED",
    }


if __name__ == "__main__":
    print(audit())

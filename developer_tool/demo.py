"""Run the dependency-free Geometric AI Lab Q6 structural demo."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class Edge:
    source: int
    target: int
    bit: int
    axis: str
    channel: str


AXES = ("X", "Y", "Z")
CHANNELS = ("L", "R")
N_VERTICES = 1 << 6


def decode(state: int) -> tuple[int, ...]:
    """Return bits in (L_X, R_X, L_Y, R_Y, L_Z, R_Z) order."""
    if not 0 <= state < N_VERTICES:
        raise ValueError("state must be an integer in [0, 63]")
    return tuple((state >> bit) & 1 for bit in range(6))


def signed_lift(state: int) -> tuple[int, ...]:
    """Map binary coordinates to the six-dimensional sign cube."""
    return tuple(1 if bit == 0 else -1 for bit in decode(state))


def antipode(state: int) -> int:
    """Global sign reversal on the six-dimensional cube."""
    if not 0 <= state < N_VERTICES:
        raise ValueError("state must be an integer in [0, 63]")
    return state ^ 0b111111


def build_edges() -> tuple[Edge, ...]:
    """Build each undirected Q6 edge exactly once, labelled by flipped bit."""
    edges = []
    for state in range(N_VERTICES):
        for bit in range(6):
            target = state ^ (1 << bit)
            if state < target:
                edges.append(
                    Edge(state, target, bit, AXES[bit // 2], CHANNELS[bit % 2])
                )
    return tuple(edges)


def count_square_faces() -> int:
    """Count 2-faces: choose two varying bits and fix the other four."""
    from itertools import combinations
    return sum(1 for _ in combinations(range(6), 2)) * (1 << 4)


def summary() -> dict[str, object]:
    edges = build_edges()
    labels = Counter((edge.axis, edge.channel) for edge in edges)
    return {
        "vertices": N_VERTICES,
        "edges": len(edges),
        "square_faces": count_square_faces(),
        "degree": 6,
        "antipode_pairs": N_VERTICES // 2,
        "edge_labels": {f"{axis}_{channel}": labels[(axis, channel)]
                        for axis in AXES for channel in CHANNELS},
    }


def main() -> None:
    print("Geometric AI Lab — Q6 finite-geometry demo")
    for key, value in summary().items():
        print(f"{key}: {value}")
    print("state 0 signed lift:", signed_lift(0))
    print("state 0 antipode:", antipode(0))


if __name__ == "__main__":
    main()

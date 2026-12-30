#!/usr/bin/env python3
"""Exact cubical-square -> Freudenthal-triangle chain map for Q_6.

Each cubical square is split along its global Freudenthal diagonal
x -- x+e_i+e_j into the two oriented triangles
[x, x+e_i, x+e_i+e_j] and [x, x+e_i+e_j, x+e_j].
All calculations are integral and combinatorial.
"""
from itertools import combinations, permutations
import json

DIM = 6
VERTICES = tuple(range(1 << DIM))


def add_bit(x, i):
    return x | (1 << i)


def freudenthal_simplices():
    """Return geometric simplices of dimensions 1 and 2 in the 3-skeleton triangulation."""
    edges, triangles = set(), set()
    for dirs in combinations(range(DIM), 3):
        for origin in VERTICES:
            if any((origin >> k) & 1 for k in dirs):
                continue
            for order in permutations(dirs):
                chain = [origin]
                cur = origin
                for k in order:
                    cur = add_bit(cur, k)
                    chain.append(cur)
                for a, b in combinations(chain, 2):
                    edges.add(tuple(sorted((a, b))))
                for tri in combinations(chain, 3):
                    triangles.add(tuple(sorted(tri)))
    return edges, triangles


def oriented_boundary(simplex):
    """Boundary of an ordered simplex, as canonical increasing-edge coefficients."""
    out = {}
    for omitted in range(len(simplex)):
        face = simplex[:omitted] + simplex[omitted + 1:]
        coeff = -1 if omitted % 2 else 1
        if len(face) == 2 and face[0] > face[1]:
            face = tuple(reversed(face))
            coeff = -coeff
        key = tuple(face)
        out[key] = out.get(key, 0) + coeff
    return {k: v for k, v in out.items() if v}


def square_data(x, i, j):
    """Return the two oriented Freudenthal triangles and cubical boundary."""
    xi, xj = add_bit(x, i), add_bit(x, j)
    xij = add_bit(xi, j)
    # The second orientation is deliberately reversed relative to sorted vertices.
    tri1 = (x, xi, xij)
    tri2 = (x, xij, xj)
    cubical_boundary = {
        tuple(sorted((x, xi))): 1,
        tuple(sorted((xi, xij))): 1,
        tuple(sorted((xj, xij))): -1,
        tuple(sorted((x, xj))): -1,
    }
    return (tri1, tri2), cubical_boundary


def audit():
    edges, triangles = freudenthal_simplices()
    squares = tuple(
        (x, i, j)
        for x in VERTICES
        for i, j in combinations(range(DIM), 2)
        if not ((x >> i) & 1) and not ((x >> j) & 1)
    )
    assert (len(VERTICES), len(squares)) == (64, 240)

    used_triangles = set()
    axis_edges = set()
    diagonal_edges = set()
    square_checks = 0
    for x, i, j in squares:
        (tri1, tri2), expected = square_data(x, i, j)
        assert tuple(sorted(tri1)) in triangles
        assert tuple(sorted(tri2)) in triangles
        assert tri1[0] < tri1[1] < tri1[2]
        assert tri2[0] < tri2[2] < tri2[1]
        assert tri1[0] == tri2[0] and tri1[2] == tri2[1]
        assert tri1[2] - tri1[0] == (1 << i) + (1 << j)
        b1 = oriented_boundary(tri1)
        b2 = oriented_boundary(tri2)
        total = dict(b1)
        for edge, coeff in b2.items():
            total[edge] = total.get(edge, 0) + coeff
        total = {k: v for k, v in total.items() if v}
        assert total == expected, (x, i, j, total, expected)
        diagonal = tuple(sorted((x, add_bit(add_bit(x, i), j))))
        assert b1.get(diagonal, 0) + b2.get(diagonal, 0) == 0
        used_triangles.update((tuple(sorted(tri1)), tuple(sorted(tri2))))
        axis_edges.update(expected)
        diagonal_edges.add(diagonal)
        square_checks += 1

    assert len(used_triangles) == 480
    assert len(axis_edges) == 192
    assert len(diagonal_edges) == 240
    assert axis_edges <= edges
    assert diagonal_edges <= edges

    return {
        "audit": "Q6_CUBICAL_SQUARE_TO_FREUDENTHAL_TRIANGLE_CHAIN_MAP",
        "status": "EXACT_CERTIFICATE",
        "cubical_cells": {"vertices": len(VERTICES), "edges": 192, "squares": len(squares)},
        "freudenthal_geometric_simplices": {
            "edges_in_3_skeleton": len(edges),
            "triangles_in_3_skeleton": len(triangles),
            "square_boundary_axis_edges_used": len(axis_edges),
            "square_diagonals_used": len(diagonal_edges),
            "distinct_triangles_used_by_squares": len(used_triangles),
        },
        "square_checks": square_checks,
        "all_two_triangle_boundaries_equal_cubical_boundary": True,
        "all_internal_diagonals_cancel_with_opposite_sign": True,
        "global_freudenthal_diagonal": "x -> x+e_i+e_j for i<j",
        "scope": "geometric integral chain map on the 2-cells; no claim yet about sheaf fibres, Cartan transport, Gram matrices, or inertia transfer",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("PASS: every Q6 square is exactly the oriented sum of two Freudenthal triangles")

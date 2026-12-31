#!/usr/bin/env python3
"""
Exact audit for Q6 antipodal cellular maps (J_0, J_1, J_2), boundary
intertwining J_0 B_1 = B_1 J_1 and J_1 B_2 = B_2 J_2, and Majorana
polarization permutation P_Maj = P_R (+) P_L.

Run: python3 certificates/MAJORANA_Q6_EXACT_AUDIT.py
"""
from __future__ import annotations

import numpy as np
import sympy as sp


def audit_q6_antipodal_cellular():
    # Vertices: 0..63, c(x) = x ^ 63
    c = [x ^ 63 for x in range(64)]
    assert all(c[c[x]] == x for x in range(64))
    assert sum(1 for x in range(64) if c[x] == x) == 0
    orbits = {frozenset((x, c[x])) for x in range(64)}
    assert len(orbits) == 32

    # Build oriented edges (192): (x, x ^ (1<<i)) for x_i == 0
    edges = []
    edge_idx = {}
    for x in range(64):
        for i in range(6):
            if ((x >> i) & 1) == 0:
                y = x | (1 << i)
                edge_idx[(x, y)] = len(edges)
                edges.append((x, y, i))
    assert len(edges) == 192

    # B1 (64 x 192): vertex-edge incidence
    B1 = np.zeros((64, 192), dtype=int)
    for e_i, (x, y, _) in enumerate(edges):
        B1[x, e_i] = -1
        B1[y, e_i] = +1

    # J_0 (64x64): vertex antipode; J_1 (192x192): maps edge (x->y) to (c(x)->c(y)) = -(c(y)->c(x))
    J0 = np.zeros((64, 64), dtype=int)
    for x in range(64):
        J0[c[x], x] = 1

    J1 = np.zeros((192, 192), dtype=int)
    for e_i, (x, y, _) in enumerate(edges):
        # c(x) has bit i == 1, c(y) has bit i == 0, so canonical edge is (c(y), c(x)) with sign -1
        e_partner = edge_idx[(c[y], c[x])]
        J1[e_partner, e_i] = -1

    assert np.array_equal(J0 @ J0, np.eye(64, dtype=int))
    assert np.array_equal(J1 @ J1, np.eye(192, dtype=int))
    assert np.array_equal(J0 @ B1, B1 @ J1)

    # Squares (240): (x, i, j) with i < j, x_i = x_j = 0
    squares = []
    sq_idx = {}
    for x in range(64):
        for i in range(6):
            for j in range(i + 1, 6):
                if ((x >> i) & 1) == 0 and ((x >> j) & 1) == 0:
                    sq_idx[(x, i, j)] = len(squares)
                    squares.append((x, i, j))
    assert len(squares) == 240

    # B2 (192 x 240): boundary of square (x, x+ei, x+ei+ej, x+ej)
    B2 = np.zeros((192, 240), dtype=int)
    for f_i, (x, i, j) in enumerate(squares):
        xi, xj, xij = x | (1 << i), x | (1 << j), x | (1 << i) | (1 << j)
        B2[edge_idx[(x, xi)], f_i] += 1
        B2[edge_idx[(xi, xij)], f_i] += 1
        B2[edge_idx[(xj, xij)], f_i] -= 1
        B2[edge_idx[(x, xj)], f_i] -= 1
    assert np.array_equal(B1 @ B2, np.zeros((64, 240), dtype=int))

    # J_2 (240x240): under c(x)=x^63, square (x, i, j) maps to (c(xij), i, j) with SAME orientation (+1):
    # because reversing both i and j edges gives (-1)*(-1) = +1!
    J2 = np.zeros((240, 240), dtype=int)
    for f_i, (x, i, j) in enumerate(squares):
        xij = x | (1 << i) | (1 << j)
        f_partner = sq_idx[(c[xij], i, j)]
        J2[f_partner, f_i] = 1
    assert np.array_equal(J2 @ J2, np.eye(240, dtype=int))
    assert np.array_equal(J1 @ B2, B2 @ J2)

    # Majorana P_Maj
    P_R = sp.Matrix([[0, 1], [1, 0]])
    P_Maj = sp.diag(P_R, P_R)
    assert P_Maj**2 == sp.eye(4)
    return {
        "antipodal_pairs": 32,
        "fixed_points": 0,
        "J0_B1_eq_B1_J1": True,
        "J1_B2_eq_B2_J2": True,
        "B1_B2_eq_0": True,
        "P_Maj_squared_I4": True,
        "kind": "EXACT_CERTIFICATE",
    }


def main():
    print("MAJORANA_Q6_EXACT_AUDIT:", audit_q6_antipodal_cellular())


if __name__ == "__main__":
    main()

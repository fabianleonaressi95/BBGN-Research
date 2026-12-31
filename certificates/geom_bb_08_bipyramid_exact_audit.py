#!/usr/bin/env python3
"""Exact finite audit for polygonal bipyramids B6, B7, B8.

Requires Python 3 and SymPy. This script checks finite combinatorics and
symbolic characteristic polynomials; it does not prove a continuum limit,
metric isometry, physical inertia law, or Green-Kubo convergence.
"""
from __future__ import annotations

import sympy as sp


def bipyramid(n: int):
    assert n >= 3
    north, south = n, n + 1
    vertices = tuple(range(n + 2))
    edges = set()
    faces = []
    for i in range(n):
        j = (i + 1) % n
        edges.add(tuple(sorted((i, j))))
        edges.add(tuple(sorted((north, i))))
        edges.add(tuple(sorted((south, i))))
        faces.append((north, i, j))
        faces.append((south, j, i))
    return vertices, tuple(sorted(edges)), tuple(faces)


def boundary_matrices(n: int):
    vertices, edges, faces = bipyramid(n)
    edge_index = {e: k for k, e in enumerate(edges)}
    d0 = sp.zeros(len(vertices), len(edges))
    for k, (u, v) in enumerate(edges):
        d0[u, k] = -1
        d0[v, k] = 1

    d1 = sp.zeros(len(edges), len(faces))
    for j, (a, b, c) in enumerate(faces):
        for u, v, coefficient in ((b, c, 1), (a, c, -1), (a, b, 1)):
            e = tuple(sorted((u, v)))
            orientation = 1 if (u, v) == e else -1
            d1[edge_index[e], j] += coefficient * orientation
    return d0, d1


def graph_laplacian(n: int):
    vertices, edges, _ = bipyramid(n)
    L = sp.zeros(len(vertices), len(vertices))
    for u, v in edges:
        L[u, u] += 1
        L[v, v] += 1
        L[u, v] -= 1
        L[v, u] -= 1
    return L


def exact_topology_and_spectrum(n: int):
    V, E, F = n + 2, 3 * n, 2 * n
    vertices, edges, faces = bipyramid(n)
    assert (len(vertices), len(edges), len(faces)) == (V, E, F)
    assert V - E + F == 2

    d0, d1 = boundary_matrices(n)
    assert d0 * d1 == sp.zeros(V, F)
    rank_d0 = d0.rank()
    rank_d1 = d1.rank()
    betti = (V - rank_d0, E - rank_d0 - rank_d1, F - rank_d1)
    assert (rank_d0, rank_d1) == (n + 1, 2 * n - 1)
    assert betti == (1, 0, 1)

    lam = sp.symbols("lam")
    L = graph_laplacian(n)
    qn = 2 * (-1) ** n * (
        sp.chebyshevt(n, (4 - lam) / 2) - 1
    ) / (lam - 2)
    predicted = sp.factor(lam * (lam - n) * (lam - (n + 2)) * qn)
    actual = sp.factor(L.charpoly(lam).as_expr())
    assert sp.simplify(actual - predicted) == 0

    return {
        "n": n,
        "V_E_F": (V, E, F),
        "Euler": V - E + F,
        "ranks_boundary": (rank_d0, rank_d1),
        "Betti": betti,
        "characteristic_polynomial": actual,
        "boundary_squared_zero": True,
        "characteristic_polynomial_matches_Chebyshev": True,
    }


def edge_stellar_subdivision(n: int):
    """Subdivide equatorial edge (n-1,0), obtaining B_(n+1)."""
    old_v, old_e, old_f = bipyramid(n)
    old_north, old_south = n, n + 1

    new_vertex, new_north, new_south = n, n + 1, n + 2
    new_vertices, new_edges, new_faces = bipyramid(n + 1)

    mapped_edges = set()
    for u, v in old_e:
        u2 = new_north if u == old_north else new_south if u == old_south else u
        v2 = new_north if v == old_north else new_south if v == old_south else v
        e = tuple(sorted((u2, v2)))
        if e != (0, n - 1):
            mapped_edges.add(e)

    mapped_edges.update({
        tuple(sorted((n - 1, new_vertex))),
        tuple(sorted((new_vertex, 0))),
        tuple(sorted((new_north, new_vertex))),
        tuple(sorted((new_south, new_vertex))),
    })
    assert mapped_edges == set(new_edges)

    mapped_faces = set()
    for a, b, c in old_f:
        a2 = new_north if a == old_north else new_south if a == old_south else a
        b2 = new_north if b == old_north else new_south if b == old_south else b
        c2 = new_north if c == old_north else new_south if c == old_south else c
        if set((a2, b2, c2)) not in (
            {new_north, n - 1, 0},
            {new_south, n - 1, 0},
        ):
            mapped_faces.add(tuple(sorted((a2, b2, c2))))

    mapped_faces.update({
        tuple(sorted((new_north, n - 1, new_vertex))),
        tuple(sorted((new_north, new_vertex, 0))),
        tuple(sorted((new_south, new_vertex, n - 1))),
        tuple(sorted((new_south, 0, new_vertex))),
    })
    assert mapped_faces == {tuple(sorted(f)) for f in new_faces}
    assert len(new_vertices) - len(old_v) == 1
    assert len(new_edges) - len(old_e) == 3
    assert len(new_faces) - len(old_f) == 2
    return True


def main():
    for n in (6, 7, 8):
        print(exact_topology_and_spectrum(n))
    assert edge_stellar_subdivision(6)
    assert edge_stellar_subdivision(7)
    print("EDGE_STELLAR_SUBDIVISION_6_TO_7: PASS")
    print("EDGE_STELLAR_SUBDIVISION_7_TO_8: PASS")
    print("All exact finite checks passed.")
    print("No metric, continuum, Mosco, inertia-calibration, or Green-Kubo claim is certified.")


if __name__ == "__main__":
    main()

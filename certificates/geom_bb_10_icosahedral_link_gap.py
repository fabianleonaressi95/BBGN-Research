#!/usr/bin/env python3
"""Exact SymPy certificate for the 600-cell vertex link (icosahedral graph).

Checks the 12-vertex, 30-edge, 20-triangle icosahedral link, its
5-regular adjacency characteristic polynomial, and the graph-Laplacian gap.
This is a finite combinatorial/spectral certificate, not a Frolov spacetime
spectrum calculation.
"""
from __future__ import annotations

import sympy as sp

phi = (1 + sp.sqrt(5)) / 2

# Standard icosahedron coordinates on a sphere, in Q(sqrt(5)).
vertices = []
for a in (-1, 1):
    for b in (-1, 1):
        vertices.append((sp.Integer(0), sp.Integer(a), b * phi))
        vertices.append((sp.Integer(a), b * phi, sp.Integer(0)))
        vertices.append((a * phi, sp.Integer(0), sp.Integer(b)))

assert len(vertices) == 12
vertices = list(dict.fromkeys(vertices))
assert len(vertices) == 12

def dist2(u, v):
    return sp.simplify(sum((u[k] - v[k])**2 for k in range(3)))

positive_distances = sorted({
    dist2(vertices[i], vertices[j])
    for i in range(12) for j in range(i + 1, 12)
}, key=lambda x: float(x))
edge_length2 = positive_distances[0]
assert sp.simplify(edge_length2 - 4) == 0

A = sp.zeros(12)
edges = []
for i in range(12):
    for j in range(i + 1, 12):
        if sp.simplify(dist2(vertices[i], vertices[j]) - edge_length2) == 0:
            A[i, j] = A[j, i] = 1
            edges.append((i, j))

degrees = [sum(A[i, j] for j in range(12)) for i in range(12)]
assert degrees == [5] * 12
assert len(edges) == 30

# Every edge belongs to two triangular faces; count 3-cliques.
triangles = [
    (i, j, k)
    for i in range(12)
    for j in range(i + 1, 12)
    for k in range(j + 1, 12)
    if A[i, j] and A[i, k] and A[j, k]
]
assert len(triangles) == 20
assert 12 - 30 + 20 == 2

x = sp.symbols("x")
charpoly = sp.factor(A.charpoly(x).as_expr())
expected = (x - 5) * (x + 1)**5 * (x**2 - 5)**3
assert sp.expand(charpoly - expected) == 0

L = 5 * sp.eye(12) - A
lap_charpoly = sp.factor(L.charpoly(x).as_expr())
expected_lap = x * (x - 6)**5 * (x - (5 - sp.sqrt(5)))**3 * (x - (5 + sp.sqrt(5)))**3
assert sp.simplify(lap_charpoly - expected_lap) == 0

print("600-cell vertex-link / icosahedral graph certificate: PASS")
print("V,E,F =", 12, len(edges), len(triangles))
print("degree sequence =", sorted(degrees))
print("adjacency characteristic polynomial =", charpoly)
print("Laplacian characteristic polynomial =", lap_charpoly)
print("positive spectral gap =", 5 - sp.sqrt(5))

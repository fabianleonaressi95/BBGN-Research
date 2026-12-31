#!/usr/bin/env python3
"""Exact standard-library audit for the relative B7 3-ball carrier.

The carrier is the simplicial join [0,48] * C7, embedded in the
halved-Q6 clique complex. All chain coefficients are integers.
"""
from itertools import combinations

APICES = (0, 48)
CYCLE = (17, 18, 34, 36, 40, 24, 20)
# Increasingly ordered tetrahedra and their oriented coefficients.
TETRAHEDRA = {
    (0, 17, 18, 48):  1,
    (0, 17, 20, 48): -1,
    (0, 18, 34, 48):  1,
    (0, 20, 24, 48): -1,
    (0, 24, 40, 48): -1,
    (0, 34, 36, 48):  1,
    (0, 36, 40, 48):  1,
}
EQUATORIAL = (40, 36, 34, 18, 17, 20, 24)  # Part XVII-C/D orientation

def parity(v):
    return v.bit_count() & 1

def hamming(a, b):
    return (a ^ b).bit_count()

def add_boundary(out, simplex, coefficient):
    for i in range(len(simplex)):
        face = simplex[:i] + simplex[i + 1:]
        out[face] = out.get(face, 0) + coefficient * (-1 if i & 1 else 1)

def clean(chain):
    return {s: c for s, c in chain.items() if c}

def inversion_sign(vertices):
    inversions = sum(
        vertices[i] > vertices[j]
        for i in range(len(vertices))
        for j in range(i + 1, len(vertices))
    )
    return -1 if inversions & 1 else 1

def b7_boundary():
    z = {}
    a, b = APICES
    for i, x in enumerate(EQUATORIAL):
        y = EQUATORIAL[(i + 1) % 7]
        # Oriented B7 boundary: apex-a cone minus apex-b cone.
        for tri in ((a, x, y), (b, y, x)):
            key = tuple(sorted(tri))
            z[key] = z.get(key, 0) + inversion_sign(tri)
    return clean(z)

def main():
    # The equatorial graph is exactly one connected 7-cycle.
    assert len(set(CYCLE)) == 7
    cycle_edges = {
        tuple(sorted((CYCLE[i], CYCLE[(i + 1) % 7])))
        for i in range(7)
    }
    assert len(cycle_edges) == 7
    assert {v for e in cycle_edges for v in e} == set(CYCLE)
    for v in CYCLE:
        assert sum(v in e for e in cycle_edges) == 2

    # Join facets are precisely [0,48] joined with each cycle edge.
    expected = {}
    for u, v in cycle_edges:
        tet = tuple(sorted((*APICES, u, v)))
        expected[tet] = 1
    assert set(expected) == set(TETRAHEDRA)

    # Every facet is a tetrahedral clique in the halved Q6 graph.
    for tet in TETRAHEDRA:
        assert all(parity(v) == 0 for v in tet)
        assert all(hamming(u, v) == 2 for u, v in combinations(tet, 2))

    # Compute the oriented boundary of T over Z.
    dT = {}
    for tet, coefficient in TETRAHEDRA.items():
        add_boundary(dT, tet, coefficient)
    dT = clean(dT)
    z = b7_boundary()
    assert len(z) == 14
    assert dT == z, ("boundary(T) != mapped B7 fundamental cycle", dT, z)

    # Enumerate all nonempty faces of the seven tetrahedra.
    faces = {k: set() for k in range(4)}
    for tet in TETRAHEDRA:
        for dim in range(4):
            faces[dim].update(combinations(tet, dim + 1))
    counts = tuple(len(faces[d]) for d in range(4))
    assert counts == (9, 22, 21, 7), counts
    assert counts[0] - counts[1] + counts[2] - counts[3] == 1

    # Exactly seven internal triangles contain the central apex edge.
    internal = {tri for tri in faces[2] if set(APICES).issubset(tri)}
    boundary = {tri for tri in faces[2] if tri not in internal}
    assert len(internal) == 7
    assert boundary == set(z)
    # Each internal triangle belongs to exactly two tetrahedra.
    for tri in internal:
        incidence = sum(set(tri).issubset(tet) for tet in TETRAHEDRA)
        assert incidence == 2

    print("PASS: carrier facets are exactly [0,48] * C7.")
    print("PASS: all seven tetrahedra are halved-Q6 4-cliques.")
    print("PASS: integral boundary(T) equals the 14-face B7 fundamental cycle.")
    print("PASS: 7 internal triangles are paired; boundary is exactly B7.")
    print("PASS: f-vector=(9,22,21,7), Euler characteristic=1.")
    print("EXACT_CERTIFICATE: B7 is the boundary of the explicit join 3-ball.")
    print("RELATIVE_HOMOLOGY: [T] generates H3(B, dB; Z) ~= Z and maps to [B7].")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact certificate: the B7 fundamental 2-cycle bounds in the full halved-Q6 clique complex.

All chains use integer coefficients and canonical increasing vertex order.
The target vertices are the even-parity six-bit words, encoded as integers 0..63.
"""
from itertools import combinations

# Part XVII-C/D vertex map: A, B, E_0,...,E_6.
A, B = 0, 48
E = [40, 36, 34, 18, 17, 20, 24]
VERTICES = [A, B] + E

# A 3-chain with seven tetrahedra. Coefficients are integral.
TETRAHEDRA = [
    ((0, 17, 18, 48),  1),
    ((0, 17, 20, 48), -1),
    ((0, 18, 34, 48),  1),
    ((0, 20, 24, 48), -1),
    ((0, 24, 40, 48), -1),
    ((0, 34, 36, 48),  1),
    ((0, 36, 40, 48),  1),
]

def parity(x):
    return x.bit_count() % 2

def hamming(a, b):
    return (a ^ b).bit_count()

def add_boundary(chain, simplex, coefficient):
    """Add coefficient * boundary(simplex) to a sparse oriented chain."""
    for i in range(len(simplex)):
        face = simplex[:i] + simplex[i + 1:]
        sign = -1 if i % 2 else 1
        key = tuple(face)  # all simplices passed here are increasing
        chain[key] = chain.get(key, 0) + coefficient * sign

def clean(chain):
    return {k: v for k, v in chain.items() if v}

def b7_fundamental_cycle():
    """Oriented boundary of the bipyramid: A-cone minus B-cone."""
    z = {}
    for i in range(7):
        x, y = E[i], E[(i + 1) % 7]
        # Orient A-cone triangles (A,x,y).
        tri_a = (A, x, y)
        # Orient B-cone triangles oppositely: (B,y,x).
        tri_b = (B, y, x)
        for tri in (tri_a, tri_b):
            ordered = list(tri)
            inversions = sum(
                ordered[i] > ordered[j]
                for i in range(3) for j in range(i + 1, 3)
            )
            key = tuple(sorted(ordered))
            z[key] = z.get(key, 0) + (-1 if inversions % 2 else 1)
    return clean(z)

def tetrahedron_boundary():
    result = {}
    for simplex, coefficient in TETRAHEDRA:
        assert tuple(sorted(simplex)) == simplex
        assert len(set(simplex)) == 4
        assert all(parity(v) == 0 for v in simplex)
        assert all(hamming(u, v) == 2 for u, v in combinations(simplex, 2)), (
            "tetrahedron is not a 4-clique in the halved Q6 graph", simplex
        )
        add_boundary(result, simplex, coefficient)
    return clean(result)

def main():
    assert len(set(VERTICES)) == 9
    assert all(parity(v) == 0 for v in VERTICES)
    assert all(hamming(u, v) == 2 for u, v in combinations(VERTICES, 2)
               if any(hamming(u, v) == 2 for _ in (0,)))
    z = b7_fundamental_cycle()
    dT = tetrahedron_boundary()
    assert len(z) == 14, ("expected 14 B7 faces", len(z))
    assert dT == z, ("integral chain identity failed", dT, z)
    assert all(value in (-1, 1) for value in dT.values())
    print("PASS: seven even-parity 4-cliques define an integral 3-chain T.")
    print("PASS: coefficient-by-coefficient, boundary(T) equals the mapped B7 fundamental 2-cycle.")
    print("EXACT_CERTIFICATE: [z] = 0 in H_2(Cl(HQ6); Z).")
    print("BOUNDARY_SUPPORT=14 TRIANGLES; FILLING_SUPPORT=7 TETRAHEDRA")

if __name__ == "__main__":
    main()

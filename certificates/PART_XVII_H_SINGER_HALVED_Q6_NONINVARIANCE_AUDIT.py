#!/usr/bin/env python3
"""Exact audit: the contragredient Singer action does not preserve the halved Q6.

Coordinates are (v, phi) in F_2^3 direct-sum F_2^3, encoded as
v + 8*phi. The halved cube has even Hamming-weight states and
edges at Hamming distance two.
"""
from itertools import product

S = (0b100, 0b101, 0b010)  # [[0,0,1],[1,0,1],[0,1,0]]

def identity():
    return (0b001, 0b010, 0b100)

def mat_mul(A, B):
    cols = [sum(((B[r] >> c) & 1) << r for r in range(3)) for c in range(3)]
    return tuple(sum(((row & cols[c]).bit_count() & 1) << c for c in range(3))
                 for row in A)

def transpose(A):
    return tuple(sum(((A[r] >> c) & 1) << r for r in range(3)) for c in range(3))

def inverse(A):
    I = identity()
    for rows in product(range(8), repeat=3):
        X = tuple(rows)
        if mat_mul(A, X) == I and mat_mul(X, A) == I:
            return X
    raise AssertionError("singular matrix")

def mat_vec(A, x):
    return sum(((row & x).bit_count() & 1) << i for i, row in enumerate(A))

def act(state):
    v, phi = state & 7, (state >> 3) & 7
    dual = transpose(inverse(S))
    return mat_vec(S, v) | (mat_vec(dual, phi) << 3)

def hd(x, y):
    return (x ^ y).bit_count()

def main():
    assert mat_mul(S, inverse(S)) == identity()
    assert mat_mul(inverse(S), S) == identity()

    even = [x for x in range(64) if x.bit_count() % 2 == 0]
    assert len(even) == 32
    even_images = [act(x) for x in even]
    assert len(set(even_images)) == 32  # ambient action remains a bijection
    retained = [x for x in even_images if x.bit_count() % 2 == 0]
    assert len(retained) == 16

    # Minimal exact counterexample: 000000 and 000110 are adjacent
    # in the halved cube; Singer sends 000110 to 000111 (odd parity).
    x, y = 0b000000, 0b000110
    assert x in even and y in even
    assert hd(x, y) == 2
    assert act(x) == 0b000000
    assert act(y) == 0b000111
    assert act(y) not in even
    assert hd(act(x), act(y)) == 3

    edges = [(a, b) for i, a in enumerate(even) for b in even[i+1:]
             if hd(a, b) == 2]
    assert len(edges) == 240
    distance_two_images = [(a, b) for a, b in edges
                           if hd(act(a), act(b)) == 2]
    preserved_edges = [(a, b) for a, b in edges
                       if act(a) in even and act(b) in even
                       and hd(act(a), act(b)) == 2]
    assert len(distance_two_images) == 96
    assert len(preserved_edges) == 48

    print("PASS: halved Q6 has 32 even vertices and 240 distance-two edges.")
    print("PASS: the Singer action is a bijection of all 64 V direct-sum V* states.")
    print("PASS: only 16 of the 32 even states are sent to even states.")
    print("PASS: explicit edge 000000--000110 maps to 000000--000111 (distance 3).")
    print("PASS: 96/240 images retain ambient distance two; exactly 48/240 remain halved-Q6 edges.")
    print("EXACT OBSTRUCTION: this Singer action is not an automorphism of the halved-Q6 graph.")

if __name__ == "__main__":
    main()

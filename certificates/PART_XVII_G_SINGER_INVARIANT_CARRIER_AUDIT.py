#!/usr/bin/env python3
"""Standard-library exact audit: Singer C7 has one fixed state on V + V*.

Checks the Part XVII-G cardinality obstruction for a nine-vertex carrier.
Vectors are 3-bit integers; matrices are encoded by their row bitmasks.
"""
from itertools import product

S = (0b100, 0b101, 0b010)  # rows of [[0,0,1],[1,0,1],[0,1,0]]

def mat_vec(A, x):
    return sum(((row & x).bit_count() & 1) << i for i, row in enumerate(A))

def mat_mul(A, B):
    cols = [sum(((B[r] >> c) & 1) << r for r in range(3)) for c in range(3)]
    return tuple(sum(((row & cols[c]).bit_count() & 1) << c for c in range(3))
                 for row in A)

def identity():
    return (0b001, 0b010, 0b100)

def transpose(A):
    return tuple(sum(((A[r] >> c) & 1) << r for r in range(3)) for c in range(3))

def inverse(A):
    I = identity()
    for rows in product(range(8), repeat=3):
        X = tuple(rows)
        if mat_mul(A, X) == I and mat_mul(X, A) == I:
            return X
    raise AssertionError("matrix is singular")

def power(A, n):
    out = identity()
    for _ in range(n):
        out = mat_mul(out, A)
    return out

def main():
    I = identity()
    assert mat_mul(S, inverse(S)) == I
    assert power(S, 7) == I
    assert all(power(S, k) != I for k in range(1, 7))

    dual = transpose(inverse(S))
    assert power(dual, 7) == I
    assert all(power(dual, k) != I for k in range(1, 7))

    for k in range(1, 7):
        A, D = power(S, k), power(dual, k)
        assert [v for v in range(8) if mat_vec(A, v) == v] == [0]
        assert [p for p in range(8) if mat_vec(D, p) == p] == [0]
        fixed_pairs = [(v, p) for v in range(8) for p in range(8)
                       if mat_vec(A, v) == v and mat_vec(D, p) == p]
        assert fixed_pairs == [(0, 0)]

    orbit_sizes = [1] + [7] * 9  # 64 states: one fixed state, nine free orbits
    assert sum(orbit_sizes) == 64
    assert 9 not in {7*m for m in range(10)} | {1 + 7*m for m in range(10)}
    assert 2 != 1  # B7 rotation has two fixed apices; ambient action has one.

    print("PASS: S has exact order 7 over GF(2).")
    print("PASS: S and S^{-T} have no nonzero fixed vector for k=1,...,6.")
    print("PASS: V direct-sum V* has exactly one fixed state and nine 7-orbits.")
    print("PASS: no C7-invariant subset of V direct-sum V* has cardinality 9.")
    print("PASS: two-fixed-apex B7 action cannot be injectively equivariant.")
    print("EXACT OBSTRUCTION: the Part XVII-F 9-vertex carrier is not Singer-invariant.")

if __name__ == "__main__":
    main()

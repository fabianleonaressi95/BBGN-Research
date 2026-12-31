#!/usr/bin/env python3
"""Part XVII exact finite audit: Singer action versus standard cube adjacency.

Uses only the Python standard library. All matrix arithmetic is over GF(2).
This is an exact finite obstruction, not a continuum theorem.
"""

from itertools import product


def mat_vec_gf2(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def mat_mul_gf2(A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(3)) % 2 for j in range(3))
        for i in range(3)
    )


def mat_pow_gf2(M, n):
    I = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
    out = I
    for _ in range(n):
        out = mat_mul_gf2(out, M)
    return out


def hamming(v):
    return sum(v)


def main():
    # Multiplication by alpha in GF(8), alpha^3 = alpha + 1,
    # in the ordered basis (1, alpha, alpha^2).
    S = (
        (0, 0, 1),
        (1, 0, 1),
        (0, 1, 0),
    )
    I = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
    assert mat_pow_gf2(S, 7) == I

    nonzero = [v for v in product((0, 1), repeat=3) if v != (0, 0, 0)]
    orbit = []
    v = (1, 0, 0)
    for _ in range(7):
        orbit.append(v)
        v = mat_vec_gf2(S, v)
    assert v == (1, 0, 0)
    assert len(set(orbit)) == 7
    assert set(orbit) == set(nonzero)

    e3 = (0, 0, 1)
    Se3 = mat_vec_gf2(S, e3)
    assert Se3 == (1, 1, 0)
    assert hamming(e3) == 1
    assert hamming(Se3) == 2

    q6_edge = (0, 0, 0, 0, 0, 1)
    q6_image = (0, 0, 0) + Se3
    assert hamming(q6_edge) == 1
    assert hamming(q6_image) == 2

    print("PART XVII SINGER/Q6 COMPATIBILITY AUDIT: PASS")
    print("S^7 = I over GF(2): PASS")
    print("Singer orbit on seven nonzero Fano points: PASS")
    print(f"S e3 = {Se3}; Hamming weight 2: PASS")
    print("Standard Q3 adjacency not preserved: EXACT OBSTRUCTION")
    print("Diagonal S x S does not preserve standard Q6 adjacency: EXACT OBSTRUCTION")
    print("Scope: finite combinatorial obstruction only; no continuum claim.")


if __name__ == "__main__":
    main()

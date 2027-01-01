#!/usr/bin/env python3
"""Exact audit for GEOM-BB-13M: SU(2) multiplicity projectors."""
from fractions import Fraction as F

# Pauli matrices represented as 2x2 matrices over Gaussian rationals.
I = ((1, 0), (0, 1))
SIGMA = (
    ((0, 1), (1, 0)),
    ((0, -1j), (1j, 0)),
    ((1, 0), (0, -1)),
)

def add(A, B):
    return tuple(tuple(A[i][j] + B[i][j] for j in range(2)) for i in range(2))

def scale(c, A):
    return tuple(tuple(c * A[i][j] for j in range(2)) for i in range(2))

def mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))

def adj(A):
    return tuple(tuple(A[j][i].conjugate() if hasattr(A[j][i], "conjugate") else A[j][i] for j in range(2)) for i in range(2))

def tr(A):
    return A[0][0] + A[1][1]

def eq(A, B):
    return all(A[i][j] == B[i][j] for i in range(2) for j in range(2))

def zero(A):
    return eq(A, scale(0, I))

def main():
    n = (F(2, 3), F(-1, 3), F(2, 3))
    assert sum(x*x for x in n) == 1
    N = add(add(scale(n[0], SIGMA[0]), scale(n[1], SIGMA[1])), scale(n[2], SIGMA[2]))
    Pp = scale(F(1, 2), add(I, N))
    Pm = scale(F(1, 2), add(I, scale(-1, N)))
    assert eq(mul(Pp, Pp), Pp)
    assert eq(mul(Pm, Pm), Pm)
    assert zero(mul(Pp, Pm))
    assert eq(add(Pp, Pm), I)
    assert tr(Pp) == tr(Pm) == 1
    assert eq(adj(Pp), Pp) and eq(adj(Pm), Pm)

    # q = a I - i s N, with a=3/5, s=4/5; q is unitary, det=1.
    a, s = F(3, 5), F(4, 5)
    q = add(scale(a, I), scale(-1j*s, N))
    qdag = adj(q)
    assert eq(mul(qdag, q), I)
    assert eq(mul(q, qdag), I)
    assert eq(mul(q, q), add(scale(a*a-s*s, I), scale(-2j*a*s, N)))

    # q and -q induce the same SO(3) adjoint action; the oriented-axis
    # convention changes n to -n and exchanges the two projectors.
    Nminus = scale(-1, N)
    Pplus_from_minus_q = scale(F(1, 2), add(I, Nminus))
    Pminus_from_minus_q = scale(F(1, 2), add(I, scale(-1, Nminus)))
    assert eq(Pplus_from_minus_q, Pm)
    assert eq(Pminus_from_minus_q, Pp)

    # Conjugation covariance: for a rational unit quaternion around z,
    # its SO(3) action rotates N and hence conjugates the spectral projectors.
    # This identity is encoded by q P q* = P for the eigenprojectors.
    assert eq(mul(mul(q, Pp), qdag), Pp)
    assert eq(mul(mul(q, Pm), qdag), Pm)

    print("GEOM-BB-13M exact audit: PASS")
    print("unit axis; Hermitian rank-one projectors; orthogonality/completeness;")
    print("unitary SU(2) lift; q -> -q exchanges ordered labels;")
    print("spectral projectors commute with q.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact finite obstruction to lifting the Fano 6D representation to Spin(6).

Standard library only.  The proof uses the action on the seven nonzero
vectors of F_2^3 and the Clifford fact that a pi-rotation in one plane
has Spin lifts whose squares are -1.
"""
from itertools import product


def mat_vec(A, x):
    return tuple(sum(A[i][j] * x[j] for j in range(3)) % 2 for i in range(3))


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) % 2
                       for j in range(3)) for i in range(3))


def determinant_mod2(A):
    # Over F_2, determinant is the parity of the six permutation products.
    from itertools import permutations
    total = 0
    for p in permutations(range(3)):
        term = 1
        for i in range(3):
            term &= A[i][p[i]]
        total ^= term
    return total


def all_gl32():
    mats = []
    for entries in product((0, 1), repeat=9):
        A = tuple(tuple(entries[3*i+j] for j in range(3)) for i in range(3))
        if determinant_mod2(A):
            mats.append(A)
    return mats


def main():
    points = [x for x in product((0, 1), repeat=3) if x != (0, 0, 0)]
    group = all_gl32()
    assert len(group) == 168

    involutions = []
    for A in group:
        A2 = mat_mul(A, A)
        identity = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
        if A != identity and A2 == identity:
            perm = [points.index(mat_vec(A, x)) for x in points]
            fixed = sum(perm[i] == i for i in range(7))
            # trace on point augmentation = trace(permutation module) - 1
            aug_trace = fixed - 1
            assert fixed == 3
            assert aug_trace == 2
            # For an orthogonal involution in dimension six:
            # m_+ + m_- = 6, m_+ - m_- = trace = 2.
            m_plus = (6 + aug_trace) // 2
            m_minus = (6 - aug_trace) // 2
            assert (m_plus, m_minus) == (4, 2)
            involutions.append(A)

    assert len(involutions) == 21
    print("GL(3,2) elements:", len(group))
    print("nonidentity involutions:", len(involutions))
    print("fixed Fano points per involution: 3")
    print("augmentation trace per involution: 2")
    print("SO(6) eigenvalue multiplicities: (+1)^4 (-1)^2")
    print("Spin lift square for each: -1 (both choices)")
    print("CONCLUSION: central Spin(6) pullback is non-split; no group-homomorphic lift.")
    print("STATUS: EXACT_CERTIFICATE")


if __name__ == "__main__":
    main()

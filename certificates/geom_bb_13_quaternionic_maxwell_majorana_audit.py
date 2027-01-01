#!/usr/bin/env python3
"""Exact finite algebra audit for GEOM-BB-13 (standard library only)."""
from __future__ import annotations

import json
from fractions import Fraction


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def matadd(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def matscale(c, a):
    return [[c * x for x in row] for row in a]


def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def zero(a):
    return all(x == 0 for row in a for x in row)


def kron(a, b):
    out = []
    for ar in a:
        for br in b:
            row = []
            for av in ar:
                row.extend(av * x for x in br)
            out.append(row)
    return out


def mmul_complex(a, b):
    n, m, p = len(a), len(b), len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(m))
             for j in range(p)] for i in range(n)]


def madd_complex(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def mscale_complex(c, a):
    return [[c * x for x in row] for row in a]


def is_zero_complex(a):
    return all(x == 0 for row in a for x in row)


def majorana_matrices():
    I = [[1, 0], [0, 1]]
    X = [[0, 1], [1, 0]]
    Y = [[0, -1j], [1j, 0]]
    Z = [[1, 0], [0, -1]]
    out = []
    for mode in range(3):
        prefix = [Z] * mode
        suffix = [I] * (2 - mode)
        out.append(_kron_many(prefix + [X] + suffix))
        out.append(_kron_many(prefix + [Y] + suffix))
    return out


def _kron_many(items):
    result = [[1]]
    for item in items:
        result = kron(result, item)
    return result


def audit():
    # Exact Hermitian-matrix determinant identities (all quantities rational).
    c, t, x, y, z = map(Fraction, (3, 2, 1, -2, 4))
    det_x = (c*t + z)*(c*t - z) - x*x - y*y
    minkowski = c*c*t*t - x*x - y*y - z*z
    assert det_x == minkowski

    E, px, py, pz, mass, cc = map(Fraction, (18, 0, 0, 0, 2, 3))
    det_p = (E/cc + pz)*(E/cc - pz) - px*px - py*py
    shell = E*E/(cc*cc) - px*px - py*py - pz*pz
    assert det_p == shell
    assert shell == mass*mass*cc*cc

    # The duality quarter-turn on (E, cB): D^2=-I, D^4=I.
    D = [[0, -1], [1, 0]]
    D2 = matmul(D, D)
    D4 = matmul(D2, D2)
    assert D2 == matscale(-1, eye(2))
    assert D4 == eye(2)

    # Regular C3 action on R^3, restricted to the augmentation ideal sum(x_i)=0.
    R = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    R2 = matmul(R, R)
    I3 = eye(3)
    # Test (R^2+R+I)v=0 on a basis of the balanced plane.
    basis = [[1, -1, 0], [0, 1, -1]]
    for v in basis:
        col = [[q] for q in v]
        lhs = matmul(matadd(matadd(R2, R), I3), col)
        assert zero(lhs)
    assert matmul(R2, R) == I3

    # Six JW Majorana generators on an 8-dimensional Hilbert space.
    gammas = majorana_matrices()
    I8 = eye(8)
    for j in range(6):
        for k in range(6):
            anti = madd_complex(mmul_complex(gammas[j], gammas[k]),
                                mmul_complex(gammas[k], gammas[j]))
            target = mscale_complex(2 if j == k else 0, I8)
            assert is_zero_complex(madd_complex(anti, mscale_complex(-1, target)))

    # Pair (gamma_j, gamma_{j+3}) to form three complex fermionic modes.
    aa, adag = [], []
    for j in range(3):
        aa.append(mscale_complex(0.5, madd_complex(
            gammas[j], mscale_complex(1j, gammas[j+3]))))
        adag.append(mscale_complex(0.5, madd_complex(
            gammas[j], mscale_complex(-1j, gammas[j+3]))))
    for j in range(3):
        for k in range(3):
            anti = madd_complex(mmul_complex(aa[j], adag[k]),
                                mmul_complex(adag[k], aa[j]))
            target = mscale_complex(1 if j == k else 0, I8)
            assert is_zero_complex(madd_complex(anti, mscale_complex(-1, target)))
            anti_aa = madd_complex(mmul_complex(aa[j], aa[k]),
                                   mmul_complex(aa[k], aa[j]))
            anti_adag = madd_complex(mmul_complex(adag[j], adag[k]),
                                     mmul_complex(adag[k], adag[j]))
            assert is_zero_complex(anti_aa)
            assert is_zero_complex(anti_adag)

    # Swapping gamma_j <-> gamma_{j+3} is an involution and sends a_j -> i a_j^dagger.
    # This is checked algebraically from the defining expression.
    swap = [3, 4, 5, 0, 1, 2]
    swap_square = all(swap[swap[j]] == j for j in range(6))
    swap_formula = True
    for j in range(3):
        # S(a_j) = (gamma_{j+3} + i gamma_j)/2 = i a_j^dagger.
        lhs = mscale_complex(0.5, madd_complex(
            gammas[j+3], mscale_complex(1j, gammas[j])))
        rhs = mscale_complex(1j, adag[j])
        swap_formula &= is_zero_complex(madd_complex(lhs, mscale_complex(-1, rhs)))
    assert swap_square and swap_formula

    return {
        "status": "PASS",
        "exact": True,
        "checks": {
            "hermitian_four_vector_determinant": "PASS",
            "four_momentum_determinant": "PASS",
            "maxwell_duality_order_four": "PASS",
            "C3_augmentation_ideal_relation": "PASS",
            "six_majorana_Clifford_CAR": "PASS",
            "three_complex_fermion_modes_CAR": "PASS",
            "Majorana_pair_swap_is_involution": "PASS",
            "Majorana_pair_swap_a_to_i_adag": "PASS"
        },
        "dimensions": {
            "real_group_algebra_R_C3": 3,
            "trivial_plus_complex_ideal": "1 + 2",
            "two_copies_real_dimension": 6,
            "Majorana_generators": 6,
            "fermion_modes": 3,
            "irreducible_complex_Hilbert_dimension": 8
        },
        "scope": "finite algebra only; no physical Fano/Maxwell/material intertwiner certified"
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

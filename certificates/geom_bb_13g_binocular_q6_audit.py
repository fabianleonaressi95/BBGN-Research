#!/usr/bin/env python3
"""Exact finite audit for GEOM-BB-13G (standard library only)."""
from fractions import Fraction as F


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return [list(row) for row in zip(*A)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))


def block(A, B):
    z = [[0]*3 for _ in range(3)]
    return [A[i]+z[i] for i in range(3)] + [z[i]+B[i] for i in range(3)]


def audit():
    # Exact quarter-turns around z: noncommuting frames make the relative
    # invariant and the independent-action distinction non-vacuous.
    I = eye(3)
    Rz90 = [[0,-1,0],[1,0,0],[0,0,1]]
    Rz180 = [[-1,0,0],[0,-1,0],[0,0,1]]
    S = Rz90
    RL, RR = I, Rz90
    Q = mm(tr(RL), RR)
    Q_common = mm(tr(mm(S, RL)), mm(S, RR))
    assert Q == Q_common
    assert det3(RL) == det3(RR) == det3(S) == 1

    # Independent left/right frame changes generally alter Q_bin.
    SL, SR = I, Rz180
    Q_independent = mm(tr(mm(SL, RL)), mm(SR, RR))
    assert Q_independent != Q

    # Diagonal and independent block actions are orthogonal 6x6 matrices.
    D = block(S, S)
    X = block(Rz90, Rz180)
    assert mm(tr(D), D) == eye(6)
    assert mm(tr(X), X) == eye(6)

    # Clifford relation preservation follows from orthogonality:
    # {gamma'_a,gamma'_b}=2 (O O^T)_ab = 2 delta_ab.
    # Check O O^T exactly for both actions.
    assert mm(D, tr(D)) == eye(6)
    assert mm(X, tr(X)) == eye(6)

    # Rectified pinhole stereo, exact rational example:
    # f=1000 px, B=3/20 m, Z=3 m -> d=50 px.
    f, B, Z = F(1000), F(3,20), F(3)
    disparity = f*B/Z
    assert disparity == 50
    assert f*B/disparity == Z

    # A common rigid translation cancels from the baseline difference.
    rL = [F(1), F(2), F(0)]
    rR = [F(4), F(2), F(0)]
    t = [F(7), F(-3), F(5)]
    b = [rR[i]-rL[i] for i in range(3)]
    b_after = [(rR[i]+t[i])-(rL[i]+t[i]) for i in range(3)]
    assert b == b_after == [F(3), F(0), F(0)]

    return {
        "status": "PASS",
        "exact": True,
        "common_frame_relative_Q_invariant": True,
        "independent_eye_frame_changes_alter_Q_generically": True,
        "diagonal_SO3_embeds_in_SO6": True,
        "independent_block_SO3xSO3_embeds_in_SO6": True,
        "Clifford_anticommutator_preserved": True,
        "rectified_pinhole_example": {
            "f_px": 1000, "baseline_m": "3/20", "depth_m": 3,
            "disparity_px": 50
        },
        "baseline_translation_invariant": True,
        "scope": "finite algebra and calibrated pinhole identity; no physical Q6-eye identification or Lorentzian lift"
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

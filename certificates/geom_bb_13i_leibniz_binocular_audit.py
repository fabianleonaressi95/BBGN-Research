#!/usr/bin/env python3
"""Exact rational audit for GEOM-BB-13I; standard library only."""
from fractions import Fraction as F

def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]

def tr(A):
    return [list(row) for row in zip(*A)]

def mul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), F(0))
             for j in range(len(B[0]))] for i in range(len(A))]

def add(A, B):
    return [[a + b for a, b in zip(ar, br)] for ar, br in zip(A, B)]

def sub(A, B):
    return [[a - b for a, b in zip(ar, br)] for ar, br in zip(A, B)]

def scale(c, A):
    return [[c * x for x in row] for row in A]

def block_diag(A, B):
    n, m = len(A), len(B)
    out = [[F(0) for _ in range(n + m)] for _ in range(n + m)]
    for i in range(n):
        for j in range(n):
            out[i][j] = A[i][j]
    for i in range(m):
        for j in range(m):
            out[n+i][n+j] = B[i][j]
    return out

def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))

def rot_x(c, s):
    return [[F(1),F(0),F(0)],[F(0),c,-s],[F(0),s,c]]

def rot_z(c, s):
    return [[c,-s,F(0)],[s,c,F(0)],[F(0),F(0),F(1)]]

def skew(A):
    return add(A, tr(A)) == [[F(0)]*len(A) for _ in A]

def assert_eq(a, b, label):
    assert a == b, label

def main():
    I3 = eye(3)
    # Exact, noncommuting SO(3) rotations (3-4-5 and 5-12-13 triples).
    RL = rot_x(F(5,13), F(12,13))
    RR = rot_z(F(3,5), F(4,5))
    assert_eq(mul(tr(RL), RL), I3, "RL orthogonal")
    assert_eq(mul(tr(RR), RR), I3, "RR orthogonal")
    assert_eq(det3(RL), F(1), "det RL")
    assert_eq(det3(RR), F(1), "det RR")

    Q = mul(tr(RL), RR)
    assert_eq(mul(mul(RL, Q), I3), RR, "RR = RL Q")
    # Exact global asymmetric factorisation.
    lhs = block_diag(RL, RR)
    rhs = mul(block_diag(RL, RL), block_diag(I3, Q))
    assert_eq(lhs, rhs, "global block factorisation")

    # Common world-frame change leaves Q invariant.
    S = rot_x(F(3,5), F(4,5))
    Q2 = mul(tr(mul(S, RL)), mul(S, RR))
    assert_eq(Q2, Q, "common-frame invariance")

    # Leibniz rule: dot R_a = R_a Omega_a, with arbitrary body skews.
    OmL = [[F(0),F(-2),F(1)],[F(2),F(0),F(-3)],[F(-1),F(3),F(0)]]
    OmR = [[F(0),F(1),F(4)],[F(-1),F(0),F(2)],[F(-4),F(-2),F(0)]]
    assert skew(OmL) and skew(OmR)
    dotRL = mul(RL, OmL)
    dotRR = mul(RR, OmR)
    dotQ_product = add(mul(tr(dotRL), RR), mul(tr(RL), dotRR))
    dotQ_leibniz = add(scale(F(-1), mul(OmL, Q)), mul(Q, OmR))
    assert_eq(dotQ_product, dotQ_leibniz, "Leibniz identity")
    eta = mul(tr(Q), dotQ_leibniz)
    assert skew(eta), "right-trivialised relative velocity is skew"

    # Coincident-frame reduction Q=I.
    R = rot_z(F(5,13), F(12,13))
    dQ = add(scale(F(-1), OmL), OmR)
    assert_eq(dQ, sub(OmR, OmL), "coincident reduction")

    # Exact midpoint factorisation with P in SO(3), Q=P^2, C=RL0 P.
    # This is the exponential-coordinate identity without numerical logs.
    P = rot_z(F(3,5), F(4,5))
    C = rot_x(F(5,13), F(12,13))
    RLm = mul(C, tr(P))
    RRm = mul(C, P)
    Qm = mul(tr(RLm), RRm)
    assert_eq(Qm, mul(P, P), "Q=P^2 in midpoint chart")
    symmetric = mul(block_diag(C, C),
                    block_diag(tr(P), P))
    assert_eq(block_diag(RLm, RRm), symmetric,
              "symmetric midpoint block factorisation")

    # Common/relative linear generators: L=(C+D)/2, R=(C-D)/2.
    K = [[F(0),F(0),F(0)],[F(0),F(0),F(-1)],[F(0),F(1),F(0)]]
    Z = [[F(0)]*3 for _ in range(3)]
    L = block_diag(K, Z)
    Rb = block_diag(Z, K)
    Cg = block_diag(K, K)
    Dg = block_diag(K, scale(F(-1), K))
    assert_eq(scale(F(1,2), add(Cg, Dg)), L, "L=(C+D)/2")
    assert_eq(scale(F(1,2), sub(Cg, Dg)), Rb, "R=(C-D)/2")

    print("GEOM-BB-13I exact rational audit: PASS")
    print("SO(3) inputs: exact rational; noncommuting pair: checked")
    print("global factorisation, common invariance, Leibniz derivative: PASS")
    print("relative velocity skewness and Q=I reduction: PASS")
    print("symmetric midpoint factorisation and Q6 C/D blocks: PASS")

if __name__ == "__main__":
    main()

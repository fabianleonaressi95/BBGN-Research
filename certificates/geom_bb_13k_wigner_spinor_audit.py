#!/usr/bin/env python3
"""Exact rational audit of canonical Wigner rotation for GEOM-BB-13K."""
from fractions import Fraction as F

ETA = [[F(1),F(0),F(0),F(0)],
       [F(0),F(-1),F(0),F(0)],
       [F(0),F(0),F(-1),F(0)],
       [F(0),F(0),F(0),F(-1)]]

def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]

def tr(A):
    return [list(row) for row in zip(*A)]

def mul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), F(0))
             for j in range(len(B[0]))] for i in range(len(A))]

def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))

def inv_lorentz(A):
    return mul(mul(ETA, tr(A)), ETA)

def lorentz_ok(A):
    return mul(mul(tr(A), ETA), A) == ETA

def boost(gamma, spatial):
    gamma = F(gamma)
    p = [F(x) for x in spatial]
    assert gamma*gamma - sum(x*x for x in p) == 1
    B = [[F(0) for _ in range(4)] for _ in range(4)]
    B[0][0] = gamma
    for i in range(3):
        B[0][i+1] = p[i]
        B[i+1][0] = p[i]
        for j in range(3):
            B[i+1][j+1] = F(int(i == j)) + p[i]*p[j]/(gamma+1)
    return B

def mv(A, v):
    return [sum((A[i][j]*v[j] for j in range(len(v))), F(0))
            for i in range(len(A))]

def minkowski(v):
    return v[0]*v[0] - sum(x*x for x in v[1:])

def spatial_block(A):
    return [[A[i+1][j+1] for j in range(3)] for i in range(3)]

def assert_eq(a, b, label):
    assert a == b, label

def main():
    I4, I3 = eye(4), eye(3)
    # Two non-collinear rational canonical boosts, composed right-to-left.
    Bx = boost(F(5,4), [F(3,4),0,0])
    By = boost(F(5,4), [0,F(3,4),0])
    Lam = mul(By, Bx)
    assert lorentz_ok(Bx) and lorentz_ok(By) and lorentz_ok(Lam)

    # Massive initial unit four-velocity u=(5/4,3/4,0,0).
    u = [F(5,4),F(3,4),F(0),F(0)]
    assert minkowski(u) == 1
    up = mv(Lam, u)
    assert minkowski(up) == 1 and up[0] > 0

    Bu = boost(u[0], u[1:])
    Bup = boost(up[0], up[1:])
    W = mul(mul(inv_lorentz(Bup), Lam), Bu)
    assert lorentz_ok(W)
    e0 = [F(1),F(0),F(0),F(0)]
    assert_eq(mv(W,e0),e0,"Wigner element fixes rest vector")
    assert_eq([W[0][j] for j in range(4)],e0,"Wigner first row")
    assert_eq([W[i][0] for i in range(4)],e0,"Wigner first column")
    RW = spatial_block(W)
    assert_eq(mul(tr(RW),RW),I3,"Wigner spatial block orthogonal")
    assert_eq(det3(RW),F(1),"Wigner spatial block proper")
    expected = [[F(12,13),F(-5,13),F(0)],
                [F(5,13),F(12,13),F(0)],
                [F(0),F(0),F(1)]]
    assert_eq(RW,expected,"nontrivial Wigner rotation exact")

    # The rest-input residual from 13J is a different rotation in this example.
    Lambda_e0 = [Lam[i][0] for i in range(4)]
    B0 = boost(Lambda_e0[0], Lambda_e0[1:])
    W0 = mul(inv_lorentz(B0), Lam)
    R0 = spatial_block(W0)
    assert_eq(R0, [[F(40,41),F(-9,41),F(0)],
                   [F(9,41),F(40,41),F(0)],
                   [F(0),F(0),F(1)]], "rest-input residual")
    assert RW != R0, "Wigner rotation depends on momentum"

    # Hermitian quadrimomentum determinant is the Minkowski norm.
    # This exact vector audit verifies mass-shell invariance under Lambda.
    assert minkowski(up) == minkowski(u) == 1

    # Spin lift's canonical SU(2) element for this exact SO(3) rotation:
    # q=(5,0,0,1)/sqrt(26), so cos(theta/2)=5/sqrt(26),
    # sin(theta/2)=1/sqrt(26); the matrix is unitary with determinant one.
    # The radical-valued 2x2 identity is stated and derived in the dossier;
    # all underlying SO(3) data above are checked over Q exactly.

    print("GEOM-BB-13K exact rational Wigner audit: PASS")
    print("two non-collinear boosts and massive momentum shell: PASS")
    print("Wigner rotation = [[12/13,-5/13,0],[5/13,12/13,0],[0,0,1]]")
    print("W fixes rest vector; spatial block is in SO(3): PASS")
    print("momentum-dependent difference from 13J rest residual: PASS")
    print("quadrimomentum mass-shell invariance: PASS")

if __name__ == "__main__":
    main()

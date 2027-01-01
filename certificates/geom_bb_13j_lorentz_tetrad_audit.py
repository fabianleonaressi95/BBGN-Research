#!/usr/bin/env python3
"""Exact rational Lorentz/tetrad audit for GEOM-BB-13J."""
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
    return [[c*x for x in row] for row in A]

def eta4():
    return [[F(1),F(0),F(0),F(0)],
            [F(0),F(-1),F(0),F(0)],
            [F(0),F(0),F(-1),F(0)],
            [F(0),F(0),F(0),F(-1)]]

def lorentz_inverse(A):
    E = eta4()
    return mul(mul(E, tr(A)), E)

def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))

def block_spatial(R):
    out = [[F(0) for _ in range(4)] for _ in range(4)]
    out[0][0] = F(1)
    for i in range(3):
        for j in range(3):
            out[i+1][j+1] = R[i][j]
    return out

def boost_x(beta):
    b = F(beta)
    g = 1 / (1-b*b)**F(1,2) if False else None
    # Rational gamma is supplied through the Pythagorean pair below.
    raise NotImplementedError

def boost_from_gamma_p(gamma, p):
    gamma = F(gamma)
    p = [F(x) for x in p]
    assert gamma*gamma - sum(x*x for x in p) == 1
    out = [[F(0) for _ in range(4)] for _ in range(4)]
    out[0][0] = gamma
    for i in range(3):
        out[0][i+1] = p[i]
        out[i+1][0] = p[i]
        for j in range(3):
            out[i+1][j+1] = F(int(i == j)) + p[i]*p[j]/(gamma+1)
    return out

def lorentz_ok(A):
    E = eta4()
    return mul(mul(tr(A), E), A) == E

def lorentz_generator_ok(A):
    E = eta4()
    return add(mul(tr(A), E), mul(E, A)) == [[F(0)]*4 for _ in range(4)]

def matvec(A, v):
    return [sum((A[i][j]*v[j] for j in range(len(v))), F(0))
            for i in range(len(A))]

def assert_eq(a,b,label):
    assert a == b, label

def main():
    I3, I4 = eye(3), eye(4)
    # Exact rational boosts: beta=3/5 -> gamma=5/4, p=gamma beta=3/4.
    BL = boost_from_gamma_p(F(5,4), [F(3,4),0,0])
    BR = boost_from_gamma_p(F(13,12), [0,F(5,12),0])
    # Exact rational spatial rotations, represented as tetrad-preserving matrices.
    Rz = [[F(3,5),F(-4,5),F(0)],
          [F(4,5),F(3,5),F(0)],
          [F(0),F(0),F(1)]]
    Rx = [[F(1),F(0),F(0)],
          [F(0),F(5,13),F(-12,13)],
          [F(0),F(12,13),F(5,13)]]
    SL, SR = block_spatial(Rz), block_spatial(Rx)
    EL = mul(BL, SL)
    ER = mul(BR, SR)
    assert lorentz_ok(EL) and lorentz_ok(ER), "input tetrads Lorentz"
    assert_eq(det3([[EL[i+1][j+1] for j in range(3)] for i in range(3)]), F(1),
              "spatial rotation determinant L")
    Lam = mul(lorentz_inverse(EL), ER)
    assert lorentz_ok(Lam), "relative Lorentz matrix"

    # Common inertial frame S acts on the left and cancels in E_L^-1 E_R.
    S = mul(boost_from_gamma_p(F(5,4), [0,F(3,4),0]), block_spatial(Rz))
    assert lorentz_ok(S)
    Lam_common = mul(lorentz_inverse(mul(S,EL)), mul(S,ER))
    assert_eq(Lam_common, Lam, "common left-frame invariance")

    # Exact Leibniz derivative: dot E_a = E_a Omega_a.
    OmL = [[F(0),F(2),F(-1),F(3)],
           [F(2),F(0),F(-4),F(5)],
           [F(-1),F(-4),F(0),F(6)],
           [F(3),F(5),F(6),F(0)]]
    OmR = [[F(0),F(-3),F(2),F(1)],
           [F(-3),F(0),F(7),F(-2)],
           [F(2),F(7),F(0),F(4)],
           [F(1),F(-2),F(4),F(0)]]
    assert lorentz_generator_ok(OmL) and lorentz_generator_ok(OmR)
    dotEL, dotER = mul(EL, OmL), mul(ER, OmR)
    dotLam_product = add(scale(F(-1), mul(mul(lorentz_inverse(EL),
                                             mul(OmL, EL)), Lam)),
                         mul(mul(lorentz_inverse(EL), dotER), I4))
    # Since E_L^-1 dot E_L = Omega_L and E_L^-1 dot E_R = Lambda Omega_R:
    dotLam_rhs = add(scale(F(-1), mul(OmL, Lam)), mul(Lam, OmR))
    assert_eq(dotLam_product, dotLam_rhs, "Leibniz identity")
    right_velocity = add(OmR, scale(F(-1), mul(mul(lorentz_inverse(Lam), OmL), Lam)))
    assert lorentz_generator_ok(right_velocity), "relative body generator is Lorentz"

    # Exact finite boost/rotation split relative to e0.
    u = [Lam[i][0] for i in range(4)]
    gamma, p = u[0], u[1:]
    assert gamma*gamma - sum(x*x for x in p) == 1
    B = boost_from_gamma_p(gamma, p)
    assert lorentz_ok(B)
    e0 = [F(1),F(0),F(0),F(0)]
    assert_eq(matvec(B,e0),u,"canonical boost maps e0 to Lambda e0")
    Rrel = mul(lorentz_inverse(B), Lam)
    assert lorentz_ok(Rrel)
    assert_eq(matvec(Rrel,e0),e0,"residual fixes time axis")
    # Lorentz + fixes e0 => block diag(1,R3), R3 in SO(3).
    assert_eq([Rrel[i][0] for i in range(4)], e0, "R first column")
    assert_eq([Rrel[0][j] for j in range(4)], e0, "R first row")
    R3 = [[Rrel[i+1][j+1] for j in range(3)] for i in range(3)]
    assert_eq(mul(tr(R3),R3),I3,"residual spatial orthogonality")
    assert_eq(det3(R3),F(1),"residual spatial orientation")
    assert_eq(mul(B,Rrel),Lam,"boost-rotation reconstruction")

    # Algebraic obstruction: no nontrivial homomorphism so(1,3)->so(6).
    # Encoded as the theorem statement in dossier; audit confirms Lorentz boosts
    # are eta-skew but not Euclidean-skew in this 4D defining representation.
    assert not (tr(OmL) == scale(F(-1),OmL)), "not a Euclidean-skew condition"

    print("GEOM-BB-13J exact rational Lorentz audit: PASS")
    print("tetrads, relative Lorentz matrix, common-frame invariance: PASS")
    print("Leibniz derivative and Lorentz-algebra closure: PASS")
    print("canonical boost + residual SO(3) factorisation: PASS")

if __name__ == "__main__":
    main()

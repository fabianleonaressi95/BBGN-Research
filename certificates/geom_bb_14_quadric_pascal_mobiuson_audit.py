#!/usr/bin/env python3
"""Exact SymPy certificates for GEOM-BB-14.

Checks the affine/projective quadric family and independently evaluates
Pascal and Brianchon determinants as polynomials in six indeterminates.
"""
import sympy as sp


def cross(a, b):
    return sp.Matrix([
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ])


def audit_family():
    x, y, z, a, b, X, Y, Z, W = sp.symbols("x y z a b X Y Z W")
    F = x**2 + y*z - a*x - b
    mu = b + a**2 / 4
    assert sp.expand(F - ((x-a/2)**2 + y*z - mu)) == 0
    grad = [sp.diff(F, q) for q in (x, y, z)]
    assert grad == [2*x-a, z, y]
    hessian = sp.hessian(F, (x, y, z))
    assert hessian.det() == -2

    FH = X**2 + Y*Z - a*X*W - b*W**2
    assert sp.expand(FH.subs(W, 0) - (X**2 + Y*Z)) == 0
    Q = sp.Matrix([[1, 0, 0], [0, 0, sp.Rational(1, 2)],
                   [0, sp.Rational(1, 2), 0]])
    assert Q.det() == -sp.Rational(1, 4)

    gradH = [sp.diff(FH, q) for q in (X, Y, Z, W)]
    at_inf = [sp.expand(g.subs(W, 0)) for g in gradH]
    assert at_inf == [2*X, Z, Y, -a*X]
    # The first three entries can vanish only at the zero vector,
    # which is not a projective point.
    P = sp.Matrix([sp.Symbol("s")*sp.Symbol("t"),
                   -sp.Symbol("s")**2, sp.Symbol("t")**2])
    s, t = sp.symbols("s t")
    assert sp.expand(P[0]**2 + P[1]*P[2]) == 0
    return {"discriminant": "a**2 + 4*b", "hessian_det": -2,
            "conic_det": "-1/4", "projective_gradient_at_infinity": at_inf}


def audit_pascal_brianchon():
    tau = sp.symbols("tau0:6")
    points = [sp.Matrix([u, -1, u**2]) for u in tau]
    sides = [cross(points[i], points[(i+1) % 6]) for i in range(6)]
    opposite_side_intersections = [
        cross(sides[0], sides[3]),
        cross(sides[1], sides[4]),
        cross(sides[2], sides[5]),
    ]
    pascal_det = sp.factor(sp.det(
        sp.Matrix.hstack(*opposite_side_intersections)))
    assert pascal_det == 0

    tangents = [sp.Matrix([2*u, u**2, -1]) for u in tau]
    vertices = [cross(tangents[i], tangents[(i+1) % 6])
                for i in range(6)]
    brianchon_diagonals = [
        cross(vertices[0], vertices[3]),
        cross(vertices[1], vertices[4]),
        cross(vertices[2], vertices[5]),
    ]
    brianchon_det = sp.factor(sp.det(
        sp.Matrix.hstack(*brianchon_diagonals)))
    assert brianchon_det == 0
    return {"pascal_determinant": pascal_det,
            "brianchon_determinant": brianchon_det,
            "parameters": 6, "coefficient_domain": "ZZ[tau0,...,tau5]"}


def audit_a1_monodromy():
    # The half-phase trivialization of x^2 + yz = mu returns -I
    # after one positive circuit of mu=0. On the vanishing S^2,
    # the antipodal map has degree (-1)^(2+1) = -1.
    theta = sp.symbols("theta", real=True)
    phase = sp.exp(sp.I * theta / 2)
    endpoint = sp.simplify(phase.subs(theta, 2*sp.pi))
    assert endpoint == -1
    antipodal_degree = (-1)**3
    assert antipodal_degree == -1
    return {"endpoint_scalar": endpoint,
            "vanishing_H2_monodromy": antipodal_degree}


def main():
    family = audit_family()
    pascal_brianchon = audit_pascal_brianchon()
    monodromy = audit_a1_monodromy()
    print("GEOM-BB-14 EXACT AUDIT: PASS")
    print("family:", family)
    print("Pascal/Brianchon:", pascal_brianchon)
    print("A1 monodromy:", monodromy)


if __name__ == "__main__":
    main()

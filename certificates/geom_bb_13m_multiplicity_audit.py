#!/usr/bin/env python3
"""Exact SymPy audit for GEOM-BB-13M: SU(2) multiplicity projectors."""
from sympy import I, Matrix, Rational, eye, simplify

def check_zero(M):
    if getattr(M, "shape", None) is None:
        return simplify(M) == 0
    return all(simplify(x) == 0 for x in M)

def main():
    one = eye(2)
    sx = Matrix([[0, 1], [1, 0]])
    sy = Matrix([[0, -I], [I, 0]])
    sz = Matrix([[1, 0], [0, -1]])
    n = Matrix([Rational(2, 3), Rational(-1, 3), Rational(2, 3)])
    assert simplify((n.T*n)[0] - 1) == 0
    N = n[0]*sx + n[1]*sy + n[2]*sz
    Pp = (one + N)/2
    Pm = (one - N)/2

    assert check_zero(Pp*Pp - Pp)
    assert check_zero(Pm*Pm - Pm)
    assert check_zero(Pp*Pm)
    assert check_zero(Pp + Pm - one)
    assert simplify(Pp.trace() - 1) == 0
    assert simplify(Pm.trace() - 1) == 0
    assert check_zero(Pp.conjugate().T - Pp)
    assert check_zero(Pm.conjugate().T - Pm)

    # A rational unit SU(2) element with this axis.
    a, s = Rational(3, 5), Rational(4, 5)
    q = a*one - I*s*N
    assert check_zero(q.conjugate().T*q - one)
    assert check_zero(q.det() - 1)
    assert check_zero(q*Pp*q.conjugate().T - Pp)
    assert check_zero(q*Pm*q.conjugate().T - Pm)

    # The other lift -q gives the same SO(3) element and reverses the
    # oriented-axis convention, hence swaps the ordered projector labels.
    N_other = -N
    Pp_other = (one + N_other)/2
    Pm_other = (one - N_other)/2
    assert check_zero(Pp_other - Pm)
    assert check_zero(Pm_other - Pp)
    assert check_zero((-q).det() - 1)

    # Principal-chart axis-angle representative has scalar part > 0.
    # This selects an ordering locally, but the q and -q ambiguity returns
    # at the pi-rotation branch locus where the scalar part is zero.
    assert a > 0 and s > 0

    print("GEOM-BB-13M exact audit: PASS")
    print("unit axis; Hermitian rank-one projectors;")
    print("idempotence, orthogonality, completeness and trace;")
    print("unitary determinant-one lift; spectral commutation;")
    print("q -> -q swaps the ordered labels.")

if __name__ == "__main__":
    main()

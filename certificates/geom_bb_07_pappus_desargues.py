# Exact symbolic certificates for Pappus and Desargues.
# Requires Python 3 and SymPy. All computations are over the rational
# function field in algebraically independent symbols; no floating point.

import sympy as sp

def cross(u, v):
    return sp.Matrix(u).cross(sp.Matrix(v))

def line(P, Q):
    return cross(P, Q)

def meet(r, s):
    return cross(r, s)

# Pappus: two projective lines y=0 and y=1.
a, b, c, ap, bp, cp = sp.symbols("a b c ap bp cp")
A, B, C = (sp.Matrix(v) for v in ([a, 0, 1], [b, 0, 1], [c, 0, 1]))
Ap, Bp, Cp = (sp.Matrix(v) for v in ([ap, 1, 1], [bp, 1, 1], [cp, 1, 1]))

X = meet(line(A, Bp), line(Ap, B))
Y = meet(line(A, Cp), line(Ap, C))
Z = meet(line(B, Cp), line(Bp, C))
pappus_det = sp.factor(sp.det(sp.Matrix.hstack(X, Y, Z)))
assert pappus_det == 0, pappus_det

# Desargues: three pairs of corresponding vertices lie on rays
# through O=[0:0:1], with independent radial parameters.
a1, a2, b1, b2, c1, c2, la, lb, lc = sp.symbols(
    "a1 a2 b1 b2 c1 c2 la lb lc"
)
A = sp.Matrix([a1, a2, 1])
B = sp.Matrix([b1, b2, 1])
C = sp.Matrix([c1, c2, 1])
Ap = sp.Matrix([la*a1, la*a2, 1])
Bp = sp.Matrix([lb*b1, lb*b2, 1])
Cp = sp.Matrix([lc*c1, lc*c2, 1])

X = meet(line(A, B), line(Ap, Bp))
Y = meet(line(A, C), line(Ap, Cp))
Z = meet(line(B, C), line(Bp, Cp))
desargues_det = sp.factor(sp.det(sp.Matrix.hstack(X, Y, Z)))
assert desargues_det == 0, desargues_det

print("PAPPUS_DETERMINANT=0")
print("DESARGUES_DETERMINANT=0")
print("ARITHMETIC=exact symbolic")

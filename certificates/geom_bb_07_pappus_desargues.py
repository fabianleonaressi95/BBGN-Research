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

# Pascal: six points on the nonsingular conic X*Z - Y**2 = 0.
# Rational parametrization P(t)=[1:t:t^2]. The projective point at
# parameter infinity is [0:0:1]; the generic finite-parameter chart
# suffices for the polynomial identity, and the homogeneous theorem
# covers configurations with points/intersections at infinity.
t1, t2, t3, t4, t5, t6 = sp.symbols("t1 t2 t3 t4 t5 t6")

def conic_point(t):
    return sp.Matrix([1, t, t**2])

P1, P2, P3, P4, P5, P6 = (
    conic_point(t) for t in (t1, t2, t3, t4, t5, t6)
)
L1 = line(P1, P2)
L2 = line(P2, P3)
L3 = line(P3, P4)
L4 = line(P4, P5)
L5 = line(P5, P6)
L6 = line(P6, P1)

U = meet(L1, L4)
V = meet(L2, L5)
W = meet(L3, L6)
pascal_det = sp.factor(sp.det(sp.Matrix.hstack(U, V, W)))
assert pascal_det == 0, pascal_det

print("PASCAL_DETERMINANT=0")


# Fano plane PG(2,2), cyclic difference set D={0,1,3}, and Heawood graph.
# This is an exact finite combinatorial audit (integer arithmetic only).
from itertools import combinations
from collections import deque

FANO_POINTS = tuple(range(7))
FANO_LINES = tuple(
    frozenset((i, (i + 1) % 7, (i + 3) % 7))
    for i in FANO_POINTS
)

assert len(set(FANO_LINES)) == 7
assert all(len(line_) == 3 for line_ in FANO_LINES)
assert all(sum(p in line_ for line_ in FANO_LINES) == 3
           for p in FANO_POINTS)
assert all(sum(pair <= line_ for line_ in FANO_LINES) == 1
           for pair in map(frozenset, combinations(FANO_POINTS, 2)))

# Singer translation i -> i+1 preserves the seven-line family.
assert {frozenset((p + 1) % 7 for p in line_) for line_ in FANO_LINES} == set(FANO_LINES)

# Heawood incidence graph: point nodes ('p',i), line nodes ('l',j).
HEAWOOD = {}
for i in FANO_POINTS:
    HEAWOOD[("p", i)] = {
        ("l", j) for j, line_ in enumerate(FANO_LINES) if i in line_
    }
for j, line_ in enumerate(FANO_LINES):
    HEAWOOD[("l", j)] = {("p", i) for i in line_}

assert len(HEAWOOD) == 14
assert sum(map(len, HEAWOOD.values())) // 2 == 21
assert all(len(neighbors) == 3 for neighbors in HEAWOOD.values())
assert all(
    (u[0] == "p") != (v[0] == "p")
    for u, neighbors in HEAWOOD.items() for v in neighbors
)

def graph_girth(graph):
    best = float("inf")
    for root in graph:
        distances = {root: 0}
        parent = {root: None}
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in distances:
                    distances[v] = distances[u] + 1
                    parent[v] = u
                    queue.append(v)
                elif parent[u] != v:
                    best = min(best, distances[u] + distances[v] + 1)
    return best

assert graph_girth(HEAWOOD) == 6

print("FANO_POINTS=7")
print("FANO_LINES=7")
print("FANO_INCIDENCES=21")
print("SINGER_ORDER=7; INCIDENCE_PRESERVED=True")
print("HEAWOOD_VERTICES=14; EDGES=21; DEGREE=3; GIRTH=6")

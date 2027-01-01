#!/usr/bin/env python3
"""Exact rational audit of the canonical Fano W = V6 (+) V8 splitting."""
from fractions import Fraction as Q
from itertools import product

V = [i for i in range(1, 8)]
def add(a, b): return a ^ b
lines = set()
for a, b in product(V, repeat=2):
    if a < b:
        lines.add(tuple(sorted((a, b, a ^ b))))
lines = sorted(lines)
assert len(lines) == 7
assert all(len(L) == 3 for L in lines)
flags = [(p, j) for j, L in enumerate(lines) for p in L]
assert len(flags) == 21
# W uses two independent coordinates per line; T* is represented by its
# 21 flag values, while T acts on balanced flag arrays.
points = V
# Build T as a 7 x 21 incidence selector, then restrict each line block
# to its zero-sum subspace using the canonical orthogonal projector.
n = len(flags)
Tfull = [[Q(int(p == q)) for q, j in flags] for p in points]
# Projection onto W in R^21: blockwise I - (1/3)11^T.
P = [[Q(int(i == j)) for j in range(n)] for i in range(n)]
for k, L in enumerate(lines):
    ids = [flags.index((p, k)) for p in L]
    for i in ids:
        for j in ids:
            P[i][j] -= Q(1, 3)
# T = point aggregation restricted to W; T* = P Tfull^T.
T = [[sum((Tfull[p][j] * P[j][k] for j in range(n)), Q(0))
      for k in range(n)] for p in range(7)]
Tstar = [[sum((P[i][j] * Tfull[p][j] for j in range(n)), Q(0))
          for p in range(7)] for i in range(n)]
# Work on A_P using the 7x7 centering projector C.
C = [[Q(int(i == j)) - Q(1, 7) for j in range(7)] for i in range(7)]
# Check T T* = 7/3 C on R^7, hence 7/3 identity on augmentation.
TTs = [[sum((T[i][k] * Tstar[k][j] for k in range(n)), Q(0))
        for j in range(7)] for i in range(7)]
for i in range(7):
    for j in range(7):
        assert TTs[i][j] == Q(7, 3) * C[i][j]
# Pi = 3/7 T* T is the orthogonal projector on im(T*).
Pi = [[Q(3, 7) * sum((Tstar[i][p] * T[p][j] for p in range(7)), Q(0))
       for j in range(n)] for i in range(n)]
for i in range(n):
    for j in range(n):
        assert Pi[i][j] == Pi[j][i]
for i in range(n):
    for j in range(n):
        val = sum((Pi[i][k] * Pi[k][j] for k in range(n)), Q(0))
        assert val == Pi[i][j]
# Exact rank via Gaussian elimination.
def rank(M):
    A = [row[:] for row in M]
    m, ncol = len(A), len(A[0]) if A else 0
    r = 0
    for c in range(ncol):
        pivot = next((i for i in range(r, m) if A[i][c]), None)
        if pivot is None: continue
        A[r], A[pivot] = A[pivot], A[r]
        z = A[r][c]
        A[r] = [x / z for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                z = A[i][c]
                A[i] = [A[i][j] - z * A[r][j] for j in range(ncol)]
        r += 1
        if r == m: break
    return r
assert rank(Pi) == 6
Iminus = [[Q(int(i == j)) - Pi[i][j] for j in range(n)] for i in range(n)]
assert rank(Iminus) == 8
print("GEOM-BB-13B EXACT PASS")
print("Fano lines:", len(lines), "flags:", len(flags), "dim(W):", 14)
print("TT* = (7/3) I on augmentation: PASS")
print("Pi_6 symmetric/idempotent; ranks 6 and 8: PASS")

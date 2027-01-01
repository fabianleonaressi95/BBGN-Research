#!/usr/bin/env python3
"""Exact rational audit: Fano point augmentation -> six Euclidean Q6 axes."""
from itertools import product

def mm(A, B, mod=2):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) % mod
                       for j in range(len(B[0]))) for i in range(len(A)))

def imul(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))

def rank2(M):
    A=[list(row) for row in M]; r=0
    for c in range(3):
        pivot=next((i for i in range(r,3) if A[i][c]),None)
        if pivot is None: continue
        A[r],A[pivot]=A[pivot],A[r]
        for i in range(3):
            if i!=r and A[i][c]:
                A[i]=[x^y for x,y in zip(A[i],A[r])]
        r+=1
    return r

GL=[]
for vals in product(range(2), repeat=9):
    g=tuple(tuple(vals[3*i+j] for j in range(3)) for i in range(3))
    if rank2(g)==3: GL.append(g)
assert len(GL)==168

def act(g, x):
    v=[(x>>i)&1 for i in range(3)]
    w=[sum(g[i][j]*v[j] for j in range(3))%2 for i in range(3)]
    return sum(w[i]<<i for i in range(3))

# A_P = {y in R^7 : sum y_p=0}; use rational basis b_j=e_j-e_7.
# Its Gram matrix is G=I_6+J_6.
G=tuple(tuple((1 if i==j else 0)+1 for j in range(6)) for i in range(6))

def rho(g):
    g7=act(g,7)
    return tuple(tuple((1 if act(g,j+1)==i+1 else 0)
                       -(1 if g7==i+1 else 0)
                       for j in range(6)) for i in range(6))

R={g:rho(g) for g in GL}
# Exact preservation of the non-orthonormal basis Gram form.
for A in R.values():
    GA=tuple(tuple(sum(G[i][k]*A[k][j] for k in range(6))
                   for j in range(6)) for i in range(6))
    AtGA=tuple(tuple(sum(A[k][i]*GA[k][j] for k in range(6))
                     for j in range(6)) for i in range(6))
    assert AtGA==G

# Exact representation law for every pair in GL(3,2).
for g in GL:
    for h in GL:
        gh=mm(g,h)
        assert R[gh]==imul(R[g],R[h])

# Faithfulness and orientation: the 168 induced matrices are distinct;
# every permutation of the seven points is even, so det rho(g)=+1.
assert len(set(R.values()))==168
for g in GL:
    perm=[act(g,p) for p in range(1,8)]
    inversions=sum(perm[i]>perm[j] for i in range(7) for j in range(i+1,7))
    assert inversions % 2 == 0

# Isometry to standard Euclidean Q6 axes:
# S = I + ((sqrt(7)-1)/6) J, so S^T S = I+J = G.
# Therefore O_g = S rho(g) S^{-1} is orthogonal and is a genuine
# six-dimensional real representation. This identity follows exactly
# from J^2=6J and is checked symbolically in the dossier.
print("GEOM-BB-13C EXACT RATIONAL PASS")
print("GL(3,2) elements:",len(GL))
print("faithful 6D augmentation representation: PASS")
print("all 168 actions orientation-preserving; image lies in SO(6): PASS")
print("rho(g)^T G rho(g)=G for all 168 elements: PASS")
print("rho(gh)=rho(g)rho(h) for all 28,224 pairs: PASS")
print("S^T S=G with S=I+((sqrt(7)-1)/6)J: EXACT ALGEBRAIC IDENTITY")

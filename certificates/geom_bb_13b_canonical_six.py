#!/usr/bin/env python3
"""Exact rational audit of the canonical Fano W = V6 (+) V8 splitting."""
from fractions import Fraction as Q
from itertools import product
V=list(range(1,8))
lines=sorted({tuple(sorted((a,b,a^b))) for a,b in product(V,repeat=2) if a<b})
assert len(lines)==7 and all(len(L)==3 for L in lines)
flags=[(p,j) for j,L in enumerate(lines) for p in L]
assert len(flags)==21
n=len(flags)
Tfull=[[Q(int(p==q)) for q,j in flags] for p in V]
P=[[Q(int(i==j)) for j in range(n)] for i in range(n)]
for k,L in enumerate(lines):
    ids=[flags.index((p,k)) for p in L]
    for i in ids:
        for j in ids: P[i][j]-=Q(1,3)
T=[[sum((Tfull[p][j]*P[j][k] for j in range(n)),Q(0)) for k in range(n)] for p in range(7)]
Tstar=[[sum((P[i][j]*Tfull[p][j] for j in range(n)),Q(0)) for p in range(7)] for i in range(n)]
C=[[Q(int(i==j))-Q(1,7) for j in range(7)] for i in range(7)]
TTs=[[sum((T[i][k]*Tstar[k][j] for k in range(n)),Q(0)) for j in range(7)] for i in range(7)]
assert all(TTs[i][j]==Q(7,3)*C[i][j] for i in range(7) for j in range(7))
Pi6=[[Q(3,7)*sum((Tstar[i][p]*T[p][j] for p in range(7)),Q(0)) for j in range(n)] for i in range(n)]
assert all(Pi6[i][j]==Pi6[j][i] for i in range(n) for j in range(n))
assert all(sum((Pi6[i][k]*Pi6[k][j] for k in range(n)),Q(0))==Pi6[i][j] for i in range(n) for j in range(n))
Pi8=[[P[i][j]-Pi6[i][j] for j in range(n)] for i in range(n)]
assert all(Pi8[i][j]==Pi8[j][i] for i in range(n) for j in range(n))
assert all(sum((Pi8[i][k]*Pi8[k][j] for k in range(n)),Q(0))==Pi8[i][j] for i in range(n) for j in range(n))
assert all(sum((Pi6[i][k]*Pi8[k][j] for k in range(n)),Q(0))==0 for i in range(n) for j in range(n))
def rank(M):
    A=[row[:] for row in M]; m=len(A); nc=len(A[0]) if A else 0; r=0
    for c in range(nc):
        pivot=next((i for i in range(r,m) if A[i][c]),None)
        if pivot is None: continue
        A[r],A[pivot]=A[pivot],A[r]
        z=A[r][c]; A[r]=[x/z for x in A[r]]
        for i in range(m):
            if i!=r and A[i][c]:
                z=A[i][c]; A[i]=[A[i][j]-z*A[r][j] for j in range(nc)]
        r+=1
        if r==m: break
    return r
assert rank(P)==14 and rank(Pi6)==6 and rank(Pi8)==8
print("GEOM-BB-13B EXACT PASS")
print("Fano lines:",len(lines),"flags:",len(flags),"dim(W):",rank(P))
print("TT* = (7/3) I on augmentation: PASS")
print("Pi6 and Pi8 orthogonal projectors; ranks 6 and 8: PASS")

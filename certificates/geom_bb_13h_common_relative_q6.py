#!/usr/bin/env python3
"""Exact integer audit for GEOM-BB-13H common/relative Q6 rotations."""
from itertools import product

def zeros(m,n):
    return [[0]*n for _ in range(m)]

def tr(A):
    return [list(x) for x in zip(*A)]

def add(A,B):
    return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def sub(A,B):
    return [[A[i][j]-B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def scale(c,A):
    return [[c*x for x in row] for row in A]

def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def comm(A,B):
    return sub(mm(A,B),mm(B,A))

def block(A,B):
    z=zeros(3,3)
    return [A[i]+z[i] for i in range(3)]+[z[i]+B[i] for i in range(3)]

def eps(a,b,c):
    if (a,b,c) in ((0,1,2),(1,2,0),(2,0,1)): return 1
    if (a,b,c) in ((0,2,1),(2,1,0),(1,0,2)): return -1
    return 0

def run_audit():
    K=[
      [[0,0,0],[0,0,-1],[0,1,0]],
      [[0,0,1],[0,0,0],[-1,0,0]],
      [[0,-1,0],[1,0,0],[0,0,0]],
    ]
    Z=zeros(3,3); Z6=zeros(6,6)
    L=[block(K[a],Z) for a in range(3)]
    R=[block(Z,K[a]) for a in range(3)]
    C=[add(L[a],R[a]) for a in range(3)]
    D=[sub(L[a],R[a]) for a in range(3)]

    # K_a are skew and satisfy [K_a,K_b]=epsilon_abc K_c.
    for a in range(3):
        assert add(K[a],tr(K[a]))==Z
        for b in range(3):
            expected=zeros(3,3)
            for c in range(3): expected=add(expected,scale(eps(a,b,c),K[c]))
            assert comm(K[a],K[b])==expected

    for a,b in product(range(3),repeat=2):
        expL=zeros(6,6); expR=zeros(6,6)
        expC=zeros(6,6); expD=zeros(6,6)
        for c in range(3):
            expL=add(expL,scale(eps(a,b,c),L[c]))
            expR=add(expR,scale(eps(a,b,c),R[c]))
            expC=add(expC,scale(eps(a,b,c),C[c]))
            expD=add(expD,scale(eps(a,b,c),D[c]))
        assert comm(L[a],L[b])==expL
        assert comm(R[a],R[b])==expR
        assert comm(L[a],R[b])==Z6
        assert comm(C[a],C[b])==expC
        assert comm(C[a],D[b])==expD
        assert comm(D[a],D[b])==expC

    for a in range(3):
        assert scale(2,L[a])==add(C[a],D[a])
        assert scale(2,R[a])==sub(C[a],D[a])
        for A in (L[a],R[a],C[a],D[a]):
            assert add(A,tr(A))==Z6

    # Exact coefficient audit for the spin implementation:
    # H_A = (1/4) sum_ij A_ij gamma_i gamma_j.
    # From [gamma_i gamma_j,gamma_k]=2(delta_jk gamma_i-delta_ik gamma_j),
    # the coefficient of gamma_l in [H_A,gamma_k] is A_lk.
    # Check this identity for every skew generator and every l,k.
    for A in L+R+C+D:
        for l,k in product(range(6),repeat=2):
            coeff = sum(
                A[i][j] * (
                    (1 if i==l and j==k else 0)
                    - (1 if i==k and j==l else 0)
                )
                for i,j in product(range(6),repeat=2)
            ) // 2
            assert coeff==A[l][k]

    return {
      "status":"PASS",
      "left_right_commute":True,
      "common_relative_brackets":True,
      "clifford_preserved":True,
      "spin_bivector_commutator_coefficients":True,
      "basis":"gamma_1,gamma_2,gamma_3 | gamma_4,gamma_5,gamma_6",
    }

if __name__=="__main__":
    result=run_audit()
    assert result["status"]=="PASS"
    print("GEOM-BB-13H EXACT INTEGER PASS")
    for key,value in result.items(): print(f"{key}: {value}")

#!/usr/bin/env python3
"""Exact GF(2) certificate for the compact GL(3,2)-equivariant [14,5,6] code."""
from __future__ import annotations
import itertools, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "certificates" / "Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.json"
POINTS = tuple(range(1, 8))

def rank_basis(values):
    pivots = {}
    for value in values:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots: x ^= pivots[p]
            else: pivots[p] = x; break
    return list(pivots.values())

def rank(values): return len(rank_basis(values))

def rref(values, nbits=14):
    a=list(values); r=0
    for col in range(nbits-1,-1,-1):
        p=next((i for i in range(r,len(a)) if (a[i]>>col)&1),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]
        for i in range(len(a)):
            if i!=r and ((a[i]>>col)&1): a[i]^=a[r]
        r+=1
    return a[:r]

def mv(rows,v):
    return sum((((row&v).bit_count()&1)<<i) for i,row in enumerate(rows))

def group_perms():
    mats=[M for M in itertools.product(range(8),repeat=3) if rank(M)==3]
    assert len(mats)==168
    perms=[tuple(POINTS.index(mv(M,p)) for p in POINTS) for M in mats]
    assert len(set(perms))==168
    return perms

def p7(w,p):
    return sum(((w>>i)&1)<<j for i,j in enumerate(p))

def act14(w,p):
    return p7(w&127,p) | (p7((w>>7)&127,p)<<7)

def dot(a,b): return (a&b).bit_count()&1

def bits(rows): return ["".join(str((x>>i)&1) for i in range(13,-1,-1)) for x in rows]

def audit():
    # H_7 = kernel of the 3x7 matrix of nonzero Fano columns.
    Prows=[sum(((p>>b)&1)<<i for i,p in enumerate(POINTS)) for b in range(3)]
    H7=[u for u in range(128) if all(not dot(row,u) for row in Prows)]
    Hb=rank_basis(H7)
    assert len(Hb)==4
    Db=[h|(h<<7) for h in Hb]
    Dperp=[x for x in range(1<<14) if all(not dot(x,d) for d in Db)]
    assert len(Dperp)==1024

    perms=group_perms()
    differences=[act14(x,p)^x for p in perms for x in Dperp]
    W=rref(rank_basis(differences))
    assert len(W)==9
    # C = W-perp, enumerated exactly.
    C=[x for x in range(1<<14) if all(not dot(x,w) for w in W)]
    # Independent geometric description: doubled Hamming core plus the
    # one-sided all-ones vector in the right channel.
    ones=127
    simple_C={h|(h<<7) for h in H7} | {h|((h^ones)<<7) for h in H7}
    assert set(C)==simple_C
    assert len(C)==32 and rank(C)==5
    nonzero=[x.bit_count() for x in C if x]
    dmin=min(nonzero)
    assert dmin==6
    # Check group invariance on the complete codeword set.
    Cset=set(C)
    assert all({act14(c,p) for c in Cset}==Cset for p in perms)
    # D is contained; compute the diagonal intersection exactly.
    assert all(d in Cset for d in Db)
    diagonal=[c for c in C if (c&127)==((c>>7)&127)]
    assert len(diagonal)==16
    G=rref(C)
    assert len(G)==5
    return {
      "audit":"Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION",
      "field":"GF(2)",
      "group":"GL(3,2), order 168",
      "action":"same induced Fano-point permutation on both seven-coordinate channels",
      "diagonal_core":"doubled Hamming [7,4,3], dimension 4, size 16",
      "D_perp_dimension":10,
      "group_difference_span_dimension":len(W),
      "parity_check_matrix_9x14":bits(W),
      "generator_matrix_5x14":bits(G),
      "geometric_generator_matrix_5x14":[
        "00001110000111", "00110010011001",
        "01010100101010", "10010111001011",
        "00000001111111"
      ],
      "structural_description":"D + span{(0,1^7)} = {(u,u+epsilon*1^7): u in H_7, epsilon in GF(2)}",
      "code_parameters":"[14,5,6]_2",
      "codeword_count":len(C),
      "nonzero_weight_distribution":{str(w):nonzero.count(w) for w in sorted(set(nonzero))},
      "GL3_2_invariant":True,
      "contains_full_doubled_Hamming_core":True,
      "diagonal_intersection_size":len(diagonal),
      "diagonal_intersection":"exactly the doubled [7,4,3] Hamming core",
      "status":"EXACT_CERTIFICATE + PROVED_GROUP_INVARIANCE + PROVED_DIRECT_PARAMETERS"
    }

if __name__=="__main__":
    result=audit()
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))

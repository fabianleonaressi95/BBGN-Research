"""Exact idempotent reduction of the 25-orbital Hecke problem.

For q != 0 and q + q^{-1} != 0, the Hecke polynomial
(R-qI)(R+q^{-1}I)=0 is equivalent to R=(q+q^{-1})E-q^{-1}I
with E^2=E. This script computes the exact multiplication table of
the 25-dimensional orbital algebra and the 25 quadratic idempotent
equations, using integer structure constants only.
"""
from collections import defaultdict
from itertools import product
import json

POINTS=tuple(range(1,8))
PAIRS=tuple(product(POINTS,repeat=2))

def parity(x): return x.bit_count() & 1

def apply_matrix(rows,x):
    return sum(parity(rows[i]&x)<<i for i in range(3))

def gl32():
    return tuple(rows for rows in product(range(8),repeat=3)
                 if len({apply_matrix(rows,x) for x in POINTS})==7)

def orbit_partition(length,group):
    unseen=set(product(POINTS,repeat=length)); reps=[]; members=[]
    while unseen:
        seed=min(unseen)
        orb={tuple(apply_matrix(g,x) for x in seed) for g in group}
        reps.append(seed); members.append(orb); unseen.difference_update(orb)
    return tuple(reps),tuple(members)

def orbital_index(group):
    reps,members=orbit_partition(4,group); lookup={}
    for i,orb in enumerate(members):
        for item in orb: lookup[item]=i
    assert len(reps)==25 and len(lookup)==7**4
    return reps,lookup

def structure_constants(reps,orb):
    """C[i][j][k] where A_i A_j = sum_k C[i,j,k] A_k."""
    table=[[[0 for _ in range(25)] for _ in range(25)] for _ in range(25)]
    for k,(a,b,x,y) in enumerate(reps):
        for u,v in PAIRS:
            i=orb[(a,b,u,v)]
            j=orb[(u,v,x,y)]
            table[i][j][k]+=1
    # Certify constancy on every entry of each orbital.
    for k, members in enumerate(orbit_partition(4,gl32())[1]):
        rep=reps[k]
        expected=tuple(table[i][j][k] for i in range(25) for j in range(25))
        for a,b,x,y in members:
            actual=[0]*(25*25)
            for u,v in PAIRS:
                actual[orb[(a,b,u,v)]*25+orb[(u,v,x,y)]]+=1
            assert tuple(actual)==expected, (k,(a,b,x,y))
    return table

def multiply_coeffs(left,right,C):
    out=[0]*25
    for i,ai in enumerate(left):
        if not ai: continue
        for j,bj in enumerate(right):
            if not bj: continue
            for k in range(25):
                c=C[i][j][k]
                if c: out[k]+=ai*bj*c
    return out

def idempotent_polynomials(C):
    """Return each equation E^2-E=0 as integer monomial dictionary."""
    equations=[]
    for k in range(25):
        eq={}
        for i in range(25):
            for j in range(25):
                c=C[i][j][k]
                if c:
                    mon=tuple(sorted((i,j)))
                    eq[mon]=eq.get(mon,0)+c
        eq[(k,)]=eq.get((k,),0)-1
        equations.append({m:c for m,c in eq.items() if c})
    return equations

def eval_idempotent(e,C):
    return multiply_coeffs(e,e,C)==list(e)

def run_audit():
    group=gl32()
    reps,orb=orbital_index(group)
    C=structure_constants(reps,orb)
    equations=idempotent_polynomials(C)
    zero=[0]*25
    identity=[0]*25; identity[0]=1; identity[7]=1
    diagonal=[0]*25; diagonal[0]=1
    flip=[0]*25; flip[0]=1; flip[10]=1
    # At q=1, R_F=2D-P and E=(R_F+I)/2.
    signed_flip_projector=[0]*25
    signed_flip_projector[0]=1
    signed_flip_projector[7]=1
    signed_flip_projector[10]=-1
    # Fractions are represented as doubled integer coefficients here.
    twice_E_F=[1,0,0,0,0,0,0,1,0,0,-1]+[0]*14
    # (2E_F)^2 = 2(2E_F), equivalent to E_F^2=E_F.
    twice_E_F_square=multiply_coeffs(twice_E_F,twice_E_F,C)
    twice_E_F_ok=twice_E_F_square==[2*x for x in twice_E_F]
    assert eval_idempotent(zero,C)
    assert eval_idempotent(identity,C)
    assert eval_idempotent(diagonal,C)
    assert eval_idempotent(signed_flip_projector,C)
    assert twice_E_F_ok
    # Identity coefficient vector and unit multiplication are checked.
    for i in range(25):
        basis=[0]*25; basis[i]=1
        assert multiply_coeffs(identity,basis,C)==basis
        assert multiply_coeffs(basis,identity,C)==basis
    return {
      "group_order":len(group),
      "orbital_count":len(reps),
      "orbital_representatives":[list(x) for x in reps],
      "structure_constant_nonzero_count":sum(c!=0 for i in C for j in i for c in j),
      "structure_constants":C,
      "idempotent_equation_count":len(equations),
      "idempotent_monomial_term_count":sum(map(len,equations)),
      "idempotent_equations":[[{ "monomial":list(m),"coefficient":c}
                                for m,c in sorted(eq.items())] for eq in equations],
      "known_idempotents":{
        "zero":True,"identity":True,"diagonal_projector_A0":True,
        "signed_flip_projector_(I+R_F)/2":True
      },
      "twice_signed_flip_projector_check":twice_E_F_ok,
      "hecke_parameterization":"R=(q+q^{-1})E-q^{-1}I with E^2=E, for q!=0 and q+q^{-1}!=0",
      "scope":"Exact algebraic reduction of Hecke to idempotents in the 25-orbital algebra; no claim that all idempotents satisfy braid/YBE."
    }

if __name__=="__main__":
    report=run_audit()
    print(json.dumps(report,indent=2,sort_keys=True))

"""Exact sparse Hecke/YBE equations for the 25-orbital Fano commutant."""
from collections import defaultdict
from itertools import product
import json

POINTS=tuple(range(1,8))
PAIRS=tuple(product(POINTS,repeat=2))

def parity(x): return x.bit_count() & 1
def apply_matrix(rows,x): return sum(parity(rows[i]&x)<<i for i in range(3))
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
def poly_add(dst,src,scale=1):
    for mon,coeff in src.items():
        v=dst.get(mon,0)+scale*coeff
        if v: dst[mon]=v
        elif mon in dst: del dst[mon]
def times_var(poly,var):
    return {tuple(sorted(mon + (var,))): coeff for mon, coeff in poly.items()}
def apply_R(state_poly,side,orb):
    out=defaultdict(dict)
    for (x,y,z),poly in state_poly.items():
        if side==12:
            for a,b in PAIRS:
                poly_add(out[(a,b,z)],times_var(poly,orb[(a,b,x,y)]))
        else:
            for b,c in PAIRS:
                poly_add(out[(x,b,c)],times_var(poly,orb[(b,c,y,z)]))
    return {s:p for s,p in out.items() if p}
def compose_braid(seed,word,orb):
    state_poly={seed:{():1}}
    for side in word: state_poly=apply_R(state_poly,side,orb)
    return state_poly
def subtract_maps(a,b):
    out={s:dict(p) for s,p in a.items()}
    for s,p in b.items():
        t=out.setdefault(s,{})
        poly_add(t,p,-1)
        if not t: del out[s]
    return out
def hecke_equations(orb,group):
    reps,_=orbit_partition(2,group); equations=[]
    for x,y in reps:
        for a,b in PAIRS:
            p={}
            for c,d in PAIRS:
                m=tuple(sorted((orb[(a,b,c,d)],orb[(c,d,x,y)],25)))
                p[m]=p.get(m,0)+1
            i=orb[(a,b,x,y)]
            p[(i,)]=p.get((i,),0)+1
            p[(i,25,25)]=p.get((i,25,25),0)-1
            if (a,b)==(x,y): p[(25,)]=p.get((25,),0)-1
            equations.append({m:c for m,c in p.items() if c})
    return equations
def braid_equations(group,orb):
    reps,_=orbit_partition(3,group); equations=[]
    for seed in reps:
        lhs=compose_braid(seed,(12,23,12),orb)
        rhs=compose_braid(seed,(23,12,23),orb)
        equations.extend(p for p in subtract_maps(lhs,rhs).values() if p)
    return reps,equations
def eval_equations(equations,values):
    for eq in equations:
        total=0
        for mon,c in eq.items():
            term=c
            for v in mon: term*=values[v]
            total+=term
        if total: return False
    return True
def build_report():
    group=gl32(); reps4,orb=orbital_index(group)
    hecke=hecke_equations(orb,group); reps3,braid=braid_equations(group,orb)
    ident=[int(a==x and b==y) for a,b,x,y in reps4]
    flip=[int(a==y and b==x) for a,b,x,y in reps4]
    checks={}
    for name,coeffs in (("identity",ident),("flip",flip)):
        checks[name]={}
        for q in (1,-1):
            values=coeffs+[q]
            checks[name][f"q={q}"]={"hecke":eval_equations(hecke,values),
                                   "braid":eval_equations(braid,values)}
    return {"group_order":len(group),"orbital_count":len(reps4),
      "orbital_representatives":[list(x) for x in reps4],
      "orbital_sizes":sorted(len({tuple(apply_matrix(g,x) for x in r) for g in group}) for r in reps4),
      "triple_orbit_representatives":[list(x) for x in reps3],
      "hecke_equation_count":len(hecke),
      "hecke_total_monomial_terms":sum(map(len,hecke)),
      "braid_equation_count":len(braid),
      "braid_total_monomial_terms":sum(map(len,braid)),
      "candidate_checks":checks,"variable_count":26,
      "system":"exact integer-coefficient polynomial system in r_0..r_24,q"}
if __name__=="__main__":
    report=build_report(); print(json.dumps(report,indent=2,sort_keys=True))
    assert report["group_order"]==168 and report["orbital_count"]==25
    assert all(v["hecke"] and v["braid"] for c in report["candidate_checks"].values() for v in c.values())

"""Exact Yang--Baxter audit of the 16 Hecke points in the 4-orbit ansatz."""
from fractions import Fraction
from itertools import product
import json

TRIPLE_REPRESENTATIVES = ((0,0,0),(0,0,1),(0,1,0),(1,0,0),(0,1,2))

def coefficients_from_eigenvalues(lam):
    l00,l01,l10,l11=lam
    d=(l00-l10-l01+l11)/49
    c=(l01-l11)/7+d
    b=(l10-l11)/7+d
    a=l11+b+c-d
    return a,b,c,d

def eigenvalues_from_coefficients(a,b,c,d):
    return (a+6*b+6*c+36*d,a-b+6*c-6*d,a+6*b-c-6*d,a-b-c+d)

def r_matrix_entries(coeffs):
    a,b,c,d=coeffs
    columns={}
    for x,y in product(range(7),repeat=2):
        col={}
        for u,v in product(range(7),repeat=2):
            dx=int(u==x); dy=int(v==y)
            ax=int(u!=x); ay=int(v!=y)
            value=a*dx*dy+b*dx*ay+c*ax*dy+d*ax*ay
            if value: col[(u,v)]=value
        columns[(x,y)]=col
    return columns

def apply_r(state_map,side,columns):
    out={}
    for (x,y,z),amp in state_map.items():
        if side==12:
            for (u,v),value in columns[(x,y)].items():
                key=(u,v,z); out[key]=out.get(key,Fraction(0))+amp*value
        else:
            for (u,v),value in columns[(y,z)].items():
                key=(x,u,v); out[key]=out.get(key,Fraction(0))+amp*value
    return {k:v for k,v in out.items() if v}

def compose(seed,word,columns):
    state={seed:Fraction(1)}
    for side in word: state=apply_r(state,side,columns)
    return state

def braid_defect_zero(coeffs):
    columns=r_matrix_entries(coeffs)
    for seed in TRIPLE_REPRESENTATIVES:
        lhs=compose(seed,(12,23,12),columns)
        rhs=compose(seed,(23,12,23),columns)
        if lhs!=rhs: return False
    return True

def run_audit(q=Fraction(2)):
    q=Fraction(q); roots=(q,-1/q); rows=[]
    for bits in product((0,1),repeat=4):
        eig=tuple(roots[i] for i in bits)
        coeffs=coefficients_from_eigenvalues(eig)
        assert eigenvalues_from_coefficients(*coeffs)==eig
        assert all((v-q)*(v+1/q)==0 for v in eig)
        rows.append({"root_assignment":list(bits),
          "eigenvalues":[str(v) for v in eig],
          "coefficients_a_b_c_d":[str(v) for v in coeffs],
          "hecke":True,"braid":braid_defect_zero(coeffs)})
    return {"space":"End(C^7 tensor C^7), tested on (C^7)^tensor3",
      "q":str(q),"assignments_checked":len(rows),
      "braid_survivors":sum(row["braid"] for row in rows),
      "assignments":rows,
      "triple_equality_orbits_checked":[list(x) for x in TRIPLE_REPRESENTATIVES],
      "scope":"Exact Hecke and braid/YBE audit of all 16 points in this four-orbit ansatz only."}

if __name__=="__main__":
    print(json.dumps(run_audit(),indent=2,sort_keys=True))

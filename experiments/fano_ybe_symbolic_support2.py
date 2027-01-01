"""Exact symbolic Hecke/YBE classification on supports of size <=2.

This is an algebraic-closure computation over QQ, not a coefficient grid.
It saturates by q, so only q != 0 is considered. It does NOT classify
supports of size >=3 or the full 25-dimensional variety.
"""
from itertools import combinations
import json
import sympy as sp

from fano_ybe_system import gl32, orbital_index, hecke_equations, braid_equations

def equations_for_support(equations, active, symbols):
    out=[]
    for eq in equations:
        expr=0
        for mon, coeff in eq.items():
            if all(v in active for v in mon):
                term=sp.Integer(coeff)
                for v in mon:
                    term *= symbols[v]
                expr += term
        if expr != 0:
            out.append(sp.Poly(expr, *[symbols[v] for v in sorted(active)]))
    # Deduplicate exact polynomials, retaining deterministic order.
    unique={}
    for p in out:
        if not p.is_zero:
            unique[p.as_expr()]=p.as_expr()
    return list(unique.values())

def classify_support(support, hecke, braid):
    q=sp.Symbol("q")
    rs={i:sp.Symbol(f"r{i}") for i in support}
    t=sp.Symbol("t")
    symbols={**rs,25:q}
    active=set(support)|{25}
    variables=[symbols[i] for i in sorted(active)]
    h=equations_for_support(hecke,active,symbols)
    b=equations_for_support(braid,active,symbols)
    # q != 0 is encoded by t*q - 1 = 0 (exact saturation).
    generators=h+b+[t*q-1]
    gb=sp.groebner(generators,t,*variables,order="lex",domain=sp.QQ)
    unit= len(gb.polys)==1 and gb.polys[0].as_expr()==1
    return {
        "support":list(support),
        "hecke_polynomials":len(h),
        "braid_polynomials":len(b),
        "groebner_basis_size":len(gb.polys),
        "unit_ideal_q_nonzero":unit,
        "basis":[str(p.as_expr()) for p in gb.polys] if len(gb.polys)<=40 else None,
    }

def run(max_support=2):
    group=gl32()
    _,orb=orbital_index(group)
    hecke=hecke_equations(orb,group)
    _,braid=braid_equations(group,orb)
    rows=[]
    for k in range(1,max_support+1):
        for support in combinations(range(25),k):
            rows.append(classify_support(support,hecke,braid))
    return {
        "method":"Groebner bases over QQ with auxiliary t*q-1 saturation",
        "max_support":max_support,
        "supports_checked":len(rows),
        "unit_ideal_supports":sum(x["unit_ideal_q_nonzero"] for x in rows),
        "nonunit_supports":[x for x in rows if not x["unit_ideal_q_nonzero"]],
        "scope":"Exact algebraic classification only for each fixed support of size 1 or 2, arbitrary coefficients over algebraic closure, q != 0. No claim for support >=3 or full variety.",
        "results":rows,
    }

if __name__=="__main__":
    report=run()
    print(json.dumps(report,indent=2,sort_keys=True))
    assert report["supports_checked"]==325

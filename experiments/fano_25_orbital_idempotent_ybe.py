"""Transform the exact 25-orbital braid equations to idempotent coordinates.

Write S=qR=(q^2+1)E-I. Since the braid equation is homogeneous of
degree three, R satisfies braid iff S does. With t=q^2, each orbital
coefficient is s_i=(t+1)e_i-1_{i in {0,7}}. This module expands the
existing 2,058 exact braid equations into polynomials in e_0,...,e_24,t.
"""
from collections import defaultdict
from itertools import product
from fractions import Fraction
import json

from fano_ybe_system import gl32,orbital_index,braid_equations

IDENTITY_SUPPORT={0,7}

def transform_equation(eq):
    """Substitute s_i=(t+1)e_i-1_{i in I-support} in one cubic equation.

    Polynomial key is (sorted tuple of e-indices, exponent of t).
    """
    result=defaultdict(int)
    for mon,coefficient in eq.items():
        if len(mon)!=3:
            raise AssertionError(f"braid monomial has degree {len(mon)}: {mon}")
        partial={((),0):coefficient}
        for index in mon:
            options=[((index,),1,1),((index,),0,1)]
            if index in IDENTITY_SUPPORT:
                options.append(((),0,-1))
            nxt=defaultdict(int)
            for (e_mon,t_power),old_coeff in partial.items():
                for added_e,added_t,factor in options:
                    key=(tuple(sorted(e_mon+added_e)),t_power+added_t)
                    nxt[key]+=old_coeff*factor
            partial={key:value for key,value in nxt.items() if value}
        for key,value in partial.items():
            result[key]+=value
    return {key:value for key,value in result.items() if value}

def transform_system(braid):
    return [transform_equation(eq) for eq in braid]

def evaluate_polynomial(poly,e,t):
    total=0
    for (e_mon,t_power),coefficient in poly.items():
        term=coefficient*(t**t_power)
        for index in e_mon:
            term*=e[index]
        total+=term
    return total

def evaluate_system(system,e,t):
    return all(evaluate_polynomial(poly,e,t)==0 for poly in system)

def direct_braid_check(braid,e,t):
    s=[(t+1)*e[i]-(1 if i in IDENTITY_SUPPORT else 0)
       for i in range(25)]
    for equation in braid:
        total=0
        for mon,coefficient in equation.items():
            term=coefficient
            for index in mon:
                term*=s[index]
            total+=term
        if total:
            return False
    return True

def run_audit():
    group=gl32()
    reps,orb=orbital_index(group)
    triple_reps,braid=braid_equations(group,orb)
    transformed=transform_system(braid)
    term_count=sum(len(eq) for eq in transformed)
    max_terms=max(map(len,transformed),default=0)
    zero=[0]*25
    identity=[0]*25
    identity[0]=identity[7]=1
    # E_F=(I+R_F)/2=A_0 + A_7/2 - A_10/2.
    signed_projector=[0]*25
    signed_projector[0]=1
    signed_projector[7]=Fraction(1,2)
    signed_projector[10]=Fraction(-1,2)
    samples=[]
    for name,e,t,expected in (
        ("zero_idempotent",zero,0,True),
        ("zero_idempotent",zero,3,True),
        ("identity_idempotent",identity,0,True),
        ("identity_idempotent",identity,3,True),
        ("signed_flip_q1",signed_projector,1,True),
    ):
        transformed_ok=evaluate_system(transformed,e,t)
        direct_ok=direct_braid_check(braid,e,t)
        assert transformed_ok==direct_ok
        assert transformed_ok is expected
        samples.append({"case":name,"t":t,"braid":transformed_ok})
    return {
      "group_order":len(group),
      "orbital_count":len(reps),
      "triple_orbit_count":len(triple_reps),
      "braid_equation_count":len(braid),
      "original_braid_monomial_terms":sum(map(len,braid)),
      "transformed_braid_equation_count":len(transformed),
      "transformed_braid_monomial_terms":term_count,
      "max_terms_in_one_transformed_equation":max_terms,
      "variable_count":26,
      "variables":"e_0..e_24,t=q^2",
      "substitution":"s_i=(t+1)e_i-1_{i=0 or 7}; R=q^{-1}S",
      "sample_checks":samples,
      "scope":"Exact transformed braid polynomial system in idempotent coordinates. This is not a solution/classification of the resulting ideal."
    }

if __name__=="__main__":
    print(json.dumps(run_audit(),indent=2,sort_keys=True))

# Run with: sage -python experiments/q6_25_orbital_saturation.sage
# Optional Groebner bases: sage -python ... --groebner
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from q6_25_orbital_ideal_export import build_ideal_data
from sage.all import PolynomialRing, FractionField, QQ, ideal

data=build_ideal_data()
e_names=data["ring_variables"][:25]
T=PolynomialRing(QQ,names=["t"])
tT=T.gen()
K=FractionField(T)
tK=K(tT)
P=PolynomialRing(K,names=e_names,order="degrevlex")
e=P.gens()

def build_generators(target_ring,target_t):
    def convert(terms):
        out=target_ring.zero()
        for term in terms:
            m=target_ring.one()
            for i in term["e_monomial"]: m*=target_ring.gen(i)
            coeff=QQ(term["coefficient"])*(target_t**term["t_power"])
            out+=target_ring(coeff)*m
        return out
    return ([convert(eq) for eq in data["idempotent_generators"]],
            [convert(eq) for eq in data["braid_generators"]])

f_idem,f_braid=build_generators(P,tK)
I=ideal(f_idem+f_braid)
J_zero=ideal(e)
J_identity=ideal([e[i]-(1 if i in (0,7) else 0) for i in range(25)])
I0,exp_zero=I.saturation(J_zero)
Igen,exp_identity=I0.saturation(J_identity)

# The q^2=1 fibre is a special-parameter calculation over QQ, not part of QQ(t).
P1=PolynomialRing(QQ,names=e_names,order="degrevlex")
e1=P1.gens()
g1_idem,g1_braid=build_generators(P1,QQ(1))
I1=ideal(g1_idem+g1_braid)
J1_zero=ideal(e1)
J1_identity=ideal([e1[i]-(1 if i in (0,7) else 0) for i in range(25)])
I1a,exp1_zero=I1.saturation(J1_zero)
I1_non_scalar,exp1_identity=I1a.saturation(J1_identity)

# Independently substitute the previously identified non-scalar idempotent
# E_F = A_0 + (1/2) A_7 - (1/2) A_10 into every t=1 generator.
ef_values=[QQ(0)]*25
ef_values[0]=QQ(1)
ef_values[7]=QQ(1)/2
ef_values[10]=-QQ(1)/2
ef_idem_residuals=[g(*ef_values) for g in g1_idem]
ef_braid_residuals=[g(*ef_values) for g in g1_braid]
ef_idem_zero=all(r == 0 for r in ef_idem_residuals)
ef_braid_zero=all(r == 0 for r in ef_braid_residuals)
if not (ef_idem_zero and ef_braid_zero):
    raise ArithmeticError(
        "Known E_F point failed exact t=1 substitution: "
        f"idempotent_zero={ef_idem_zero}, braid_zero={ef_braid_zero}"
    )

report={
 "generic_coefficient_field":str(K),
 "generic_ring":str(P),
 "generic_generator_count":len(f_idem)+len(f_braid),
 "generic_idempotent_generator_count":len(f_idem),
 "generic_braid_generator_count":len(f_braid),
 "generic_initial_ideal_dimension":I.dimension(),
 "generic_zero_scalar_saturation_exponent":int(exp_zero),
 "generic_identity_scalar_saturation_exponent":int(exp_identity),
 "generic_non_scalar_ideal_dimension":Igen.dimension(),
 "generic_non_scalar_ideal_is_unit":bool(Igen.is_one()),
 "q_squared_1_special_fibre":{
   "ring":str(P1),
   "initial_ideal_dimension":I1.dimension(),
   "zero_scalar_saturation_exponent":int(exp1_zero),
   "identity_scalar_saturation_exponent":int(exp1_identity),
   "non_scalar_ideal_dimension":I1_non_scalar.dimension(),
   "non_scalar_ideal_is_unit":bool(I1_non_scalar.is_one()),
   "known_non_scalar_point_EF":[ "1","1/2","-1/2" ],
   "known_non_scalar_point_EF_exact_substitution":{
     "idempotent_generators_checked":len(ef_idem_residuals),
     "braid_generators_checked":len(ef_braid_residuals),
     "all_idempotent_residuals_zero":ef_idem_zero,
     "all_braid_residuals_zero":ef_braid_zero,
     "maximum_absolute_residual":"0"
   }
 },
 "interpretation":"The QQ(t) saturation classifies the generic parameter fibre. The separate t=1 fibre records special solutions such as E_F. The exceptional t=-1 fibre requires the original Hecke equations and is not covered by idempotent coordinates."
}
if "--groebner" in sys.argv:
    gb=Igen.groebner_basis()
    report["generic_groebner_basis_size"]=len(gb)
    report["generic_groebner_basis_degree_max"]=max((p.total_degree() for p in gb),default=0)
    gb1=I1_non_scalar.groebner_basis()
    report["t1_groebner_basis_size"]=len(gb1)
    report["t1_groebner_basis_degree_max"]=max((p.total_degree() for p in gb1),default=0)
print(json.dumps(report,indent=2,sort_keys=True))

# Run with: sage -python experiments/q6_25_orbital_saturation.sage
# Optional full Groebner basis: sage -python ... --groebner
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from q6_25_orbital_ideal_export import build_ideal_data
from sage.all import PolynomialRing, QQ, ideal

data=build_ideal_data()
P=PolynomialRing(QQ,names=data["ring_variables"],order="degrevlex")
gens=P.gens()
def poly_from_terms(terms):
    out=P.zero()
    for term in terms:
        m=P.one()
        for i in term["e_monomial"]: m*=gens[i]
        if term["t_power"]: m*=gens[25]**term["t_power"]
        out+=QQ(term["coefficient"])*m
    return out

f_idem=[poly_from_terms(eq) for eq in data["idempotent_generators"]]
f_braid=[poly_from_terms(eq) for eq in data["braid_generators"]]
I=ideal(f_idem+f_braid)
e=list(gens[:25]); t=gens[25]
J_parameter=ideal([t*(t+1)])
J_zero=ideal(e)
J_identity=ideal([e[i]-(1 if i in (0,7) else 0) for i in range(25)])

I1,exp_parameter=I.saturation(J_parameter)
I2,exp_zero=I1.saturation(J_zero)
I3,exp_identity=I2.saturation(J_identity)
report={
 "ring":str(P),"generator_count":len(f_idem)+len(f_braid),
 "idempotent_generator_count":len(f_idem),"braid_generator_count":len(f_braid),
 "initial_ideal_dimension":I.dimension(),
 "parameter_saturation_exponent":int(exp_parameter),
 "after_parameter_saturation_dimension":I1.dimension(),
 "zero_scalar_saturation_exponent":int(exp_zero),
 "after_zero_scalar_saturation_dimension":I2.dimension(),
 "identity_scalar_saturation_exponent":int(exp_identity),
 "non_scalar_generic_ideal_dimension":I3.dimension(),
 "non_scalar_generic_ideal_is_unit":bool(I3.is_one()),
 "interpretation":"A unit saturated ideal certifies no non-scalar solutions on the generic parameter locus. Otherwise components require decomposition."
}
if "--groebner" in sys.argv:
    gb=I3.groebner_basis()
    report["groebner_basis_size"]=len(gb)
    report["groebner_basis_degree_max"]=max((p.total_degree() for p in gb),default=0)
print(json.dumps(report,indent=2,sort_keys=True))

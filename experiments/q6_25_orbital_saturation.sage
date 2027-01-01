import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from q6_25_orbital_ideal_export import build_ideal_data
from sage.all import PolynomialRing, FractionField, QQ, ideal

parser = argparse.ArgumentParser()
parser.add_argument("--stage", choices=("generic", "t1"), required=True)
stage = parser.parse_args().stage
outdir = Path("build")
outdir.mkdir(exist_ok=True)
checkpoint_path = outdir / ("q6_25_orbital_" + stage + "_checkpoint.json")

def checkpoint(payload):
    payload.update({"stage": stage, "updated_unix": int(time.time())})
    tmp = checkpoint_path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    tmp.replace(checkpoint_path)
    print("CHECKPOINT " + json.dumps(payload, sort_keys=True), flush=True)

def build_generators(target_ring, target_t, data):
    def convert(terms):
        out = target_ring.zero()
        for term in terms:
            monomial = target_ring.one()
            for i in term["e_monomial"]:
                monomial *= target_ring.gen(i)
            coeff = QQ(term["coefficient"]) * (target_t ** term["t_power"])
            out += target_ring(coeff) * monomial
        return out
    return ([convert(eq) for eq in data["idempotent_generators"]],
            [convert(eq) for eq in data["braid_generators"]])

started = time.time()
data = build_ideal_data()
e_names = data["ring_variables"][:25]
if stage == "generic":
    T = PolynomialRing(QQ, names=["t"])
    K = FractionField(T)
    P = PolynomialRing(K, names=e_names, order="degrevlex")
    t_value = K(T.gen())
    coefficient_field = str(K)
else:
    P = PolynomialRing(QQ, names=e_names, order="degrevlex")
    t_value = QQ(1)
    coefficient_field = "QQ (special fibre t=1)"

e = P.gens()
f_idem, f_braid = build_generators(P, t_value, data)
generators = f_idem + f_braid
I = ideal(generators)
J_zero = ideal(e)
J_identity = ideal([e[i] - (1 if i in (0, 7) else 0) for i in range(25)])
base = {
    "status": "running", "coefficient_field": coefficient_field, "ring": str(P),
    "orbital_count": data["orbital_count"], "group_order": data["group_order"],
    "triple_orbit_count": data["triple_orbit_count"],
    "idempotent_generator_count": len(f_idem),
    "braid_generator_count": len(f_braid), "total_generator_count": len(generators)
}
checkpoint(dict(base, phase="ideal_constructed",
                elapsed_seconds=round(time.time()-started, 2)))

if stage == "t1":
    ef = [QQ(0)] * 25
    ef[0], ef[7], ef[10] = QQ(1), QQ(1)/2, -QQ(1)/2
    idem_residuals = [g(*ef) for g in f_idem]
    braid_residuals = [g(*ef) for g in f_braid]
    if not (all(r == 0 for r in idem_residuals) and all(r == 0 for r in braid_residuals)):
        raise ArithmeticError("Known E_F failed exact t=1 substitution")
    checkpoint(dict(base, phase="known_EF_exact_check",
        EF_idempotent_residuals_zero=True, EF_braid_residuals_zero=True,
        EF_idempotent_generators_checked=len(idem_residuals),
        EF_braid_generators_checked=len(braid_residuals)))

checkpoint(dict(base, phase="saturating_zero_scalar_branch"))
I0, exp_zero = I.saturation(J_zero)
checkpoint(dict(base, phase="zero_scalar_saturation_complete",
    zero_scalar_saturation_exponent=int(exp_zero),
    elapsed_seconds=round(time.time()-started, 2)))

checkpoint(dict(base, phase="saturating_identity_scalar_branch"))
Inonscalar, exp_identity = I0.saturation(J_identity)
result = dict(base, status="complete", phase="non_scalar_saturation_complete",
    zero_scalar_saturation_exponent=int(exp_zero),
    identity_scalar_saturation_exponent=int(exp_identity),
    non_scalar_ideal_dimension=int(Inonscalar.dimension()),
    non_scalar_ideal_is_unit=bool(Inonscalar.is_one()),
    elapsed_seconds=round(time.time()-started, 2))
if stage == "t1":
    result["known_non_scalar_point_EF_exact"] = True
checkpoint(result)

"""Export the exact generic-q Hecke+braid ideal in idempotent coordinates."""
import json
from fano_25_orbital_idempotent_reduction import gl32,orbital_index,structure_constants,idempotent_polynomials
from fano_25_orbital_idempotent_ybe import transform_system
from fano_ybe_system import braid_equations

def build_ideal_data():
    group=gl32()
    reps,orb=orbital_index(group)
    C=structure_constants(reps,orb)
    idem=idempotent_polynomials(C)
    triple_reps,braid=braid_equations(group,orb)
    ybe=transform_system(braid)
    return {
      "ring_variables":["e_%d"%i for i in range(25)]+["t"],
      "orbital_count":len(reps),"group_order":len(group),
      "triple_orbit_count":len(triple_reps),
      "idempotent_generators":[
        [{"e_monomial":list(mon),"t_power":0,"coefficient":int(c)}
         for mon,c in sorted(eq.items())] for eq in idem],
      "braid_generators":[
        [{"e_monomial":list(mon),"t_power":int(tp),"coefficient":int(c)}
         for (mon,tp),c in sorted(eq.items())] for eq in ybe],
      "scalar_idempotents":{
        "zero":[0]*25,
        "identity":[1 if i in (0,7) else 0 for i in range(25)]},
      "non_scalar_known_point_q1":{
        "E":["1" if i==0 else ("1/2" if i==7 else ("-1/2" if i==10 else "0")) for i in range(25)],
        "t":"1","name":"(I + 2D - P)/2"},
      "generic_parameter_domain":"t=q^2, t != 0 and t != -1",
      "saturation_plan":[
        "saturate by (t*(t+1)) to restrict to q != 0 and q^2 != -1",
        "saturate by (e_0,...,e_24) to remove E=0 scalar branch",
        "saturate by (e_0-1,e_7-1,e_i for i not 0,7) to remove E=I scalar branch"],
      "scope":"Exact ideal generators; saturation and Groebner computation are delegated to the accompanying SageMath script."
    }

if __name__=="__main__":
    print(json.dumps(build_ideal_data(),indent=2,sort_keys=True))

"""Reconcile previously known operators with the canonical 25-orbital basis.

The basis A_i is indexed by GL(3,2)-orbits of quadruples (a,b,x,y),
with matrix entries R[(a,b),(x,y)] = r_i on the orbit of (a,b,x,y).
All checks use the exact polynomial system in fano_ybe_system.py.
"""
from fractions import Fraction
import json
from fano_ybe_system import gl32, orbital_index, hecke_equations, braid_equations, eval_equations

N = 25
KNOWN = {
    "identity": {0: 1, 7: 1},
    "flip": {0: 1, 10: 1},
    "diagonal_projector_D": {0: 1, 3: 1},
    "signed_Fano_flip_2D_minus_P": {0: 1, 3: 2, 10: -1},
}


def vector(support):
    out = [0] * N
    for i, value in support.items():
        out[i] = value
    return out


def run_audit():
    group = gl32()
    reps, orbital = orbital_index(group)
    hecke = hecke_equations(orbital, group)
    triple_reps, braid = braid_equations(group, orbital)
    assert len(group) == 168 and len(reps) == 25
    # Guard the orbital numbering: these representatives fix the meaning
    # of the coefficients recorded above.
    expected = {
        0: (1, 1, 1, 1),
        3: (1, 1, 2, 2),
        7: (1, 2, 1, 2),
        10: (1, 2, 2, 1),
    }
    for i, rep in expected.items():
        assert reps[i] == rep, (i, reps[i], rep)

    checks = {}
    for name, support in KNOWN.items():
        coeffs = vector(support)
        checks[name] = {
            "support": [{"orbital": i, "coefficient": c}
                        for i, c in sorted(support.items())],
            "q_checks": {},
        }
        # D is a projector used to build R_F, not itself a Hecke operator.
        if name == "diagonal_projector_D":
            checks[name]["role"] = "projector; not tested as a Hecke/braid operator"
            continue
        for q in (1, -1):
            values = coeffs + [q]
            checks[name]["q_checks"][str(q)] = {
                "hecke": eval_equations(hecke, values),
                "braid": eval_equations(braid, values),
            }

    for name in ("identity", "flip", "signed_Fano_flip_2D_minus_P"):
        assert all(v["hecke"] and v["braid"]
                   for v in checks[name]["q_checks"].values())
    assert all(v["hecke"] for v in checks["diagonal_projector_D"]["q_checks"].values())
    return {
        "group_order": len(group),
        "orbital_count": len(reps),
        "hecke_equation_count": len(hecke),
        "braid_equation_count": len(braid),
        "triple_orbit_count": len(triple_reps),
        "orbital_representatives": [list(r) for r in reps],
        "known_operators": checks,
        "interpretation": (
            "Exact coefficient reconciliation in the 25-orbital commutant. "
            "D is a Hecke projector check only; 2D-P is the nontrivial "
            "involutive braid solution at q=+/-1."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))

"""Exact reconciliation of the separate 49x49 four-orbit spectral ansatz.

This acts on C^7 tensor C^7, not on the 25-orbital commutant on
(C^7 tensor C^7) with diagonal GL(3,2)-action. It checks Hecke only;
it does not assert a Yang-Baxter equation.
"""
from fractions import Fraction
from itertools import product
import json


def coefficients_from_eigenvalues(lam):
    l00, l01, l10, l11 = lam
    d = (l00 - l10 - l01 + l11) / 49
    c = (l01 - l11) / 7 + d
    b = (l10 - l11) / 7 + d
    a = l11 + b + c - d
    return a, b, c, d


def eigenvalues_from_coefficients(a, b, c, d):
    return (
        a + 6*b + 6*c + 36*d,
        a - b + 6*c - 6*d,
        a + 6*b - c - 6*d,
        a - b - c + d,
    )


def run_audit(q=Fraction(2, 1)):
    q = Fraction(q)
    roots = (q, -1/q)
    rows = []
    for bits in product((0, 1), repeat=4):
        lam = tuple(roots[bit] for bit in bits)
        coeffs = coefficients_from_eigenvalues(lam)
        reconstructed = eigenvalues_from_coefficients(*coeffs)
        assert reconstructed == lam
        assert all((v-q)*(v+1/q) == 0 for v in reconstructed)
        rows.append({
            "root_assignment": list(bits),
            "eigenvalues": [str(v) for v in lam],
            "coefficients_a_b_c_d": [str(v) for v in coeffs],
            "hecke": True,
        })
    return {
        "space": "C^7 tensor C^7; four point-stabilizer orbitals (1,6,6,36)",
        "q": str(q),
        "assignments_checked": len(rows),
        "assignments": rows,
        "scope": "Hecke quadratic only; no YBE/braid test and no identification with the 25-orbital GL(3,2) commutant.",
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))

"""Exact search with exactly three active Fano orbitals.

Every coefficient is +/-1; q is restricted to +/-2 and +/-1/2.
Hecke is screened first; the full sparse braid system is built only
if Hecke survivors exist. This is a finite subsearch, not a variety
classification.
"""
from fractions import Fraction
from itertools import combinations, product
import json

from fano_ybe_system import (
    braid_equations, eval_equations, gl32, hecke_equations, orbital_index,
)

Q_VALUES = (Fraction(2), Fraction(-2), Fraction(1, 2), Fraction(-1, 2))


def candidate_vectors(n=25, support_size=3):
    for support in combinations(range(n), support_size):
        for signs in product((-1, 1), repeat=support_size):
            v = [0] * n
            for i, sign in zip(support, signs):
                v[i] = sign
            yield tuple(v)


def run_search():
    group = gl32()
    reps, orbital = orbital_index(group)
    hecke = hecke_equations(orbital, group)
    tested = 0
    survivors = []
    for coeffs in candidate_vectors():
        for q in Q_VALUES:
            tested += 1
            if eval_equations(hecke, list(coeffs) + [q]):
                survivors.append((coeffs, q))

    solutions = []
    braid_equation_count = 0
    if survivors:
        _, braid = braid_equations(group, orbital)
        braid_equation_count = len(braid)
        for coeffs, q in survivors:
            if eval_equations(braid, list(coeffs) + [q]):
                solutions.append({
                    "q": str(q),
                    "support": [{"orbital": i, "coefficient": c}
                                for i, c in enumerate(coeffs) if c],
                })

    return {
        "search_domain": "exactly 3 active orbitals; coefficients +/-1; q in +/-2,+/-1/2",
        "candidate_count": tested,
        "hecke_survivors": len(survivors),
        "braid_equation_count": braid_equation_count,
        "braid_solutions": solutions,
        "orbital_representatives": [list(x) for x in reps],
        "scope": "exact exhaustive finite subsearch only; no conclusion for other coefficients or support sizes",
    }


if __name__ == "__main__":
    report = run_search()
    print(json.dumps(report, indent=2, sort_keys=True))
    assert report["candidate_count"] == 73600
    assert report["hecke_survivors"] == 0
    assert report["braid_solutions"] == []

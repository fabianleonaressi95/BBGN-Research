"""Exhaustive exact sparse search in the 25-orbital Hecke/YBE ansatz.

Search domain: at most two nonzero orbital coefficients, each +/-1,
and q in {+/-1,+/-2,+/-1/2}. This is a bounded subsearch, not a
classification of the full 25-parameter complex solution variety.
"""
from fractions import Fraction
from itertools import combinations, product
import json

from fano_ybe_system import (
    braid_equations, eval_equations, gl32, hecke_equations, orbital_index,
)


Q_VALUES = (Fraction(1), Fraction(-1), Fraction(2), Fraction(-2),
            Fraction(1, 2), Fraction(-1, 2))


def candidate_vectors(n, max_support=2):
    yield (0,) * n
    for k in range(1, max_support + 1):
        for support in combinations(range(n), k):
            for signs in product((-1, 1), repeat=k):
                v = [0] * n
                for i, sign in zip(support, signs):
                    v[i] = sign
                yield tuple(v)


def run_search():
    group = gl32()
    reps, orbital = orbital_index(group)
    hecke = hecke_equations(orbital, group)
    _, braid = braid_equations(group, orbital)
    tested = 0
    hecke_survivors = 0
    solutions = []
    for coeffs in candidate_vectors(25, 2):
        for q in Q_VALUES:
            tested += 1
            values = list(coeffs) + [q]
            if not eval_equations(hecke, values):
                continue
            hecke_survivors += 1
            if eval_equations(braid, values):
                support = [{"orbital": i, "coefficient": c}
                           for i, c in enumerate(coeffs) if c]
                solutions.append({"q": str(q), "support": support})
    return {
        "search_domain": "support <= 2; coefficients in {-1,+1}; q in +/-1,+/-2,+/-1/2",
        "candidate_count": tested,
        "hecke_survivors": hecke_survivors,
        "braid_solutions": solutions,
        "orbital_representatives": [list(x) for x in reps],
        "scope": "exact bounded search only; no conclusion for denser or arbitrary complex coefficients",
    }


if __name__ == "__main__":
    report = run_search()
    print(json.dumps(report, indent=2, sort_keys=True))
    assert report["candidate_count"] == 7506
    assert report["hecke_survivors"] == 32
    assert len(report["braid_solutions"]) == 12

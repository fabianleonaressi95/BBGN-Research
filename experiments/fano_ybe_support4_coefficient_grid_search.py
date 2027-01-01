"""Exhaustive exact support-four search with coefficients in {-2,-1,1,2}."""
from fractions import Fraction
from itertools import combinations, product
import json

from fano_ybe_system import braid_equations, gl32, hecke_equations, orbital_index

COEFFICIENTS = (-2, -1, 1, 2)
Q_VALUES = (Fraction(2), Fraction(-2), Fraction(1, 2), Fraction(-1, 2))


def restrict_hecke(hecke, support):
    allowed = set(support) | {25}
    return tuple(
        tuple((monomial, coefficient) for monomial, coefficient in equation.items()
              if all(index in allowed for index in monomial))
        for equation in hecke
    )


def satisfies(equations, active, q, support):
    values = dict(zip(support, active))
    for equation in equations:
        total = 0
        for monomial, coefficient in equation:
            term = coefficient
            for index in monomial:
                term *= q if index == 25 else values[index]
            total += term
        if total:
            return False
    return True


def run_search():
    group = gl32()
    reps, orbital = orbital_index(group)
    hecke = hecke_equations(orbital, group)
    tested = 0
    survivors = []
    for support in combinations(range(25), 4):
        restricted = restrict_hecke(hecke, support)
        for active in product(COEFFICIENTS, repeat=4):
            for q in Q_VALUES:
                tested += 1
                if satisfies(restricted, active, q, support):
                    coeffs = [0] * 25
                    for index, value in zip(support, active):
                        coeffs[index] = value
                    survivors.append((tuple(coeffs), q))

    braid_solutions = []
    braid_equation_count = 0
    if survivors:
        _, braid = braid_equations(group, orbital)
        braid_equation_count = len(braid)
        for coeffs, q in survivors:
            values = list(coeffs) + [q]
            valid = True
            for equation in braid:
                total = 0
                for monomial, coefficient in equation.items():
                    term = coefficient
                    for index in monomial:
                        term *= values[index]
                    total += term
                if total:
                    valid = False
                    break
            if valid:
                braid_solutions.append({
                    "q": str(q),
                    "support": [{"orbital": i, "coefficient": c}
                                for i, c in enumerate(coeffs) if c],
                })

    return {
        "search_domain": "exactly 4 active orbitals; coefficients in {-2,-1,1,2}; q in {+/-2,+/-1/2}",
        "candidate_count": tested,
        "hecke_survivors": len(survivors),
        "braid_equation_count": braid_equation_count,
        "braid_solutions": braid_solutions,
        "orbital_representatives": [list(x) for x in reps],
    }


if __name__ == "__main__":
    result = run_search()
    print(json.dumps({
        "support_four_coefficient_grid_search": result,
        "scope": "exact finite search only; not a classification of the full 25-parameter complex solution variety",
    }, indent=2, sort_keys=True))
    assert result["candidate_count"] == 12953600

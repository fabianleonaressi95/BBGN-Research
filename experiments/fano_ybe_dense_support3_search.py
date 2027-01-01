"""Exact support-three searches in the 25-orbital Fano commutant.

Search A: coefficients +/-1, q in +/-2 and +/-1/2.
Search B: coefficients independently in {-2,-1,+1,+2}, same q grid.
The Hecke equations are screened exactly before constructing/checking
the full braid system for survivors.
"""
from fractions import Fraction
from itertools import combinations, product
import json

from fano_ybe_support4_unit_search import run_search as run_support4_search

from fano_ybe_system import (
    braid_equations, eval_equations, gl32, hecke_equations, orbital_index,
)

Q_VALUES = (Fraction(2), Fraction(-2), Fraction(1, 2), Fraction(-1, 2))
GRID_COEFFICIENTS = (-2, -1, 1, 2)


def candidate_vectors(n=25, support_size=3):
    for support in combinations(range(n), support_size):
        for active in product((-1, 1), repeat=support_size):
            v = [0] * n
            for i, value in zip(support, active):
                v[i] = value
            yield tuple(v)


def filtered_hecke_for_support(hecke, support):
    allowed = set(support) | {25}
    return tuple(
        tuple((mon, coeff) for mon, coeff in equation.items()
              if all(index in allowed for index in mon))
        for equation in hecke
    )


def passes_filtered_hecke(equations, active_values, q, support):
    values = dict(zip(support, active_values))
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
    }


def run_coefficient_grid_search():
    group = gl32()
    reps, orbital = orbital_index(group)
    hecke = hecke_equations(orbital, group)
    tested = 0
    survivors = []
    for support in combinations(range(25), 3):
        restricted = filtered_hecke_for_support(hecke, support)
        for active in product(GRID_COEFFICIENTS, repeat=3):
            for q in Q_VALUES:
                tested += 1
                if passes_filtered_hecke(restricted, active, q, support):
                    coeffs = [0] * 25
                    for i, value in zip(support, active):
                        coeffs[i] = value
                    survivors.append((tuple(coeffs), q))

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
        "search_domain": "exactly 3 active orbitals; each coefficient in {-2,-1,+1,+2}; q in +/-2,+/-1/2",
        "candidate_count": tested,
        "hecke_survivors": len(survivors),
        "braid_equation_count": braid_equation_count,
        "braid_solutions": solutions,
        "orbital_representatives": [list(x) for x in reps],
    }


if __name__ == "__main__":
    report = {
        "unit_coefficient_search": run_search(),
        "four_value_coefficient_grid_search": run_coefficient_grid_search(),
        "support_four_unit_search": run_support4_search(),
        "scope": "exact finite domains only; no classification of the full 25-parameter complex solution variety",
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    assert report["unit_coefficient_search"]["candidate_count"] == 73600
    assert report["unit_coefficient_search"]["hecke_survivors"] == 0
    assert report["four_value_coefficient_grid_search"]["candidate_count"] == 588800
    assert report["four_value_coefficient_grid_search"]["hecke_survivors"] == 0
    assert report["four_value_coefficient_grid_search"]["braid_solutions"] == []
    assert report["support_four_unit_search"]["candidate_count"] == 809600

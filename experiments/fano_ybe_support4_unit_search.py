"""Exact support-four, unit-coefficient search in the 25-orbital Fano commutant."""
from fractions import Fraction
from itertools import combinations, product
import json

from fano_ybe_system import braid_equations, gl32, hecke_equations, orbital_index

Q_VALUES = (Fraction(2), Fraction(-2), Fraction(1, 2), Fraction(-1, 2))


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
    for support in combinations(range(25), 4):
        restricted = filtered_hecke_for_support(hecke, support)
        for active in product((-1, 1), repeat=4):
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
            # All arithmetic is integer/rational; no numerical tolerance.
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
                solutions.append({
                    "q": str(q),
                    "support": [{"orbital": i, "coefficient": c}
                                for i, c in enumerate(coeffs) if c],
                })

    return {
        "search_domain": "exactly 4 active orbitals; coefficients +/-1; q in +/-2,+/-1/2",
        "candidate_count": tested,
        "hecke_survivors": len(survivors),
        "braid_equation_count": braid_equation_count,
        "braid_solutions": solutions,
        "orbital_representatives": [list(x) for x in reps],
    }


if __name__ == "__main__":
    report = {
        "support_four_unit_search": run_search(),
        "scope": "exact finite domain only; not a classification of the full 25-parameter complex solution variety",
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    assert report["support_four_unit_search"]["candidate_count"] == 809600

#!/usr/bin/env python3
"""Deterministic simulated-annealing search for lower-live-ancilla leaf orders.

The underlying evaluator is the exact lifetime-aware XOR-DAG simulator. The
search explores term permutations; it does not claim global optimality.
"""
import math
import random

from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
)
from q6_dqi_majorana_liveness_schedule import build_dag, schedule


def make_problem(terms):
    xforms = [x for x, _, _ in terms]
    yforms = [y for _, y, _ in terms]
    xn, xo = build_dag(xforms)
    yn, yo = build_dag(yforms)
    nodes = dict(xn)
    offset = max(nodes, default=11) + 1
    remap = {k: k + offset for k in yn}
    for k, (a, b) in yn.items():
        nodes[remap[k]] = (remap.get(a, a), remap.get(b, b))
    return nodes, xo, tuple(remap.get(v, v) for v in yo)


def score(result):
    # Ancilla count dominates; CNOT count and recomputation break ties.
    return (result["peak_clean_ancillas"],
            result["parity_cnot_total"],
            result["recomputed_xor_nodes"])


def optimize(name, terms, restarts=8, steps=6000):
    nodes, xo, yo = make_problem(terms)
    n = len(xo)
    baseline_orders = [tuple(range(n)), tuple(reversed(range(n)))]
    baseline_orders += [tuple((i + s) % n for i in range(n))
                        for s in range(1, n)]
    best_order = None
    best_result = None
    for order in baseline_orders:
        result = schedule(nodes, xo, yo, order)
        if best_result is None or score(result) < score(best_result):
            best_order, best_result = order, result

    global_rng = random.Random(20270101)
    accepted = 0
    for restart in range(restarts):
        order = list(range(n))
        global_rng.shuffle(order)
        current = schedule(nodes, xo, yo, tuple(order))
        current_score = score(current)
        if current_score < score(best_result):
            best_order, best_result = tuple(order), current
        for step in range(steps):
            i, j = global_rng.sample(range(n), 2)
            candidate = order.copy()
            candidate[i], candidate[j] = candidate[j], candidate[i]
            candidate_result = schedule(nodes, xo, yo, tuple(candidate))
            candidate_score = score(candidate_result)
            # Lexicographic objective encoded with safe dominance weights.
            cur_energy = current_score[0] * 1_000_000 + current_score[1] * 1000 + current_score[2]
            new_energy = candidate_score[0] * 1_000_000 + candidate_score[1] * 1000 + candidate_score[2]
            temp = max(0.05, 3.0 * (1.0 - step / steps))
            if new_energy <= cur_energy or global_rng.random() < math.exp(
                    min(0.0, (cur_energy - new_energy) / temp)):
                order, current, current_score = candidate, candidate_result, candidate_score
                accepted += 1
            if candidate_score < score(best_result):
                best_order, best_result = tuple(candidate), candidate_result

    assert best_result["toffoli_count"] == 42
    assert best_result["recomputed_xor_nodes"] == 0
    assert best_result["compute_cnot"] == best_result["uncompute_cnot"]
    print(f"{name}:")
    print(f"  best tested peak live parity ancillas: {best_result['peak_clean_ancillas']}")
    print(f"  parity CNOTs per pass: {best_result['parity_cnot_total']}")
    print(f"  nonlinear leaves: {best_result['toffoli_count']}")
    print(f"  recomputed XOR nodes: {best_result['recomputed_xor_nodes']}")
    print(f"  candidate schedules evaluated: {len(baseline_orders) + restarts * (steps + 1)}")
    print(f"  accepted annealing moves: {accepted}")
    print(f"  best leaf order: {best_order}")
    return best_result


def main():
    raw = gf4_terms()
    T = tuple(tower_data())
    Ti = mat_inverse(T)
    tk = precompose(raw, ymap=Ti, outmap=T)
    kk = precompose(raw, xmap=Ti, ymap=Ti, outmap=T)
    a = optimize("MUL_TK_K", tk)
    b = optimize("MUL_KK_K", kk)
    assert a["toffoli_count"] == b["toffoli_count"] == 42
    print("EXACT_CERTIFICATE: each reported candidate is evaluated by the exact")
    print("lifetime-aware simulator; all parity ancillas are uncomputed.")
    print("NUMERIC: best values are search results, not global optima.")
    print("OPEN: joint parallel gate scheduling and global resource optimum.")


if __name__ == "__main__":
    main()

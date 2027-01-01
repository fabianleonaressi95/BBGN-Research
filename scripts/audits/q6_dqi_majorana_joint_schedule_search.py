#!/usr/bin/env python3
"""Joint depth/ancilla search for the Q6-DQI parallel logical scheduler.

Every sampled leaf order is evaluated by the same exact reversible logical
scheduler used in q6_dqi_majorana_parallel_list_scheduler.py. The search
reports a sampled Pareto frontier (parallel logical depth, peak live parity
ancillas); it does not claim a global optimum or physical compilation.
"""
import random

import q6_dqi_majorana_parallel_list_scheduler as scheduler
from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
)
from q6_dqi_majorana_liveness_schedule import candidate_orders


def install_fanout_cache():
    original = scheduler.fanout_gates
    cache = {}

    def cached(terms, and_base, output_base):
        key = tuple(tuple(term) for term in terms)
        if key not in cache:
            cache[key] = original(terms, and_base, output_base)
        # The returned colour classes are read-only in schedule_candidate.
        return cache[key]

    scheduler.fanout_gates = cached


def add_pareto(frontier, result):
    point = (result["depth"], result["peak_parity"])
    if any(d <= point[0] and p <= point[1] and (d, p) != point
           for d, p in frontier):
        return
    if point in frontier:
        return
    dominated = [q for q in frontier
                 if point[0] <= q[0] and point[1] <= q[1]
                 and q != point]
    for q in dominated:
        del frontier[q]
    frontier[point] = {
        "depth": point[0],
        "peak_parity": point[1],
        "peak_clean_work": result["peak_clean_work"],
        "serial_upper": result["serial_upper"],
        "cx": result["cx"],
        "ccx": result["ccx"],
        "order": result["order"],
    }


def search(name, terms, restarts=8, swaps_per_restart=1500):
    frontier = {}
    seen = set()
    rng = random.Random(20270101)
    baseline = candidate_orders(42)

    def evaluate(order):
        key = tuple(order)
        if key in seen:
            return
        seen.add(key)
        result = scheduler.schedule_candidate(terms, key)
        assert result["ccx"] == 84
        assert result["depth"] <= result["serial_upper"]
        add_pareto(frontier, result)

    for order in baseline:
        evaluate(order)

    for _ in range(restarts):
        order = list(range(42))
        rng.shuffle(order)
        evaluate(order)
        for _ in range(swaps_per_restart):
            i, j = rng.sample(range(42), 2)
            order[i], order[j] = order[j], order[i]
            evaluate(order)

    assert frontier
    points = sorted(frontier.values(), key=lambda r: (r["depth"], r["peak_parity"]))
    shallowest = min(points, key=lambda r: (r["depth"], r["peak_parity"]))
    smallest = min(points, key=lambda r: (r["peak_parity"], r["depth"]))
    print(f"{name}:")
    print(f"  unique leaf orders evaluated: {len(seen)}")
    print(f"  sampled Pareto points: {len(points)}")
    print(f"  shallowest sampled: depth={shallowest['depth']}, "
          f"peak_parity={shallowest['peak_parity']}, "
          f"clean_work={shallowest['peak_clean_work']}")
    print(f"  lowest-ancilla sampled: depth={smallest['depth']}, "
          f"peak_parity={smallest['peak_parity']}, "
          f"clean_work={smallest['peak_clean_work']}")
    print("  Pareto frontier (depth, peak parity ancillas):")
    for item in points:
        print(f"    ({item['depth']}, {item['peak_parity']})")
    print("  EXACT_CERTIFICATE: each candidate passes the reversible scheduler's")
    print("    per-wire order, layer-disjointness, parity-cleanup, and gate-count checks.")
    print("  NUMERIC: frontier is over sampled permutations only; not globally optimal.")
    return points


def main():
    install_fanout_cache()
    raw = gf4_terms()
    T = tuple(tower_data())
    Ti = mat_inverse(T)
    tk = precompose(raw, ymap=Ti, outmap=T)
    kk = precompose(raw, xmap=Ti, ymap=Ti, outmap=T)
    a = search("MUL_TK_K", tk)
    b = search("MUL_KK_K", kk)
    assert a and b
    print("OPEN: global joint optimum, physical routing, Majorana-native AND,")
    print("measurement/feed-forward, QEC, and backend compilation.")


if __name__ == "__main__":
    main()

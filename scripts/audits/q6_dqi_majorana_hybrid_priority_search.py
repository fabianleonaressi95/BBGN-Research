#!/usr/bin/env python3
"""Two-stage joint leaf-order / ready-gate priority search.

Stage 1 evaluates the 12,040 deterministic leaf orders with the certified ASAP
scheduler and builds a candidate pool from its Pareto set and several ranked
slices. Stage 2 crosses that pool with all ready-gate policies. This spends
priority-scheduler evaluations on promising orders instead of crossing every
policy with every permutation. It is a finite deterministic search, not an
exhaustive topological-schedule optimizer or a physical compiler.
"""
import random

import q6_dqi_majorana_parallel_list_scheduler as asap
import q6_dqi_majorana_priority_scheduler_search as priority
from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
)
from q6_dqi_majorana_liveness_schedule import candidate_orders


def full_order_sample():
    orders = [tuple(x) for x in candidate_orders(42)]
    rng = random.Random(20270101)
    seen = set(orders)
    for _ in range(8):
        order = list(range(42))
        rng.shuffle(order)
        key = tuple(order)
        if key not in seen:
            seen.add(key)
            orders.append(key)
        for _ in range(1500):
            i, j = rng.sample(range(42), 2)
            order[i], order[j] = order[j], order[i]
            key = tuple(order)
            if key not in seen:
                seen.add(key)
                orders.append(key)
    return orders


def add_frontier(frontier, result):
    point = (result["depth"], result["peak_parity"])
    if any(d <= point[0] and p <= point[1] and (d, p) != point
           for d, p in frontier):
        return
    if point in frontier:
        return
    for old in list(frontier):
        if point[0] <= old[0] and point[1] <= old[1]:
            del frontier[old]
    frontier[point] = result


def shortlist(terms, orders, top_k=64):
    evaluated = []
    frontier = {}
    for order in orders:
        result = asap.schedule_candidate(terms, order)
        evaluated.append(result)
        add_frontier(frontier, result)

    # Keep baseline rotations, every sampled Pareto witness, and ranked
    # candidates under depth, workspace, and balanced scalar objectives.
    chosen = {tuple(x) for x in candidate_orders(42)}
    chosen.update(tuple(r["order"]) for r in frontier.values())
    rankings = (
        sorted(evaluated, key=lambda r: (r["depth"], r["peak_parity"], r["order"])),
        sorted(evaluated, key=lambda r: (r["peak_parity"], r["depth"], r["order"])),
        sorted(evaluated, key=lambda r: (r["depth"] + r["peak_parity"],
                                         r["depth"], r["order"])),
    )
    per_rank = max(1, top_k // len(rankings))
    for ranking in rankings:
        chosen.update(tuple(r["order"]) for r in ranking[:per_rank])
    # Fill remaining slots by balanced rank, with stable deterministic order.
    if len(chosen) < top_k:
        balanced = sorted(evaluated,
                          key=lambda r: (r["depth"] + 2*r["peak_parity"],
                                         r["depth"], r["peak_parity"], r["order"]))
        for r in balanced:
            chosen.add(tuple(r["order"]))
            if len(chosen) >= top_k:
                break
    return sorted(chosen), frontier, len(evaluated)


def search(name, terms, orders):
    candidates, asap_frontier, asap_count = shortlist(terms, orders)
    hybrid_frontier = {}
    best = None
    evaluated = 0
    for order in candidates:
        for policy in priority.POLICIES:
            result = priority.build_candidate(terms, order, policy)
            evaluated += 1
            assert result["ccx"] == 84
            assert result["cx"] == (874 if name == "MUL_TK_K" else 958)
            add_frontier(hybrid_frontier, result)
            if best is None or (
                result["depth"], result["peak_clean_work"], result["policy"],
                result["order"]
            ) < (
                best["depth"], best["peak_clean_work"], best["policy"],
                best["order"]
            ):
                best = result

    # Compare against the known best points from the previous 12,040-order
    # ASAP search. A hybrid point must dominate or equal a known point to count
    # as a genuine Pareto improvement.
    known = {(76, 43), (80, 41), (84, 40), (90, 39), (100, 38)} if name == "MUL_TK_K" else {
        (76, 42), (82, 40)
    }
    hybrid_points = set(hybrid_frontier)
    improved = sorted(p for p in hybrid_points
                      if any(p[0] <= q[0] and p[1] <= q[1] and p != q
                             for q in known))
    print(f"{name}:")
    print(f"  stage-1 ASAP orders evaluated: {asap_count}")
    print(f"  stage-1 ASAP Pareto points: {sorted(asap_frontier)}")
    print(f"  hybrid shortlist size: {len(candidates)}")
    print(f"  priority policies per shortlisted order: {len(priority.POLICIES)}")
    print(f"  stage-2 priority schedules evaluated: {evaluated}")
    print(f"  best balanced candidate: depth={best['depth']}, "
          f"peak_parity={best['peak_parity']}, "
          f"clean_work={best['peak_clean_work']}, policy={best['policy']}")
    print("  hybrid Pareto frontier (depth, peak parity):")
    for point in sorted(hybrid_frontier):
        print(f"    {point} via {hybrid_frontier[point]['policy']}")
    print(f"  strict improvements over previously reported Pareto set: {improved}")
    print("  EXACT_CERTIFICATE: each stage-2 candidate preserves per-wire order,")
    print("    layer disjointness, parity cleanup, and exact gate counts.")
    print("  NUMERIC: finite two-stage deterministic search; no global optimum claim.")
    return hybrid_frontier


def main():
    orders = full_order_sample()
    assert len(orders) == 12040, len(orders)
    raw = gf4_terms()
    T = tuple(tower_data())
    Ti = mat_inverse(T)
    tk = precompose(raw, ymap=Ti, outmap=T)
    kk = precompose(raw, xmap=Ti, ymap=Ti, outmap=T)
    a = search("MUL_TK_K", tk, orders)
    b = search("MUL_KK_K", kk, orders)
    assert a and b
    print("OPEN: exhaustive topological optimality, physical routing, native")
    print("Majorana AND, measurement/feed-forward, QEC, and backend compilation.")


if __name__ == "__main__":
    main()

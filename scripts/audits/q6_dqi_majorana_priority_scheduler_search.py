#!/usr/bin/env python3
"""Priority-policy search for the Q6-DQI gate-disjoint logical scheduler.

Unlike a fixed ASAP scan, this builds the per-wire dependency DAG and compares
deterministic ready-gate priority policies. Every policy preserves each wire's
gate order and emits pairwise wire-disjoint layers. This remains a logical
scheduler, not a physical or Majorana-native compiler.
"""
from collections import Counter, defaultdict
import random

import q6_dqi_majorana_parallel_list_scheduler as base
from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
)
from q6_dqi_majorana_liveness_schedule import candidate_orders


_FANOUT_CACHE = {}
_ORIGINAL_FANOUT = base.fanout_gates


def cached_fanout(terms, and_base, output_base):
    key = (tuple(tuple(t) for t in terms), and_base, output_base)
    if key not in _FANOUT_CACHE:
        _FANOUT_CACHE[key] = _ORIGINAL_FANOUT(terms, and_base, output_base)
    return _FANOUT_CACHE[key]


base.fanout_gates = cached_fanout


POLICIES = (
    "critical_ccx",
    "critical_cx",
    "critical_reverse",
    "ccx_first",
    "cx_first",
    "long_wire_first",
    "short_wire_first",
    "index_reverse",
)


def priority_schedule(gates, policy):
    """List-schedule a gate DAG using a deterministic ready-gate policy."""
    n = len(gates)
    predecessors = [set() for _ in gates]
    successors = [[] for _ in gates]
    last = {}
    for i, (_, wires, _, _) in enumerate(gates):
        for wire in wires:
            if wire in last:
                predecessors[i].add(last[wire])
                successors[last[wire]].append(i)
            last[wire] = i

    indegree = [len(p) for p in predecessors]
    # Reverse index order is a valid reverse topological order of this DAG.
    remaining = [1] * n
    for i in range(n - 1, -1, -1):
        if successors[i]:
            remaining[i] = 1 + max(remaining[j] for j in successors[i])

    wire_load = Counter(w for _, wires, _, _ in gates for w in wires)
    ready = {i for i, d in enumerate(indegree) if d == 0}
    layers = []
    placed = 0

    def key(i):
        kind, wires, _, _ = gates[i]
        cp = remaining[i]
        load = sum(wire_load[w] for w in wires)
        if policy == "critical_ccx":
            return (-cp, kind != "CCX", i)
        if policy == "critical_cx":
            return (-cp, kind != "CX", i)
        if policy == "critical_reverse":
            return (-cp, -i)
        if policy == "ccx_first":
            return (kind != "CCX", -cp, i)
        if policy == "cx_first":
            return (kind != "CX", -cp, i)
        if policy == "long_wire_first":
            return (-load, -cp, i)
        if policy == "short_wire_first":
            return (load, -cp, i)
        if policy == "index_reverse":
            return (-i,)
        raise ValueError(policy)

    while ready:
        chosen = []
        used = set()
        for i in sorted(ready, key=key):
            support = set(gates[i][1])
            if not (used & support):
                chosen.append(i)
                used |= support
        assert chosen, "ready set did not yield a schedulable gate"
        layers.append(chosen)
        for i in chosen:
            ready.remove(i)
        newly_ready = []
        for i in chosen:
            placed += 1
            for j in successors[i]:
                indegree[j] -= 1
                if indegree[j] == 0:
                    newly_ready.append(j)
        ready.update(newly_ready)

    assert placed == n
    # Exact certificate checks: every dependency is in an earlier layer.
    layer_of = {}
    for depth, ids in enumerate(layers):
        support = set()
        for i in ids:
            wires = set(gates[i][1])
            assert not (support & wires), f"wire collision at depth {depth}"
            support |= wires
            layer_of[i] = depth
    for i, pred in enumerate(predecessors):
        assert all(layer_of[p] < layer_of[i] for p in pred)
    return layers


def build_candidate(terms, order, policy):
    nodes, xo, yo, output_base, and_base = base.combined_problem(terms)
    pass_a, stats_a = base.parity_pass(
        nodes, xo, yo, order, and_base, "compute"
    )
    fanout = base.fanout_gates(terms, and_base, output_base)
    pass_c, stats_c = base.parity_pass(
        nodes, xo, yo, order, and_base, "clear"
    )

    layers_a = priority_schedule(pass_a, policy)
    layers_c = priority_schedule(pass_c, policy)
    # The fanout remains the certified 26-colour block between barriers.
    assert len(fanout) == 26
    gate_counts = Counter(g[0] for g in pass_a + pass_c)
    gate_counts["CX"] += 246
    gate_counts["CCX"] += 0
    assert gate_counts["CX"] == (
        stats_a["compute"] + stats_a["uncompute"]
        + stats_c["compute"] + stats_c["uncompute"] + 246
    )
    assert gate_counts["CCX"] == 84
    assert stats_a["compute"] == stats_a["uncompute"]
    assert stats_c["compute"] == stats_c["uncompute"]
    assert stats_a["toffoli"] == stats_c["toffoli"] == 42

    depth = len(layers_a) + 26 + len(layers_c)
    peak = max(stats_a["peak_parity"], stats_c["peak_parity"])
    return {
        "depth": depth,
        "peak_parity": peak,
        "peak_clean_work": peak + 42,
        "cx": gate_counts["CX"],
        "ccx": gate_counts["CCX"],
        "policy": policy,
        "order": tuple(order),
        "compute_depth": len(layers_a),
        "cleanup_depth": len(layers_c),
    }


def pareto_add(frontier, result):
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


def candidate_orders_with_restarts():
    orders = [tuple(x) for x in candidate_orders(42)]
    rng = random.Random(20270102)
    for _ in range(8):
        order = list(range(42))
        rng.shuffle(order)
        orders.append(tuple(order))
    # Preserve order while removing duplicates.
    return list(dict.fromkeys(orders))


def search(name, terms):
    orders = candidate_orders_with_restarts()
    frontier = {}
    best = None
    evaluated = 0
    for order in orders:
        for policy in POLICIES:
            result = build_candidate(terms, order, policy)
            evaluated += 1
            assert result["ccx"] == 84
            assert result["cx"] == (874 if name == "MUL_TK_K" else 958)
            pareto_add(frontier, result)
            if best is None or (
                result["depth"], result["peak_clean_work"], result["policy"],
                result["order"]
            ) < (
                best["depth"], best["peak_clean_work"], best["policy"],
                best["order"]
            ):
                best = result

    points = [frontier[k] for k in sorted(frontier)]
    print(f"{name}:")
    print(f"  leaf orders: {len(orders)}")
    print(f"  priority policies: {len(POLICIES)}")
    print(f"  schedules evaluated: {evaluated}")
    print(f"  best policy: {best['policy']}")
    print(f"  best depth: {best['depth']}")
    print(f"  best peak parity ancillas: {best['peak_parity']}")
    print(f"  best peak clean work ancillas: {best['peak_clean_work']}")
    print(f"  phase depths: compute={best['compute_depth']}, "
          f"fanout=26, cleanup={best['cleanup_depth']}")
    print("  sampled Pareto frontier (depth, peak parity ancillas):")
    for item in points:
        print(f"    ({item['depth']}, {item['peak_parity']}) "
              f"via {item['policy']}")
    print("  EXACT_CERTIFICATE: each schedule preserves per-wire dependencies,")
    print("    layer-disjointness, parity cleanup, and exact gate counts.")
    print("  NUMERIC: policy/order frontier is a finite deterministic sample.")
    return points


def main():
    raw = gf4_terms()
    T = tuple(tower_data())
    Ti = mat_inverse(T)
    tk = precompose(raw, ymap=Ti, outmap=T)
    kk = precompose(raw, xmap=Ti, ymap=Ti, outmap=T)
    a = search("MUL_TK_K", tk)
    b = search("MUL_KK_K", kk)
    assert a and b
    print("OPEN: global scheduling optimum, physical routing, Majorana-native")
    print("AND gadget, measurement/feed-forward, QEC, and backend compilation.")


if __name__ == "__main__":
    main()

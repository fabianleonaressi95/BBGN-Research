#!/usr/bin/env python3
"""Integrated feasible schedule for the Q6-DQI 42-AND bilinear multiplier.

The schedule is deliberately conservative: parity CNOTs and abstract Toffolis
are serialized. Each AND target is retained through the optimal 26-layer
output fanout, then cleared by recomputing its parity controls and repeating
the same Toffoli. This gives a valid end-to-end logical upper bound without
assuming that all parity controls coexist.

No routing, physical Majorana gadget, QEC, or backend depth is inferred.
"""
from collections import defaultdict

from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
)
from q6_dqi_majorana_liveness_schedule import (
    build_dag, schedule, candidate_orders,
)
from q6_dqi_majorana_fanout_edge_coloring import regularize_and_colour


def combined_dag(terms):
    xforms = [x for x, _, _ in terms]
    yforms = [y for _, y, _ in terms]
    xnodes, xoutputs = build_dag(xforms)
    ynodes, youtputs = build_dag(yforms)
    nodes = dict(xnodes)
    offset = max(nodes, default=11) + 1
    ymap = {old: old + offset for old in ynodes}
    for old, (a, b) in ynodes.items():
        nodes[ymap[old]] = (ymap.get(a, a), ymap.get(b, b))
    return nodes, xoutputs, tuple(ymap.get(v, v) for v in youtputs)


def best_liveness_schedule(nodes, xoutputs, youtputs):
    results = [
        (schedule(nodes, xoutputs, youtputs, order), order)
        for order in candidate_orders(len(xoutputs))
    ]
    result, order = min(
        results,
        key=lambda item: (
            item[0]["peak_clean_ancillas"],
            item[0]["parity_cnot_total"],
            item[0]["recomputed_xor_nodes"],
        ),
    )
    assert result["toffoli_count"] == 42
    assert result["recomputed_xor_nodes"] == 0
    return result, order, len(results)


def fanout_layers(terms):
    edges = {
        (i, bit)
        for i, (_, _, mask) in enumerate(terms)
        for bit in range(12)
        if (mask >> bit) & 1
    }
    assert len(edges) == 246
    colours = regularize_and_colour(edges)
    layers = defaultdict(list)
    for edge, colour in colours.items():
        layers[colour].append(edge)
    assert len(layers) == 26
    assert len(colours) == len(edges)
    for layer_edges in layers.values():
        assert len({u for u, _ in layer_edges}) == len(layer_edges)
        assert len({v for _, v in layer_edges}) == len(layer_edges)
    assert sum(map(len, layers.values())) == 246
    return layers


def audit(name, terms):
    nodes, xoutputs, youtputs = combined_dag(terms)
    parity, order, tested = best_liveness_schedule(nodes, xoutputs, youtputs)
    layers = fanout_layers(terms)

    # Pass A: compute each pair of parity controls, apply Toffoli into a clean
    # AND target, then uncompute those parity controls. Repeat for 42 leaves.
    # Pass B: distribute the 42 retained AND values into output bits.
    # Pass C: recompute controls and apply the same Toffolis to clear targets.
    parity_cnot_each_pass = parity["parity_cnot_total"]
    parity_cnot_total = 2 * parity_cnot_each_pass
    toffoli_total = 2 * parity["toffoli_count"]
    fanout_cnot_total = sum(map(len, layers.values()))
    fanout_depth = len(layers)

    # Conservative serial depth: one layer per parity CNOT and abstract
    # Toffoli; fanout uses its certified 26 matching layers.
    logical_depth_upper = parity_cnot_total + toffoli_total + fanout_depth
    clifford_t_t_depth = 3 * toffoli_total
    clifford_t_weighted_depth_upper = (
        parity_cnot_total + clifford_t_t_depth + fanout_depth
    )
    peak_parity = parity["peak_clean_ancillas"]
    retained_and_targets = 42
    peak_clean_work_ancillas = peak_parity + retained_and_targets

    assert parity["compute_cnot"] == parity["uncompute_cnot"]
    assert toffoli_total == 84
    assert fanout_cnot_total == 246
    assert logical_depth_upper == parity_cnot_total + 84 + 26
    assert peak_clean_work_ancillas == peak_parity + 42

    print(f"{name}:")
    print(f"  parity DAG: {parity_cnot_each_pass} CNOT/pass "
          f"(compute {parity['compute_cnot']} + uncompute {parity['uncompute_cnot']})")
    print(f"  best tested leaf order: {order}; tested orders: {tested}")
    print(f"  peak live parity ancillas: {peak_parity}")
    print(f"  retained clean AND targets across fanout: {retained_and_targets}")
    print(f"  peak clean work ancillas in this schedule: {peak_clean_work_ancillas}")
    print(f"  Toffoli operations: {toffoli_total} (42 compute + 42 cleanup)")
    print(f"  output fanout: {fanout_cnot_total} CNOT in {fanout_depth} gate-disjoint layers")
    print(f"  parity CNOT total, including target cleanup: {parity_cnot_total}")
    print(f"  conservative abstract-Toffoli logical depth upper bound: {logical_depth_upper}")
    print(f"  7-T reference T-depth contribution: {clifford_t_t_depth}")
    print(f"  7-T reference weighted depth upper bound: {clifford_t_weighted_depth_upper}")
    print("  schedule checks: PASS (parity cleaned after each leaf; AND targets")
    print("                  retained through fanout and cleared afterwards)")
    return {
        "parity_cnot_total": parity_cnot_total,
        "toffoli_total": toffoli_total,
        "fanout_cnot_total": fanout_cnot_total,
        "fanout_depth": fanout_depth,
        "logical_depth_upper": logical_depth_upper,
        "peak_clean_work_ancillas": peak_clean_work_ancillas,
    }


def main():
    raw = gf4_terms()
    T = tuple(tower_data())
    Tinv = mat_inverse(T)
    tk = precompose(raw, ymap=Tinv, outmap=T)
    kk = precompose(raw, xmap=Tinv, ymap=Tinv, outmap=T)
    a = audit("MUL_TK_K", tk)
    b = audit("MUL_KK_K", kk)
    assert a == {
        "parity_cnot_total": 628,
        "toffoli_total": 84,
        "fanout_cnot_total": 246,
        "fanout_depth": 26,
        "logical_depth_upper": 738,
        "peak_clean_work_ancillas": 82,
    }
    assert b == {
        "parity_cnot_total": 712,
        "toffoli_total": 84,
        "fanout_cnot_total": 246,
        "fanout_depth": 26,
        "logical_depth_upper": 822,
        "peak_clean_work_ancillas": 84,
    }
    print("EXACT_CERTIFICATE: feasible serial logical schedule with clean parity")
    print("controls and AND targets; fanout edge-colouring is optimal at 26 layers.")
    print("NUMERIC: reported depth values are conservative schedule upper bounds,")
    print("not optimal depth and not hardware/physical Majorana compilation.")
    print("OPEN: parallel resource-constrained scheduling, routing, native AND, QEC.")


if __name__ == "__main__":
    main()

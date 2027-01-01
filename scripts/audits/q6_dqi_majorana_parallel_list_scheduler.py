#!/usr/bin/env python3
"""Gate-disjoint list scheduler for the integrated Q6-DQI logical multiplier.

Builds an explicit reversible gate stream:
  parity-DAG compute -> 42 Toffolis -> parity-DAG uncompute
  -> 246 output fanout CNOTs in the certified 26 edge-colours
  -> parity-DAG recompute -> 42 Toffolis clearing the AND targets.

A per-wire predecessor relation preserves the exact sequential circuit.
Independent gates are placed ASAP in the same layer. Fanout is scheduled
with its exact matching colours and a barrier between the three phases.
This is a logical scheduling model, not a routed or physical implementation.
"""
from collections import Counter, defaultdict

from q6_dqi_mul_kk_k_ablation import gf4_terms, precompose, tower_data, mat_inverse
from q6_dqi_majorana_liveness_schedule import build_dag, candidate_orders
from q6_dqi_majorana_fanout_edge_coloring import regularize_and_colour


def combined_problem(terms):
    """Use disjoint X/Y input banks and disjoint parity-ancilla banks."""
    xforms = [x for x, _, _ in terms]
    yforms = [y for _, y, _ in terms]
    xn, xo = build_dag(xforms)
    yn, yo = build_dag(yforms)

    nodes = {}
    xmap = {k: 24 + i for i, k in enumerate(sorted(xn))}
    ybase = 24 + len(xn)
    ymap = {k: ybase + i for i, k in enumerate(sorted(yn))}

    for old, (a, b) in xn.items():
        nodes[xmap[old]] = (xmap.get(a, a), xmap.get(b, b))
    for old, (a, b) in yn.items():
        nodes[ymap[old]] = (ymap.get(a, 12 + a if a < 12 else a),
                            ymap.get(b, 12 + b if b < 12 else b))
    xoutputs = tuple(xmap.get(v, v) for v in xo)
    youtputs = tuple(ymap.get(v, 12 + v if v < 12 else v) for v in yo)
    output_base = ybase + len(yn)
    and_base = output_base + 12
    return nodes, xoutputs, youtputs, output_base, and_base


def parity_pass(nodes, xoutputs, youtputs, order, and_base, target_mode):
    """Emit a sequential, reversible parity/Toffoli pass and return gates."""
    refs = Counter()
    for a, b in nodes.values():
        refs[a] += 1
        refs[b] += 1
    for v in xoutputs:
        refs[v] += 1
    for v in youtputs:
        refs[v] += 1

    gates = []
    live = set()
    peak = 0
    compute = 0
    uncompute = 0

    def emit_cx(control, target, phase):
        nonlocal compute, uncompute
        gates.append(("CX", (control, target), phase, None))
        if phase == "compute":
            compute += 1
        else:
            uncompute += 1

    def ensure(signal):
        nonlocal peak
        if signal < 24 or signal in live:
            return
        a, b = nodes[signal]
        ensure(a)
        ensure(b)
        live.add(signal)
        emit_cx(a, signal, "compute")
        peak = max(peak, len(live))

    def release(signal):
        if signal < 24:
            return
        refs[signal] -= 1
        if refs[signal] == 0 and signal in live:
            a, b = nodes[signal]
            live.remove(signal)
            emit_cx(a, signal, "uncompute")
            release(a)
            release(b)

    for i in order:
        x, y = xoutputs[i], youtputs[i]
        ensure(x)
        ensure(y)
        gates.append(("CCX", (x, y, and_base + i), "nonlinear", None))
        release(x)
        release(y)

    assert not live, f"unclean parity nodes: {sorted(live)}"
    assert compute == uncompute
    assert len(order) == 42
    return gates, {"compute": compute, "uncompute": uncompute,
                   "peak_parity": peak, "toffoli": len(order)}


def fanout_gates(terms, and_base, output_base):
    edges = {
        (i, bit)
        for i, (_, _, mask) in enumerate(terms)
        for bit in range(12)
        if (mask >> bit) & 1
    }
    assert len(edges) == 246
    colours = regularize_and_colour(edges)
    by_colour = defaultdict(list)
    for (i, bit), colour in colours.items():
        by_colour[colour].append(("CX", (and_base + i, output_base + bit),
                                  "fanout", colour))
    assert len(by_colour) == 26
    for colour, gates in by_colour.items():
        supports = [set(wires) for _, wires, _, _ in gates]
        used = set()
        for support in supports:
            assert not (used & support), f"wire conflict in fanout colour {colour}"
            used |= support
    assert sum(map(len, by_colour.values())) == 246
    return by_colour


def asap_schedule(gates, start_layer=0):
    """ASAP list schedule preserving the input gate stream on every wire."""
    last_layer = {}
    scheduled = []
    for index, (kind, wires, phase, colour) in enumerate(gates):
        layer = max((last_layer.get(w, start_layer - 1) + 1 for w in wires),
                    default=start_layer)
        scheduled.append((layer, index, kind, wires, phase, colour))
        for wire in wires:
            last_layer[wire] = layer
    return scheduled, last_layer


def schedule_candidate(terms, order):
    nodes, xo, yo, output_base, and_base = combined_problem(terms)
    pass_a, stats_a = parity_pass(nodes, xo, yo, order, and_base, "compute")
    fanout = fanout_gates(terms, and_base, output_base)
    pass_c, stats_c = parity_pass(nodes, xo, yo, order, and_base, "clear")

    scheduled_a, last_a = asap_schedule(pass_a, 0)
    end_a = max((layer for layer, *_ in scheduled_a), default=-1)

    # Exact edge-colouring is retained as a 26-layer block after pass A.
    fanout_base = end_a + 1
    scheduled_f = []
    for colour in range(26):
        layer_gates = fanout[colour]
        for j, (kind, wires, phase, c) in enumerate(layer_gates):
            scheduled_f.append((fanout_base + colour, len(scheduled_a) + len(scheduled_f),
                                kind, wires, phase, c))
    end_f = fanout_base + 25

    # Cleanup begins only after every fanout edge has consumed the AND values.
    scheduled_c, _ = asap_schedule(pass_c, end_f + 1)
    offset = len(scheduled_a) + len(scheduled_f)
    scheduled_c = [(layer, index + offset, kind, wires, phase, colour)
                   for layer, index, kind, wires, phase, colour in scheduled_c]

    all_scheduled = scheduled_a + scheduled_f + scheduled_c
    by_layer = defaultdict(list)
    for item in all_scheduled:
        by_layer[item[0]].append(item)
    for layer, layer_gates in by_layer.items():
        used = set()
        for _, _, _, wires, _, _ in layer_gates:
            assert not (used & set(wires)), f"wire collision at layer {layer}"
            used.update(wires)

    gate_counts = Counter(item[2] for item in all_scheduled)
    parity_cx = (stats_a["compute"] + stats_a["uncompute"] +
                 stats_c["compute"] + stats_c["uncompute"])
    assert gate_counts["CX"] == parity_cx + 246
    assert gate_counts["CCX"] == 84
    assert len(all_scheduled) == parity_cx + 84 + 246
    assert stats_a["compute"] == stats_a["uncompute"]
    assert stats_c["compute"] == stats_c["uncompute"]
    assert stats_a["toffoli"] == stats_c["toffoli"] == 42

    depth = max(by_layer) + 1 if by_layer else 0
    serial_upper = parity_cx + 84 + 26
    assert depth <= serial_upper
    return {
        "depth": depth,
        "serial_upper": serial_upper,
        "peak_parity": max(stats_a["peak_parity"], stats_c["peak_parity"]),
        "peak_clean_work": max(stats_a["peak_parity"], stats_c["peak_parity"]) + 42,
        "cx": gate_counts["CX"],
        "ccx": gate_counts["CCX"],
        "layers": len(by_layer),
        "fanout_base": fanout_base,
        "fanout_end": end_f,
        "order": tuple(order),
        "layer_sizes": [len(by_layer[k]) for k in sorted(by_layer)],
    }


def audit(name, terms):
    results = [schedule_candidate(terms, order)
               for order in candidate_orders(42)]
    best = min(results, key=lambda r: (r["depth"], r["peak_clean_work"],
                                       r["cx"], r["order"]))
    worst = max(results, key=lambda r: r["depth"])
    print(f"{name}:")
    print(f"  deterministic leaf orders evaluated: {len(results)}")
    print(f"  selected parallel logical depth: {best['depth']}")
    print(f"  conservative serial upper bound: {best['serial_upper']}")
    print(f"  depth reduction: {best['serial_upper'] - best['depth']}")
    print(f"  peak live parity ancillas: {best['peak_parity']}")
    print(f"  peak clean work ancillas incl. 42 AND targets: {best['peak_clean_work']}")
    print(f"  gate totals: {best['cx']} CNOT, {best['ccx']} Toffoli")
    print(f"  maximum depth among tested orders: {worst['depth']}")
    print(f"  fanout block: layers {best['fanout_base']}..{best['fanout_end']} (26 layers)")
    print(f"  layer occupancy: {best['layer_sizes']}")
    print("  checks: all layers wire-disjoint; per-wire order preserved; parity clean.")
    return best


def main():
    raw = gf4_terms()
    T = tuple(tower_data())
    Ti = mat_inverse(T)
    tk = precompose(raw, ymap=Ti, outmap=T)
    kk = precompose(raw, xmap=Ti, ymap=Ti, outmap=T)
    a = audit("MUL_TK_K", tk)
    b = audit("MUL_KK_K", kk)
    assert a["cx"] == 874
    assert b["cx"] == 958
    assert a["ccx"] == b["ccx"] == 84
    print("EXACT_CERTIFICATE: emitted reversible gate streams preserve their")
    print("sequential per-wire order; every parallel layer has disjoint wire support.")
    print("EXACT_CERTIFICATE: the 246 fanout CNOTs occupy the certified optimal 26 layers.")
    print("NUMERIC: ASAP list-schedule depth is a feasible logical schedule,")
    print("not a globally optimal depth or a routed hardware depth.")
    print("OPEN: global gate-order optimization, connectivity/routing, native Majorana")
    print("AND gadget, measurement/feed-forward, QEC, and backend compilation.")


if __name__ == "__main__":
    main()

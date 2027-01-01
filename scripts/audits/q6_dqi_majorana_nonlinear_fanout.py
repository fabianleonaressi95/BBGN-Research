#!/usr/bin/env python3
"""Exact output-fanout and Clifford+T reference cost for the 42 AND leaves.

This audits the *logical* bilinear map after parity extraction. It is not a
Majorana hardware compiler. The Toffoli-to-Clifford+T figures are a standard
gate-set reference, not a native Majorana implementation.
"""
from collections import Counter
from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
)


def audit(name, terms):
    pairs = [(x, y) for x, y, _ in terms]
    outputs = [z for _, _, z in terms]
    assert len(terms) == 42
    assert all(x and y and z for x, y, z in terms)
    assert len(set(x for x, _, _ in terms)) == 42
    assert len(set(y for _, y, _ in terms)) == 42
    assert len(set(pairs)) == 42

    # Each AND is computed once into its own clean target ancilla. Its value
    # is fanned out by CNOT to every output bit selected by the exact mask.
    fanouts = [z.bit_count() for z in outputs]
    output_fanin = Counter(
        bit for z in outputs for bit in range(12) if (z >> bit) & 1
    )
    fanout_cnot = sum(fanouts)
    max_source_fanout = max(fanouts)
    max_output_fanin = max(output_fanin.values(), default=0)

    # Standard exact Toffoli reference decomposition: 7 T gates, T-depth 3.
    # Since all 42 X controls, all 42 Y controls, and all 42 AND targets are
    # pairwise distinct within their banks, the abstract Toffoli layer is
    # disjoint once all parity outputs are simultaneously available.
    t_count = 7 * len(terms)
    t_depth = 3

    print(f"{name}:")
    print(f"  bilinear AND leaves: {len(terms)}")
    print("  distinct X controls: 42; distinct Y controls: 42")
    print("  disjoint abstract Toffoli supports: PASS")
    print("  Toffoli count: 42")
    print(f"  exact Clifford+T reference T-count: {t_count}")
    print(f"  exact Clifford+T reference T-depth (parallel layer): {t_depth}")
    print(f"  AND work ancillas: {len(terms)} clean targets")
    print(f"  output-fanout CNOT count: {fanout_cnot}")
    print(f"  max fanout from one AND result: {max_source_fanout}")
    print(f"  max number of AND terms feeding one output bit: {max_output_fanin}")
    print(f"  output-bit fan-in vector: {[output_fanin[i] for i in range(12)]}")
    return {
        "and": len(terms), "t_count": t_count, "t_depth": t_depth,
        "and_ancillas": len(terms), "fanout_cnot": fanout_cnot,
        "max_source_fanout": max_source_fanout,
        "max_output_fanin": max_output_fanin,
    }


def main():
    raw = gf4_terms()
    tinv = mat_inverse(tuple(tower_data()))
    tk = precompose(raw, ymap=tinv, outmap=tuple(tower_data()))
    kk = precompose(raw, xmap=tinv, ymap=tinv, outmap=tuple(tower_data()))
    a = audit("MUL_TK_K", tk)
    b = audit("MUL_KK_K", kk)
    assert a["and"] == b["and"] == 42
    assert a["t_count"] == b["t_count"] == 294
    print("LIMIT: Clifford+T reference only; not a Majorana-native gadget.")
    print("The parallel T-depth assumes all 84 parity controls are available")
    print("simultaneously. It therefore trades extra parity workspace for depth.")
    print("The 42 AND targets must be uncomputed only after output fanout.")
    print("No routing, measurement, feed-forward, QEC, or hardware depth claimed.")


if __name__ == "__main__":
    main()

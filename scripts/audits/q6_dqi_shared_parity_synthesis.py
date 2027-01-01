#!/usr/bin/env python3
"""Greedy shared-parity synthesis experiment for the public 42-AND DQI multiplier.

This is a resource trade-off study, not a backend circuit replacement. It compares
independent per-term parity preparation with a shared XOR-DAG whose parities are
computed into clean ancillas, consumed by the 42 nonlinear terms, then uncomputed.
"""
from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
    prep_cnot_cost, emit_compute_output_cx,
)


def greedy_linear_dag(forms, n_inputs=12):
    """Return XOR gate count, retained intermediate count, and residual sizes.

    Each output starts as a set of input-signal IDs. Repeatedly create the XOR
    of the pair occurring in the largest number of unfinished outputs.
    """
    residuals = [set(i for i in range(n_inputs) if (f >> i) & 1)
                 for f in forms]
    next_id = n_inputs
    gates = 0
    intermediates = 0
    while True:
        counts = {}
        for residual in residuals:
            items = sorted(residual)
            for i, a in enumerate(items):
                for b in items[i + 1:]:
                    counts[(a, b)] = counts.get((a, b), 0) + 1
        if not counts:
            break
        pair, frequency = max(counts.items(), key=lambda item: (item[1], -item[0][0], -item[0][1]))
        if frequency < 2:
            break
        a, b = pair
        for residual in residuals:
            if a in residual and b in residual:
                residual.remove(a)
                residual.remove(b)
                residual.add(next_id)
        next_id += 1
        gates += 1
        intermediates += 1
    # Finish each requested output from its remaining signals.
    finish = sum(max(0, len(r) - 1) for r in residuals)
    output_ancillas = sum(1 for r in residuals if len(r) > 1)
    return gates + finish, intermediates, output_ancillas, tuple(len(r) for r in residuals)


def analyze(terms):
    xforms = [x for x, _, _ in terms]
    yforms = [y for _, y, _ in terms]
    x_gates, x_intermediate_anc, x_output_anc, x_res = greedy_linear_dag(xforms)
    y_gates, y_intermediate_anc, y_output_anc, y_res = greedy_linear_dag(yforms)
    total_clean_ancillas = (x_intermediate_anc + x_output_anc +
                            y_intermediate_anc + y_output_anc)
    shared_compute = x_gates + y_gates
    shared_roundtrip = 2 * shared_compute
    independent = prep_cnot_cost(terms)
    return {
        "independent_prepare_unprepare_cnot": independent,
        "shared_dag_compute_cnot": shared_compute,
        "shared_dag_compute_uncompute_cnot": shared_roundtrip,
        "shared_dag_intermediate_ancillas": x_intermediate_anc + y_intermediate_anc,
        "shared_dag_output_ancillas": x_output_anc + y_output_anc,
        "shared_dag_total_clean_ancillas": total_clean_ancillas,
        "shared_dag_gross_saving": independent - shared_roundtrip,
        "x_outputs": len(xforms), "y_outputs": len(yforms),
        "x_dag_gates": x_gates, "y_dag_gates": y_gates,
        "x_max_residual": max(x_res), "y_max_residual": max(y_res),
    }


def main():
    raw = gf4_terms()
    T = tuple(tower_data())
    Tinv = mat_inverse(T)
    tk = precompose(raw, ymap=Tinv, outmap=T)
    kk = precompose(raw, xmap=Tinv, ymap=Tinv, outmap=T)
    for name, terms in (("MUL_TK_K", tk), ("MUL_KK_K", kk)):
        result = analyze(terms)
        print(name, result)
        assert result["shared_dag_compute_uncompute_cnot"] >= 0
        assert result["shared_dag_intermediate_ancillas"] >= 0
        assert result["shared_dag_total_clean_ancillas"] >= result["shared_dag_intermediate_ancillas"]
    print("LIMIT: greedy XOR-DAG estimate only; assumes clean reusable ancillas,")
    print("       computes all parity signals before nonlinear layer and uncomputes")
    print("       after. No depth, peak-qubit, routing, backend or verifier claim.")


if __name__ == "__main__":
    main()

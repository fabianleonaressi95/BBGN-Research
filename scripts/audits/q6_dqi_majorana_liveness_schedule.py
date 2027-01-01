#!/usr/bin/env python3
"""Lifetime-aware reversible XOR-DAG scheduling for the Q6-DQI 42-AND map.

This is a logical CNOT/Toffoli/clean-ancilla model. Each XOR node is computed
into a clean ancilla, parity outputs are consumed by fixed AND/Toffoli leaves,
and nodes are uncomputed in reverse dependency order once their last consumer
has finished. Nodes may be recomputed after uncomputation; that cost is counted.
No hardware routing, Majorana parity-measurement gadget, or fault-tolerant
overhead is inferred.
"""
from collections import Counter
import random
from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse, prep_cnot_cost,
)


def build_dag(forms, n_inputs=12):
    """Build the same greedy common-pair DAG, retaining exact output nodes."""
    residuals = [set(i for i in range(n_inputs) if (f >> i) & 1)
                 for f in forms]
    nodes = {}  # node id -> (left signal, right signal)
    next_id = n_inputs
    while True:
        counts = Counter()
        for residual in residuals:
            items = sorted(residual)
            for i, a in enumerate(items):
                for b in items[i + 1:]:
                    counts[(a, b)] += 1
        if not counts:
            break
        pair, frequency = max(counts.items(),
                              key=lambda item: (item[1], -item[0][0], -item[0][1]))
        if frequency < 2:
            break
        a, b = pair
        for residual in residuals:
            if a in residual and b in residual:
                residual.remove(a)
                residual.remove(b)
                residual.add(next_id)
        nodes[next_id] = pair
        next_id += 1

    outputs = []
    for residual in residuals:
        items = sorted(residual)
        assert items
        acc = items[0]
        for signal in items[1:]:
            nodes[next_id] = (acc, signal)
            acc = next_id
            next_id += 1
        outputs.append(acc)
    # Exact GF(2) certificate: every emitted output must equal its source mask.
    signal_masks = {i: 1 << i for i in range(n_inputs)}
    for node, (a, b) in nodes.items():
        signal_masks[node] = signal_masks[a] ^ signal_masks[b]
    assert tuple(signal_masks[o] for o in outputs) == tuple(forms)
    return nodes, tuple(outputs)


def schedule(nodes, outputs_x, outputs_y, order, n_inputs=12):
    """Compute each selected output pair, apply one Toffoli, clean dead nodes."""
    refs0 = Counter()
    for node, (a, b) in nodes.items():
        refs0[a] += 1
        refs0[b] += 1
    for node in outputs_x:
        refs0[node] += 1
    for node in outputs_y:
        refs0[node] += 1

    refs = refs0.copy()
    live = set()
    peak = 0
    compute_cnots = 0
    uncompute_cnots = 0
    toffolis = 0
    recomputations = 0
    computed_once = set()

    def ensure(signal):
        nonlocal peak, compute_cnots, recomputations
        if signal < n_inputs or signal in live:
            return
        a, b = nodes[signal]
        ensure(a)
        ensure(b)
        live.add(signal)
        compute_cnots += 1
        if signal in computed_once:
            recomputations += 1
        computed_once.add(signal)
        peak = max(peak, len(live))

    def release(signal):
        nonlocal uncompute_cnots
        if signal < n_inputs:
            return
        refs[signal] -= 1
        if refs[signal] == 0 and signal in live:
            # Inputs remain live until this node has been uncomputed.
            a, b = nodes[signal]
            live.remove(signal)
            uncompute_cnots += 1
            release(a)
            release(b)

    for idx in order:
        ox, oy = outputs_x[idx], outputs_y[idx]
        ensure(ox)
        ensure(oy)
        toffolis += 1
        release(ox)
        release(oy)

    assert not live, f"unclean ancillas remain: {sorted(live)}"
    assert toffolis == len(outputs_x) == len(outputs_y)
    return {
        "compute_cnot": compute_cnots,
        "uncompute_cnot": uncompute_cnots,
        "parity_cnot_total": compute_cnots + uncompute_cnots,
        "peak_clean_ancillas": peak,
        "toffoli_count": toffolis,
        "recomputed_xor_nodes": recomputations,
    }


def candidate_orders(n, random_trials=4096, seed=20270101):
    """Deterministic baseline orders plus a reproducible random-order search."""
    natural = tuple(range(n))
    reverse = tuple(reversed(natural))
    orders = [natural, reverse]
    for shift in range(1, n):
        orders.append(tuple((i + shift) % n for i in range(n)))
    rng = random.Random(seed + n)
    for _ in range(random_trials):
        order = list(natural)
        rng.shuffle(order)
        orders.append(tuple(order))
    assert all(len(order) == n and set(order) == set(natural)
               for order in orders)
    return orders



def score(result):
    return (
        result["peak_clean_ancillas"],
        result["parity_cnot_total"],
        result["recomputed_xor_nodes"],
    )


def refine_by_pair_swaps(nodes, outputs_x, outputs_y, orders, results,
                         starts=12, max_passes=3):
    """Deterministic best-improvement pair-swap descent from top seed orders."""
    ranked = sorted(zip(results, orders),
                    key=lambda item: (score(item[0]), item[1]))[:starts]
    best_result = min(results, key=score)
    best_order = min(
        (order for result, order in zip(results, orders)
         if score(result) == score(best_result)),
        key=lambda order: order,
    )
    evaluations = 0
    local_optima = 0

    for _, initial in ranked:
        current = tuple(initial)
        current_result = schedule(nodes, outputs_x, outputs_y, current)
        for _ in range(max_passes):
            candidate_order = current
            candidate_result = current_result
            for i in range(len(current) - 1):
                for j in range(i + 1, len(current)):
                    trial = list(current)
                    trial[i], trial[j] = trial[j], trial[i]
                    trial = tuple(trial)
                    trial_result = schedule(nodes, outputs_x, outputs_y, trial)
                    evaluations += 1
                    if (score(trial_result), trial) < (
                            score(candidate_result), candidate_order):
                        candidate_order = trial
                        candidate_result = trial_result
            if score(candidate_result) < score(current_result):
                current = candidate_order
                current_result = candidate_result
            else:
                local_optima += 1
                break
        if (score(current_result), current) < (score(best_result), best_order):
            best_result, best_order = current_result, current

    return best_result, best_order, evaluations, local_optima


def refine_by_insertions(nodes, outputs_x, outputs_y, seed_orders,
                         max_passes=2):
    """Deterministic best-improvement single-leaf relocation descent."""
    best_result = None
    best_order = None
    evaluations = 0
    local_optima = 0
    unique_seeds = sorted(set(tuple(order) for order in seed_orders))

    for initial in unique_seeds:
        current = initial
        current_result = schedule(nodes, outputs_x, outputs_y, current)
        for _ in range(max_passes):
            candidate_order = current
            candidate_result = current_result
            n = len(current)
            for source in range(n):
                for destination in range(n):
                    if source == destination:
                        continue
                    trial = list(current)
                    moved = trial.pop(source)
                    trial.insert(destination, moved)
                    trial = tuple(trial)
                    trial_result = schedule(nodes, outputs_x, outputs_y, trial)
                    evaluations += 1
                    if (score(trial_result), trial) < (
                            score(candidate_result), candidate_order):
                        candidate_order = trial
                        candidate_result = trial_result
            if score(candidate_result) < score(current_result):
                current = candidate_order
                current_result = candidate_result
            else:
                local_optima += 1
                break
        if best_result is None or (
                score(current_result), current) < (score(best_result), best_order):
            best_result, best_order = current_result, current

    assert best_result is not None
    return best_result, best_order, evaluations, local_optima


def refine_by_block_insertions(nodes, outputs_x, outputs_y, seed_orders,
                               block_lengths=(2, 3, 4, 5, 6, 7, 8), max_passes=2):
    """Best-improvement relocation of contiguous blocks of parity leaves."""
    best_result = None
    best_order = None
    evaluations = 0
    local_optima = 0
    unique_seeds = sorted(set(tuple(order) for order in seed_orders))

    for initial in unique_seeds:
        current = initial
        current_result = schedule(nodes, outputs_x, outputs_y, current)
        for _ in range(max_passes):
            candidate_order = current
            candidate_result = current_result
            n = len(current)
            for block_length in block_lengths:
                if block_length < 2 or block_length > n:
                    continue
                for source in range(n - block_length + 1):
                    for destination in range(n - block_length + 1):
                        if destination == source:
                            continue
                        trial = list(current)
                        block = trial[source:source + block_length]
                        del trial[source:source + block_length]
                        trial[destination:destination] = block
                        trial = tuple(trial)
                        trial_result = schedule(
                            nodes, outputs_x, outputs_y, trial)
                        evaluations += 1
                        if (score(trial_result), trial) < (
                                score(candidate_result), candidate_order):
                            candidate_order = trial
                            candidate_result = trial_result
            if score(candidate_result) < score(current_result):
                current = candidate_order
                current_result = candidate_result
            else:
                local_optima += 1
                break
        if best_result is None or (
                score(current_result), current) < (score(best_result), best_order):
            best_result, best_order = current_result, current

    assert best_result is not None
    return best_result, best_order, evaluations, local_optima


def refine_by_perturbation(nodes, outputs_x, outputs_y, incumbent_order,
                           restarts=8, seed=20270109):
    """Deterministic iterated perturbation plus single-leaf insertion descent.

    Each restart perturbs the incumbent by a reproducible number of random
    pair swaps, then runs the existing best-improvement insertion descent.
    This explores distinct attraction basins instead of enlarging contiguous
    block lengths. The incumbent is retained, so the result cannot regress.
    """
    rng = random.Random(seed)
    best_result = schedule(nodes, outputs_x, outputs_y, incumbent_order)
    best_order = tuple(incumbent_order)
    evaluations = 0
    local_optima = 0
    restart_orders = []

    for restart in range(restarts):
        trial = list(best_order)
        swaps = 1 + (restart % 6)
        for _ in range(swaps):
            i, j = rng.sample(range(len(trial)), 2)
            trial[i], trial[j] = trial[j], trial[i]
        restart_orders.append(tuple(trial))

    for initial in restart_orders:
        result, order, count, optima = refine_by_insertions(
            nodes, outputs_x, outputs_y, [initial], max_passes=2)
        evaluations += count
        local_optima += optima
        if (score(result), order) < (score(best_result), best_order):
            best_result, best_order = result, order

    return best_result, best_order, evaluations, local_optima


def analyze(name, terms):
    xforms = [x for x, _, _ in terms]
    yforms = [y for _, y, _ in terms]
    xnodes, xoutputs = build_dag(xforms)
    ynodes, youtputs = build_dag(yforms)
    nodes = dict(xnodes)
    offset = max(nodes, default=11) + 1
    ymap = {old: old + offset for old in ynodes}
    for old, (a, b) in ynodes.items():
        nodes[ymap[old]] = (ymap.get(a, a), ymap.get(b, b))
    youtputs = tuple(ymap.get(v, v) for v in youtputs)

    results = []
    orders = candidate_orders(len(terms))
    for order in orders:
        results.append(schedule(nodes, xoutputs, youtputs, order))
    best = min(results, key=score)
    best, best_order, swap_evaluations, swap_local_optima = refine_by_pair_swaps(
        nodes, xoutputs, youtputs, orders, results)
    pair_swap_best = best
    pair_swap_order = best_order
    insertion_seeds = [pair_swap_order]
    insertion_seeds.extend(order for _, order in sorted(
        zip(results, orders), key=lambda item: (score(item[0]), item[1]))[:12])
    best, best_order, insertion_evaluations, insertion_local_optima = (
        refine_by_insertions(nodes, xoutputs, youtputs, insertion_seeds))
    insertion_best = best
    block_seeds = [best_order]
    block_seeds.extend(order for _, order in sorted(
        zip(results, orders), key=lambda item: (score(item[0]), item[1]))[:3])
    best, best_order, block_evaluations, block_local_optima = (
        refine_by_block_insertions(nodes, xoutputs, youtputs, block_seeds))
    perturbation_best, perturbation_order, perturbation_evaluations, perturbation_local_optima = (
        refine_by_perturbation(nodes, xoutputs, youtputs, best_order))
    assert score(perturbation_best) <= score(best)
    best, best_order = perturbation_best, perturbation_order
    assert score(best) <= score(insertion_best)
    assert score(best) <= score(pair_swap_best)
    assert score(best) <= min(score(result) for result in results)
    worst = max(results, key=lambda r: (
        r["peak_clean_ancillas"], r["parity_cnot_total"]))
    independent = prep_cnot_cost(terms)
    full_shared_compute = len(nodes)
    full_shared_roundtrip = 2 * full_shared_compute
    print(f"{name}:")
    print(f"  AND/Toffoli leaves: {len(terms)} (fixed)")
    print(f"  independent prepare+unprepare CNOT estimate: {independent}")
    print(f"  all-at-once shared DAG CNOT estimate: {full_shared_roundtrip}")
    print(f"  best after pair-swap refinement: {pair_swap_best}")
    print(f"  best after insertion refinement: {insertion_best}")
    print(f"  refined order: {best_order}")
    print(f"  pair-swap schedule evaluations: {swap_evaluations}")
    print(f"  starts reaching a pair-swap local optimum: {swap_local_optima}")
    print(f"  insertion schedule evaluations: {insertion_evaluations}")
    print(f"  insertion starts reaching a local optimum: {insertion_local_optima}")
    print(f"  best after block-insertion refinement: {best}")
    print(f"  block-insertion schedule evaluations: {block_evaluations}")
    print(f"  block-insertion starts reaching a local optimum: {block_local_optima}")
    print(f"  best after perturbation + insertion refinement: {best}")
    print(f"  perturbation insertion evaluations: {perturbation_evaluations}")
    print(f"  perturbation starts reaching a local optimum: {perturbation_local_optima}")
    print(f"  best before refinement: {min(results, key=score)}")
    print(f"  worst tested random/structured order: {worst}")
    print(f"  tested deterministic + seeded random orders: {len(results)}")
    print("  random-order search: 4096 permutations; seed=20270101 + term_count")
    print("  baseline clean parity ancillas: 0 (in-place parity accumulation model)")
    print("  shared-DAG peak clean ancillas: "
          f"{best['peak_clean_ancillas']} (best tested order)")
    print("  nonlinear Toffoli count: 42, unchanged")
    return best


def main():
    raw = gf4_terms()
    Tinv = mat_inverse(tuple(tower_data()))
    tk = precompose(raw, ymap=Tinv)
    kk = precompose(raw, xmap=Tinv, ymap=Tinv)
    a = analyze("MUL_TK_K", tk)
    b = analyze("MUL_KK_K", kk)
    assert a["toffoli_count"] == b["toffoli_count"] == 42
    print("LIMIT: logical reversible XOR/Toffoli schedule only; no physical")
    print("Majorana measurement, non-Clifford implementation, routing,")
    print("fault-tolerant qubits, or compiled depth claim.")


if __name__ == "__main__":
    main()

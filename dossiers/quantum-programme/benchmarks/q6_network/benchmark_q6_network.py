#!/usr/bin/env python3
"""Reproducible 64-node Q6/ring/grid/random-regular network pilot.
Requires Python 3.10+, networkx>=3.0, numpy>=1.24.
This is an abstract single-flow simulation, not a physical network model.
"""
import argparse, json, math, statistics
from pathlib import Path
from collections import deque
import networkx as nx
import numpy as np

N, SEED = 64, 20270101

def fixed_graphs():
    q0 = nx.hypercube_graph(6)
    q = nx.relabel_nodes(q0, {v: sum(int(bit) << i for i, bit in enumerate(v))
                              for v in q0.nodes()}, copy=True)
    ring = nx.cycle_graph(N)
    grid = nx.convert_node_labels_to_integers(
        nx.grid_2d_graph(8, 8), ordering="sorted")
    return {"Q6_hypercube": q, "ring_C64": ring, "grid_8x8": grid}

def stable_shortest_path(g, source, target):
    queue, previous = deque([source]), {source: None}
    while queue:
        u = queue.popleft()
        if u == target:
            break
        for v in sorted(g.neighbors(u), key=str):
            if v not in previous:
                previous[v] = u
                queue.append(v)
    if target not in previous:
        raise ValueError("Graph is disconnected")
    path, node = [], target
    while node is not None:
        path.append(node)
        node = previous[node]
    return path[::-1]

def graph_metrics(g):
    distances = dict(nx.all_pairs_shortest_path_length(g))
    pair_distances = [distances[u][v] for u in g for v in g if u < v]
    degrees = [d for _, d in g.degree()]
    return {
        "nodes": g.number_of_nodes(), "edges": g.number_of_edges(),
        "degree_min": min(degrees), "degree_max": max(degrees),
        "average_degree": 2*g.number_of_edges()/g.number_of_nodes(),
        "diameter": nx.diameter(g),
        "average_shortest_path": statistics.mean(pair_distances),
        "edge_connectivity": nx.edge_connectivity(g)
    }

def simulate_path(path, rng, trials, horizon, p_link=.35, p_swap=.90,
                  f_link=.95, memory_T=40.0, max_age=20, target_fidelity=.80):
    hops = len(path)-1
    if hops == 0:
        return {"success_rate": 1.0, "target_fidelity_success_rate": 1.0,
                "mean_rounds_conditional_success": 0.0,
                "mean_fidelity_conditional_success": 1.0}
    successes = target = 0
    completion_rounds, fidelities = [], []
    w0 = (4*f_link-1)/3
    for _ in range(trials):
        ages = [None]*hops
        for tick in range(1, horizon+1):
            for i in range(hops):
                if ages[i] is not None:
                    ages[i] += 1
                    if ages[i] > max_age:
                        ages[i] = None
                if ages[i] is None and rng.random() < p_link:
                    ages[i] = 0
            if all(age is not None for age in ages):
                if rng.random() < p_swap**(hops-1):
                    werner = math.prod(w0*math.exp(-age/memory_T) for age in ages)
                    fidelity = (1+3*werner)/4
                    successes += 1
                    completion_rounds.append(tick)
                    fidelities.append(fidelity)
                    if fidelity >= target_fidelity:
                        target += 1
                    break
                ages = [None]*hops
    return {
        "success_rate": successes/trials,
        "target_fidelity_success_rate": target/trials,
        "mean_rounds_conditional_success":
            statistics.mean(completion_rounds) if completion_rounds else None,
        "mean_fidelity_conditional_success":
            statistics.mean(fidelities) if fidelities else None
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=100)
    parser.add_argument("--pairs", type=int, default=128)
    parser.add_argument("--horizon", type=int, default=500)
    parser.add_argument("--out", default="pilot_results.json")
    args = parser.parse_args()
    pair_rng = np.random.default_rng(SEED)
    pairs = [tuple(map(int, p)) for p in pair_rng.choice(N, size=(args.pairs, 2), replace=True)
             if p[0] != p[1]]
    result = {
        "metadata": {
            "seed": SEED, "nodes": N, "sampled_ordered_pairs": len(pairs),
            "model": "independent single-flow shortest-path; Bernoulli heralded links; finite memory; Werner-parameter decoherence; probabilistic swaps; no contention or purification",
            "parameters": {"p_link": .35, "p_swap": .90,
                "initial_link_fidelity": .95, "memory_T_rounds": 40.0,
                "max_memory_age_rounds": 20, "target_fidelity": .80},
            "warning": "Abstract simulation only; no physical calibration, multi-flow contention, purification, adversary model, or security claim."
        },
        "topologies": {}
    }
    graph_list = list(fixed_graphs().items()) + [
        (f"random_6_regular_seed_{k}", nx.random_regular_graph(6, N, seed=SEED+k))
        for k in range(10)]
    for name, graph in graph_list:
        metrics = graph_metrics(graph)
        rng = np.random.default_rng(SEED + sum(map(ord, name)))
        rows = []
        for source, target in pairs:
            path = stable_shortest_path(graph, source, target)
            sim = simulate_path(path, rng, args.trials, args.horizon)
            rows.append({"source": source, "target": target,
                         "hops": len(path)-1, **sim})
        def mean(key):
            values = [row[key] for row in rows if row[key] is not None]
            return statistics.mean(values) if values else None
        metrics["routing_sample"] = {
            "pairs": len(rows), "mean_hops": mean("hops"),
            "max_hops_sample": max(row["hops"] for row in rows)}
        metrics["entanglement_simulation"] = {
            "mean_success_probability": mean("success_rate"),
            "mean_probability_success_at_F_ge_0.80": mean("target_fidelity_success_rate"),
            "mean_rounds_conditional_success": mean("mean_rounds_conditional_success"),
            "mean_fidelity_conditional_success": mean("mean_fidelity_conditional_success"),
            "trials_per_pair": args.trials, "horizon_rounds": args.horizon}
        result["topologies"][name] = metrics
    random_graphs = [v for k, v in result["topologies"].items()
                     if k.startswith("random_6_regular_seed_")]
    summary = {"seed_count": len(random_graphs), "seed_range": [0, 9]}
    for key in ["average_shortest_path", "diameter", "edge_connectivity"]:
        vals = [g[key] for g in random_graphs]
        summary[key+"_mean"], summary[key+"_min"], summary[key+"_max"] = (
            statistics.mean(vals), min(vals), max(vals))
    for key in ["mean_hops", "mean_success_probability",
                "mean_probability_success_at_F_ge_0.80",
                "mean_rounds_conditional_success", "mean_fidelity_conditional_success"]:
        section = "routing_sample" if key == "mean_hops" else "entanglement_simulation"
        vals = [g[section][key] for g in random_graphs]
        summary[key+"_mean"], summary[key+"_min"], summary[key+"_max"] = (
            statistics.mean(vals), min(vals), max(vals))
    result["random_6_regular_across_seeds"] = summary
    Path(args.out).write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps(result, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()

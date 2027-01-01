#!/usr/bin/env python3
"""Concurrent multipath entanglement distribution on Q6 vs random 6-regular graphs.

A request asks for D independent end-to-end Bell pairs (ebits).  The request's
ebits are split across up to k pairwise edge-disjoint paths and all path jobs
are scheduled concurrently.  Bell pairs are NOT coherently combined across
paths.  Shared repeater memory and per-edge attempt capacity are enforced.

This is an abstract NUMERIC simulator, not a physical-network prediction.
"""
import argparse
import json
import statistics
from collections import defaultdict

import networkx as nx
import numpy as np

N = 64
P_LINK = 0.35
P_SWAP = 0.90
W0 = 0.90
COHERENCE = 40.0
CUTOFF = 20
F_MIN = 0.80
MEMORY_PER_NODE = 6


def q6_graph():
    g = nx.Graph()
    g.add_nodes_from(range(N))
    for x in range(N):
        for bit in range(6):
            y = x ^ (1 << bit)
            if x < y:
                g.add_edge(x, y)
    return g


def make_graphs(seed, random_graphs):
    out = {"Q6": q6_graph()}
    for i in range(random_graphs):
        out[f"Random_6reg_{i:02d}"] = nx.random_regular_graph(6, N, seed=seed + i)
    return out


def edge_key(u, v):
    return (u, v) if u < v else (v, u)


def edge_disjoint_candidates(g, source, target, k):
    """Greedily choose a shortest first path, then edge-disjoint alternatives.

    For k=1 this is exactly an ordinary unweighted shortest-path baseline.
    For k>1, subsequent paths are found after removing all previously selected
    path edges. This is deterministic and feasible, but not a globally optimal
    min-cost or multi-commodity path allocation.
    """
    if k <= 0:
        return []
    try:
        first = list(nx.shortest_path(g, source, target))
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return []
    selected = [first]
    residual = g.copy()
    residual.remove_edges_from(zip(first, first[1:]))

    while len(selected) < k:
        try:
            alternatives = [list(p) for p in nx.edge_disjoint_paths(residual, source, target)]
        except (nx.NetworkXError, nx.NetworkXNoPath, nx.NodeNotFound):
            break
        if not alternatives:
            break
        alternatives.sort(key=lambda p: (len(p), tuple(p)))
        path = alternatives[0]
        selected.append(path)
        residual.remove_edges_from(zip(path, path[1:]))
    return selected


def allocate_request(g, source, target, demand, k):
    """Split integer ebit demand as evenly as possible across k paths."""
    paths = edge_disjoint_candidates(g, source, target, min(k, demand))
    if not paths:
        return []
    # Defensive invariant: no physical edge may occur in two allocated paths.
    edge_sets = [{edge_key(u, v) for u, v in zip(path, path[1:])} for path in paths]
    for i, left in enumerate(edge_sets):
        for right in edge_sets[i + 1:]:
            if left & right:
                raise RuntimeError("path allocator returned non-edge-disjoint paths")
    if any(not g.has_edge(u, v) for path in paths for u, v in zip(path, path[1:])):
        raise RuntimeError("path allocator returned a non-edge of the graph")
    base, rem = divmod(demand, len(paths))
    return [(path, base + (i < rem)) for i, path in enumerate(paths)
            if base + (i < rem) > 0]


def build_jobs(g, pairs, demand, k):
    jobs = []
    route_records = []
    for rid, (source, target) in enumerate(pairs):
        allocations = allocate_request(g, source, target, demand, k)
        allocated = sum(count for _, count in allocations)
        route_records.append({
            "request": rid, "source": source, "target": target,
            "demand_ebits": demand, "allocated_ebits": allocated,
            "paths": [{"nodes": path, "ebits": count} for path, count in allocations],
        })
        for path, count in allocations:
            for ebit_index in range(count):
                jobs.append({
                    "request": rid, "path": path, "ebit_index": ebit_index,
                    "links": {}, "done": False, "delivered_slot": None,
                    "fidelity": None, "attempts": 0, "swap_attempts": 0,
                })
    return jobs, route_records


def release_job(job, occupancy):
    for u, v in job["links"]:
        occupancy[u] -= 1
        occupancy[v] -= 1
    job["links"] = {}


def simulate(g, pairs, demand, k, rng, horizon):
    jobs, routes = build_jobs(g, pairs, demand, k)
    occupancy = [0] * N
    max_occupancy = 0
    edge_attempts = 0
    swap_attempts = 0
    edge_successes = 0

    for slot in range(horizon):
        edge_used = set()
        for ji in rng.permutation(len(jobs)):
            job = jobs[int(ji)]
            if job["done"]:
                continue
            path = job["path"]
            links = job["links"]

            # Discard the whole partial chain if any stored link exceeds cutoff.
            if links and max(slot - t for t in links.values()) > CUTOFF:
                release_job(job, occupancy)
                links = job["links"]

            # One elementary-link attempt per job per slot; one attempt per
            # physical edge per slot across the entire network.
            for u, v in zip(path, path[1:]):
                e = edge_key(u, v)
                if e in links or e in edge_used:
                    continue
                if occupancy[u] >= MEMORY_PER_NODE or occupancy[v] >= MEMORY_PER_NODE:
                    continue
                edge_used.add(e)
                edge_attempts += 1
                job["attempts"] += 1
                if rng.random() < P_LINK:
                    links[e] = slot
                    occupancy[u] += 1
                    occupancy[v] += 1
                    edge_successes += 1
                    max_occupancy = max(max_occupancy, max(occupancy))
                break

            if len(links) == len(path) - 1:
                internal = max(0, len(path) - 2)
                swap_attempts += internal
                job["swap_attempts"] += internal
                swap_ok = rng.random() < (P_SWAP ** internal)
                ages = [slot - t for t in links.values()]
                werner = (W0 ** len(links)) * np.exp(-sum(ages) / COHERENCE)
                fidelity = (1.0 + 3.0 * werner) / 4.0
                if swap_ok and fidelity >= F_MIN:
                    job["done"] = True
                    job["delivered_slot"] = slot + 1
                    job["fidelity"] = float(fidelity)
                # Successful and failed end-to-end attempts both consume and
                # release the elementary pairs; failed jobs may retry.
                release_job(job, occupancy)

            max_occupancy = max(max_occupancy, max(occupancy))

    by_request = defaultdict(list)
    for job in jobs:
        by_request[job["request"]].append(job)
    request_rows = []
    for rid, row in by_request.items():
        delivered = [j for j in row if j["done"]]
        request_rows.append({
            "request": rid,
            "demand_ebits": demand,
            "delivered_ebits": len(delivered),
            "complete": len(delivered) == demand,
            "completion_slot": max((j["delivered_slot"] for j in delivered), default=None)
                if len(delivered) == demand else None,
        })

    delivered_ebits = sum(r["delivered_ebits"] for r in request_rows)
    requested_ebits = len(pairs) * demand
    complete_requests = sum(r["complete"] for r in request_rows)
    delivered_jobs = [j for j in jobs if j["done"]]
    return {
        "requested_ebits": requested_ebits,
        "delivered_ebits": delivered_ebits,
        "ebit_delivery_fraction": delivered_ebits / requested_ebits if requested_ebits else 0.0,
        "complete_requests": complete_requests,
        "request_completion_fraction": complete_requests / len(pairs) if pairs else 0.0,
        "mean_ebit_latency_slots": float(np.mean([j["delivered_slot"] for j in delivered_jobs]))
            if delivered_jobs else None,
        "mean_delivered_fidelity": float(np.mean([j["fidelity"] for j in delivered_jobs]))
            if delivered_jobs else None,
        "max_node_memory_used": max_occupancy,
        "elementary_attempts": edge_attempts,
        "successful_elementary_links": edge_successes,
        "swap_attempts": swap_attempts,
        "mean_paths_per_request": float(np.mean([len(r["paths"]) for r in routes])) if routes else 0.0,
        "mean_path_hops": float(np.mean([
            len(p["nodes"]) - 1 for r in routes for p in r["paths"]
        ])) if any(r["paths"] for r in routes) else None,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repetitions", type=int, default=10)
    ap.add_argument("--horizon", type=int, default=250)
    ap.add_argument("--flows", type=int, nargs="+", default=[8, 16, 32])
    ap.add_argument("--demand-ebits", type=int, default=4)
    ap.add_argument("--k-paths", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--random-graphs", type=int, default=5)
    ap.add_argument("--seed", type=int, default=20270104)
    ap.add_argument("--out", default="concurrent_multipath_results.json")
    args = ap.parse_args()
    if args.demand_ebits < 1 or any(k < 1 for k in args.k_paths):
        ap.error("demand-ebits and every k-paths value must be positive")

    graphs = make_graphs(args.seed, args.random_graphs)
    runs = []
    for gi, (name, graph) in enumerate(graphs.items()):
        for nf in args.flows:
            for rep in range(args.repetitions):
                traffic_rng = np.random.default_rng(args.seed + gi * 100000 + nf * 1000 + rep)
                pairs = []
                for _ in range(nf):
                    s, t = traffic_rng.choice(np.arange(N), 2, replace=False)
                    pairs.append((int(s), int(t)))
                for k in args.k_paths:
                    sim_rng = np.random.default_rng(
                        args.seed + gi * 400000 + nf * 4000 + rep * 100 + k
                    )
                    row = simulate(graph, pairs, args.demand_ebits, k, sim_rng, args.horizon)
                    row.update(topology=name, flows=nf, replicate=rep, k_paths=k,
                               demand_ebits=args.demand_ebits, edges=graph.number_of_edges())
                    runs.append(row)

    summary = []
    keys = ["ebit_delivery_fraction", "request_completion_fraction",
            "mean_ebit_latency_slots", "mean_delivered_fidelity",
            "max_node_memory_used", "elementary_attempts",
            "successful_elementary_links", "swap_attempts", "mean_paths_per_request",
            "mean_path_hops"]
    for name, graph in graphs.items():
        for nf in args.flows:
            for k in args.k_paths:
                group = [r for r in runs if r["topology"] == name
                         and r["flows"] == nf and r["k_paths"] == k]
                item = {"topology": name, "flows": nf, "k_paths": k,
                        "demand_ebits": args.demand_ebits, "replicates": len(group),
                        "edges": graph.number_of_edges()}
                for key in keys:
                    vals = [r[key] for r in group if r[key] is not None]
                    item[key + "_mean"] = statistics.mean(vals) if vals else None
                    item[key + "_sd"] = statistics.stdev(vals) if len(vals) > 1 else 0.0
                summary.append(item)

    metadata = {
        "model": "concurrent edge-disjoint path allocation; each path carries independent Bell-pair jobs",
        "nodes": N, "memory_per_node": MEMORY_PER_NODE, "per_edge_attempt_capacity_per_slot": 1,
        "p_link": P_LINK, "p_swap_per_internal_repeater": P_SWAP,
        "initial_werner_parameter": W0, "coherence_slots": COHERENCE,
        "cutoff_slots": CUTOFF, "fidelity_threshold": F_MIN, "horizon_slots": args.horizon,
        "repetitions": args.repetitions, "flow_counts": args.flows,
        "demand_ebits_per_request": args.demand_ebits, "k_paths": args.k_paths,
        "random_regular_instances": args.random_graphs, "seed": args.seed,
        "path_semantics": "integer ebit demand split across pairwise edge-disjoint paths; paths run concurrently; Bell pairs are not coherently merged",
        "limitations": [
            "centralized offline route allocation; no online arrivals or rerouting",
            "edge-disjoint paths may share intermediate nodes; shared memory limits are enforced",
            "one elementary-link attempt per active ebit job per slot and per physical edge per slot",
            "simplified Werner fidelity, swapping and memory-decay model",
            "no purification, QEC, distance-dependent loss, calibrated hardware, control-plane cost or adversary model",
            "candidate paths are selected by shortest-first ordering, not a globally optimal multi-commodity solver"
        ]
    }
    out = {"metadata": metadata, "summary": summary, "runs": runs}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(json.dumps({"metadata": metadata, "summary": summary}, indent=2))


if __name__ == "__main__":
    main()

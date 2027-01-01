# Concurrent multipath entanglement pilot

## Purpose

This is the next experiment after the route-diversity pilot. The earlier
`multipath_least_load` and `multipath_stochastic` policies selected one
candidate route per request. They were not concurrent multipath allocation.

The new simulator gives each request an integer demand of independent
end-to-end Bell pairs (ebits), splits that demand across up to `k`
pairwise edge-disjoint paths, and schedules the path-level ebit jobs in the
same time horizon. It does **not** coherently combine Bell pairs from
different paths.

## Reproduction

From this directory:

```bash
python -m pip install -r requirements.txt
python benchmark_q6_concurrent_multipath.py --repetitions 10 --horizon 250 --flows 8 16 32 --demand-ebits 4 --k-paths 1 2 3 --random-graphs 5 --out concurrent_multipath_results.json
```

Seed: `20270104`. The output contains replicate-level runs and grouped
means/standard deviations. Q6 and each random 6-regular graph have 64 nodes
and 192 edges. The random family uses five graph instances.

## Protocol semantics

For each source-destination request with demand `D`, the allocator first selects an ordinary shortest path. For `k=1`, this is exactly the shortest-path baseline. For `k>1`, it removes the selected path's edges and greedily finds further edge-disjoint alternatives in the residual graph, shortest first. It then distributes the `D` independent ebit jobs as evenly as possible across the selected paths. This greedy procedure is feasible but is not a globally optimal multi-commodity or min-cost allocation.
The path jobs are active concurrently. Paths may share intermediate nodes;
their memory use is jointly constrained by the finite node memory.

Each ebit job independently generates the elementary links along its selected
path, attempts swapping after the chain is complete, checks end-to-end
fidelity, and releases its elementary-link memories after success or failure.
A failed attempt can retry until the horizon. Per physical edge, at most one
elementary-link generation attempt is allowed per slot across all jobs.
Each node has a shared finite memory budget.

This is a resource-allocation model for multiple independent Bell pairs. It is
not a protocol that splits one Bell pair into fractional pieces, nor does it
claim that several paths are automatically better.

## Fixed model parameters

- 64 nodes; Q6 and random 6-regular topologies (192 edges each).
- 6 memory slots per node; one attempt per physical edge per slot.
- Link-generation probability 0.35; initial Werner parameter 0.90.
- Swapping success 0.90 per internal repeater.
- Coherence parameter 40 slots; discard cutoff 20 slots.
- Minimum accepted end-to-end fidelity 0.80; horizon 250 slots.
- 8, 16, and 32 simultaneous requests; default demand 4 ebits/request.
- (k=1,2,3) candidate paths; 10 traffic repetitions per graph/load.

## Metrics

The JSON reports ebit delivery fraction, fully completed request fraction,
mean ebit latency, delivered fidelity, peak node-memory occupancy, elementary
attempts, successful elementary links, swap attempts, mean paths/request,
and mean path length. These distinguish partial service from full request
completion and expose resource consumption.

## Interpretation and acceptance gates

Evidence status is **OPEN until the script has been executed and its output
independently checked**. The source has not yet been run in this environment.
Do not quote performance numbers before the generated JSON exists.

Before treating results as a comparison:
1. run the exact reproduction command;
2. verify every allocated path is valid and pairwise edge-disjoint within its request; verify `k=1` equals ordinary shortest-path routing;
3. verify per-node memory never exceeds six and per-edge attempts never exceed one per slot;
4. check that delivered ebits never exceed requested ebits and all delivered fidelities meet 0.80;
5. report per-instance random-graph results as well as family aggregates;
6. add held-out graph and traffic seeds before tuning or claiming a topology effect.

## Evidence boundary

This is **NUMERIC / exploratory** when run successfully. It is not a physical
network prediction, a capacity theorem, a QKD rate, or a security proof.


**Path-selection caveat:** the first path is the exact unweighted shortest path. Additional paths are selected greedily after removing already used edges. This guarantees edge-disjointness but can miss a better joint path set; results must be interpreted as a heuristic allocation, not an optimal multipath solution.

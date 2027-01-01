# Q6 network benchmark pilot

Run:

```bash
python -m pip install -r requirements.txt
python benchmark_q6_network.py --trials 100 --pairs 128 --horizon 500 --out pilot_results.json
```

The checked-in `pilot_results.json` is the output of this exact command configuration.

- 64 nodes per graph.
- Q6 and ten random 6-regular instances have 192 edges each.
- Ring and open 8x8 grid are native sparse baselines (64 and 112 edges).
- 128 sampled ordered source-destination pairs; 100 trials per pair.
- The model includes probabilistic link generation, finite memory, exponential Werner-parameter decay, and probabilistic swapping.

This is an exploratory independent single-flow simulation. It does not include shared-memory contention, simultaneous flows, purification, physical link distances, hardware calibration, or cryptographic security. The result is not a network capacity theorem or a QKD result.


## Multi-flow contention pilot

A second slotted toy simulation is available in [benchmark_q6_multiflow.py](benchmark_q6_multiflow.py), with grouped results in [multiflow_summary.json](multiflow_summary.json). It tests 8/16/32 simultaneous requests, shared per-node memory (6 slots), link contention, finite coherence and a fidelity threshold. Reproduce with:

```bash
python benchmark_q6_multiflow.py --repetitions 10 --horizon 250 --flows 8 16 32 --random-graphs 5 --out multiflow_results.json
```

This is still an abstract model: fixed shortest paths, no traffic arrivals/queues, no adaptive or multipath routing, and no hardware calibration. The random 6-regular family again exceeds Q6 in mean delivered-flow fraction at all tested loads. See [the full methods and interpretation](MULTIFLOW_BENCHMARK.md).


## Routing-policy comparison

See [benchmark_q6_routing_policies.py](benchmark_q6_routing_policies.py) and [ROUTING_POLICIES_BENCHMARK.md](ROUTING_POLICIES_BENCHMARK.md) for shortest-path, Q6 coordinate-order, load-aware, and route-diversity candidate selection policies under the same multi-flow finite-memory model. Aggregate machine-readable results are in [routing_policies_results.json](routing_policies_results.json); rerunning the script regenerates the per-replicate records. The multipath heuristics select one path from up to three edge-disjoint candidates; they do not split a single entanglement request across parallel paths.

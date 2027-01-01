# Multi-flow Q6 entanglement benchmark — first contention pilot

This is a second, deliberately simplified experiment following the independent single-flow pilot.

## Reproduction

```bash
python -m pip install -r requirements.txt
python benchmark_q6_multiflow.py --repetitions 10 --horizon 250 --flows 8 16 32 --random-graphs 5 --out multiflow_results.json
```

The checked-in summary was generated with seed `20270102`. The script writes per-replicate runs as well as grouped summaries.

## Model

- 64 nodes; Q6 and five random 6-regular instances each have 192 edges.
- Ring C64 and open 8x8 grid are sparse reference topologies.
- 8, 16, or 32 simultaneous one-shot source-destination requests; 10 independent traffic replicates per graph and load.
- Fixed shortest paths; all requests start at slot 0.
- Per-node memory capacity: 6 stored elementary-pair endpoints.
- One missing elementary-link attempt per request per slot, and at most one attempt per physical edge per slot; link success probability 0.35.
- Initial elementary Werner parameter 0.90; swapping success 0.90 per internal repeater; coherence parameter 40 slots; discard partial chains after age 20 slots.
- End-to-end fidelity threshold 0.80; horizon 250 slots.
- Memory occupancy is shared across flows. Completed or failed swap attempts consume their stored elementary pairs.

This is a toy slotted contention model, not a physical repeater simulation. It omits arrivals/queues, route adaptation, edge-disjoint multipath, purification, QEC, physical distance and channel loss, hardware-specific memory/BSM models, control-plane latency, and security.

## Results: mean fraction of requested flows delivered with F >= 0.80

| Topology | 8 flows | 16 flows | 32 flows |
|---|---:|---:|---:|
| Q6 | 0.400 | 0.413 | 0.306 |
| Ring C64 | 0.063 | 0.050 | 0.066 |
| Grid 8x8 | 0.113 | 0.169 | 0.144 |
| Random 6-regular family mean (5 instances) | 0.473 | 0.460 | 0.498 |

Random 6-regular instance ranges:
- 8 flows: 0.425–0.513
- 16 flows: 0.394–0.500
- 32 flows: 0.469–0.538

Q6's mean maximum node-memory occupancy was 3.7, 5.4, and 6.0 (of 6) for 8, 16, and 32 flows respectively. Thus the 32-flow Q6 cases reached the imposed memory ceiling. Random-regular instances typically had lower peak occupancy at light load, though some saturated at 32 flows.

## Interpretation

1. Q6 beats the sparse ring and grid in this specified model.
2. The random 6-regular family has a higher mean delivered-flow fraction than Q6 at all three tested loads, under the same 64-node/192-edge budget.
3. Q6 shows a load-related decline at 32 flows, consistent with the imposed finite-memory bottleneck; this is a model observation, not a universal hardware law.
4. The present comparison uses fixed shortest paths only. It does not yet test coordinate-ordered routing, load-aware routing, edge-disjoint multipath, or route reconfiguration. No topology-superiority claim is warranted.

## Evidence status

**NUMERIC — exploratory simulation.** The values are reproducible outputs of the stated toy model and finite seed set. They are not a physical network throughput estimate, capacity theorem, QKD rate, or security proof.

## Literature context

This multi-flow framing follows established quantum-network work on simultaneous entanglement flows and finite-memory routing:
- Pant et al., *Routing entanglement in the quantum internet* (2019), [npj Quantum Information](https://www.nature.com/articles/s41534-019-0139-x).
- *Effective routing design for remote entanglement generation on quantum networks* (2020), [npj Quantum Information](https://www.nature.com/articles/s41534-020-00344-4).
- Halder, Matus & Fettweis, *On the Concurrent Multipath Entanglement Distribution in Quantum Networks* (IEEE GLOBECOM 2024), [paper PDF](https://www.vodafone-chair.org/pbls/joy-halder/On_the_Concurrent_Multipath_Entanglement_Distribution_in_Quantum_Networks.pdf).

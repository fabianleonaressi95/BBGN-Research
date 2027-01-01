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

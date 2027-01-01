# DQI and Q6 Quantum Programme — dossier index

This folder separates three related but logically independent research tracks.

| Dossier | Subject | Primary question | Current status |
|---|---|---|---|
| [QP-01](QP-01_DQI_VERIFIED_CIRCUIT_COMPILATION.md) | DQI verified circuit compilation | Can resources be reduced while preserving the exact circuit semantics and all official verifier conditions? | Candidate with 892 qubits has a reported value error on salt `s1`; not accepted. |
| [QP-02](QP-02_Q6_HYPERCUBE_QUANTUM_NETWORK.md) | Q6 hypercube quantum network | What network primitives and routing properties follow from the six-dimensional hypercube, and which require hardware/noise models? | Graph baseline plus exploratory 64-node routing/entanglement pilot; random 6-regular is stronger in the matched-edge pilot. |
| [QP-03](QP-03_Q6_GEOMETRIC_QKD_RESEARCH.md) | Q6-inspired QKD research | Can a Q6 geometry organize a QKD protocol without weakening a composable security proof? | Exploratory programme only; no Q6-QKD protocol or security proof is claimed. |

## Separation rule

- DQI compilation optimizes a circuit representation and must preserve its specified input-output behaviour, phase semantics, and official verification requirements.
- A quantum network distributes quantum states or entanglement over physical links. Graph-theoretic routing results do not by themselves establish fidelity, rate, or fault tolerance.
- QKD establishes a secret key under an explicit adversarial model and a composable security proof. Neither a hypercube topology nor a successful circuit-verification run proves QKD security.

A result in one track may motivate an experiment in another, but it cannot be transferred as evidence without a separate derivation and verification.

## Evidence labels

Use the repository-wide labels: **PROVED**, **EXACT_CERTIFICATE**, **NUMERIC**, **CONDITIONAL**, and **OPEN**. A CI pass certifies only the tests actually run. It is not automatically a proof of a physical or cryptographic claim.

## Related active work

- [PR #109 — DQI exact pole carry predicates](https://github.com/fabianleonaressi95/BBGN-Research/pull/109)
- [PR #110 — Q6 hypercube quantum-network and Fano-sector audit](https://github.com/fabianleonaressi95/BBGN-Research/pull/110)
- [PR #111 — Q6 Fano-compatible Hamiltonian and vesica-triphase bridge](https://github.com/fabianleonaressi95/BBGN-Research/pull/111)

The Q6 pilot script and output are in [benchmarks/q6_network](benchmarks/q6_network/README.md). These pull requests remain independent and are not merged by this documentation change.

# QP-01 — DQI: verified quantum-circuit compilation under resource constraints

**Programme:** DQI challenge  
**Repository:** BBGN-Research  
**Related work:** [PR #77](https://github.com/fabianleonaressi95/BBGN-Research/pull/77), [PR #109](https://github.com/fabianleonaressi95/BBGN-Research/pull/109)  
**Status:** active compiler/verification research

## 1. Research question

The DQI challenge is not a quantum-key-distribution protocol and does not generate cryptographic keys. The task is to construct and compile a quantum circuit that satisfies the challenge's functional and verification requirements while reducing its resource cost.

The optimization problem is therefore constrained:

[
min_C ; mathrm{Cost}(C)
quad	ext{subject to}quad
C equiv C_{mathrm{spec}}
quad	ext{and}quad
mathrm{Verify}(C)=mathrm{PASS}.
]

The equivalence relation must be the one required by the challenge. Depending on the specification, it may include classical output values, phase/global-phase conventions, measurement semantics, ancilla cleanup, and behaviour on every required input or salt. These conditions must be read from the official verifier rather than assumed.

A smaller circuit that fails any required semantic check is not a valid optimization.

## 2. What is being optimized

Record each metric separately; do not collapse them into a single informal notion of “smaller”.

- Logical qubit count (Q).
- Toffoli count and its maximum/peak convention.
- Reaction depth.
- Any challenge-defined score or weighted objective.
- Ancilla allocation, liveness, and cleanup.
- Compilation/runtime cost, where relevant.

A reduction in one metric does not imply a reduction in another. In particular, logical qubits, nonlinear gate count, reaction depth, physical qubits, and wall-clock runtime are different quantities.

## 3. Reported 892-qubit candidate and failure boundary

The comparison currently supplied for the 892-qubit candidate is:

| Metric | Baseline | Candidate | Difference |
|---|---:|---:|---:|
| Qubits | 893 | 892 | −1 |
| Maximum Toffoli | 482,802 | 482,379 | −423 |
| Reaction depth | 68,724 | 68,556 | −168 |

The resource reductions are useful **NUMERIC** observations for the tested build, but they do not establish acceptance.

The reported verification record includes a value error on salt `s1`. Consequently:

- the 892-qubit candidate is **NOT VERIFIED / NOT ACCEPTED**;
- its resource figures must not be presented as a successful challenge solution;
- the value error is a correctness failure, not a cosmetic warning;
- the 893-qubit candidate remains the fallback only to the extent that its own official multi-salt verifier reports PASS.

The follow-up experiment in [PR #109](https://github.com/fabianleonaressi95/BBGN-Research/pull/109) changes the pole-marker predicate to test all 24 marker bits for each carry predicate while retaining the other documented schedule choices. Its stated acceptance test requires the official verifier to pass the empty salt, `s1`, and `s2`, with zero value and phase errors. Until those outputs exist, PR #109 is an experiment definition, not a successful build or proof.

## 4. Correctness contract and verification protocol

For every candidate, preserve a provenance record containing:

1. upstream source commit and hashes of all pinned inputs;
2. exact builder version and build command;
3. generated circuit hash;
4. challenge verifier version and invocation;
5. separate machine-readable reports for every required salt/input;
6. value-error count, phase-error count, verified-shot count, and verifier exit status;
7. resource metrics computed from the exact same circuit hash.

Do not combine reports from different circuit hashes. A report with a missing parser result, absent salt, incomplete run, or nonzero verifier exit code is not a PASS.

Recommended acceptance gate:

- Build completes reproducibly.
- Circuit hash is recorded and stable for the pinned inputs.
- Every official test case/salt passes.
- Value errors = 0 and phase errors = 0.
- Resource metrics are extracted from that exact verified artifact.
- Regression tests cover the bug class that caused the previous failure.

A statistical test with zero observed errors is evidence about the tested sample, not automatically an exact proof of equivalence for all possible inputs. State the sampling model and confidence method.

## 5. Relation to Q6

Q6 is being investigated as a six-bit geometric/combinatorial structure that may organize parity forms, basis maps, and reversible linear networks. The DQI work can test whether such structure yields a better compiler representation.

However, a Q6 coordinate change or XOR-DAG optimization is admissible only if:

- the map is explicitly defined;
- its inverse or required semantic relation is checked exactly;
- all nonlinear terms are transformed consistently;
- the emitted circuit preserves the official semantics;
- end-to-end resource accounting includes wrappers, routing, ancilla liveness, and uncomputation.

A reduction in an abstract parity-network model is not an end-to-end DQI score improvement until it survives the actual backend and verifier.

## 6. Evidence ledger

| Claim | Status | Boundary |
|---|---|---|
| 892-qubit candidate uses one fewer qubit than 893 baseline | NUMERIC (reported) | Resource comparison only |
| Toffoli maximum decreases by 423 | NUMERIC (reported) | Must be tied to the same candidate hash |
| Reaction depth decreases by 168 | NUMERIC (reported) | Must be tied to the same candidate hash |
| Candidate passes all required salts | OPEN / currently contradicted by reported `s1` value error | No acceptance claim |
| Exact-predicate experiment fixes the `s1` error | OPEN | Await official build and verifier |
| Q6-based compiler transformations improve the final challenge score | OPEN | Requires end-to-end compilation and verification |

## 7. Immediate work plan

1. Complete PR #109's exact-predicate build.
2. Run the official verifier separately on empty, `s1`, and `s2`.
3. If any value or phase error remains, minimize the failing input and isolate the first divergent carry/marker predicate.
4. Only after all semantic tests pass, compare the verified artifact's resources against the verified 893-qubit fallback.
5. Keep compiler optimizations that fail the correctness contract as rejected ablations, with their counterexamples preserved.

## 8. Non-claims

This dossier does not claim QKD, key generation, quantum-network routing, physical fault tolerance, or a quantum advantage. The challenge result is a circuit-compilation result only.

## 9. References and project records

- DQI challenge implementation and official verifier: use the pinned upstream source and organizer-provided challenge assets recorded by the relevant PR; do not substitute a locally reconstructed verifier.
- [BBGN-Research PR #77](https://github.com/fabianleonaressi95/BBGN-Research/pull/77): Q6/GF(2^12) coordinate and parity-network audits.
- [BBGN-Research PR #109](https://github.com/fabianleonaressi95/BBGN-Research/pull/109): exact pole-carry predicate experiment.

**Change log:** 2027-01-01 — initial dossier. The 892-qubit figures and `s1` failure are recorded as reported experimental data; no PASS is inferred.

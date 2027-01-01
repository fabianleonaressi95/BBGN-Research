# Q6–DQI decoder-space audit: what the six-bit split does and does not buy

**Date:** 2027-01-01  
**Parent:** PR #77  
**Status:** design audit; no circuit or verifier PASS is claimed.

## 1. Finding

The exact field identification
\[
GF(2^{12})\cong GF(2^6)[u]/(u^2+Tu+N)
\]
rewrites one 12-bit field symbol as two six-bit coordinates:
\[
x=a+bu,\qquad a,b\in GF(2^6).
\]

This is a change of coordinates, not compression:
\[
12\text{ bits}=6+6\text{ bits}.
\]
The basis conversion is an invertible binary linear map, so it can be implemented with CNOTs, but it cannot by itself reduce the number of logical wires. **EXACT_CERTIFICATE:** the field and basis facts are established in the parent dossier. **NEGATIVE RESULT:** simply splitting each GF(4096) symbol into two Q6 registers gives zero raw width savings.

## 2. What the DQI literature says the real target is

Khattar et al., *Verifiable Quantum Advantage via Optimized DQI Circuits* (arXiv:2510.10967), identify the reversible Reed–Solomon decoder's Extended Euclidean Algorithm as the bottleneck. Their abstract reports new implicit Bézout-coefficient access and in-place architectures that reduce leading-order space to the theoretical minimum of 2nb qubits. The point is not to rename field symbols: it is to prevent simultaneously live copies of the polynomial remainders and Bézout data.

Reference: https://arxiv.org/abs/2510.10967  
Google Research publication: https://research.google/pubs/verifiable-quantum-advantage-via-optimized-dqi-circuits/

A separate public competition entry, MaricelPS/verifiable-quantum-compilation, reports a decoder-space reduction from 2,046 to 1,811 qubits by packing both remainders into one array and recomputing swap bits instead of storing them. This is an author's reported implementation result, not a result reproduced by this repository:
https://github.com/MaricelPS/verifiable-quantum-compilation

## 3. Consequence for Q6

Q6's 6+6 coordinate split is useful only if it exposes a *lifetime or recomputation* opportunity that is invisible in the 12-bit polynomial basis. It is not enough to:
- relabel a 12-bit word as two six-bit words;
- replace one 12-bit multiplier with three GF(64) multipliers;
- count the two halves as separate Q6 subsystems and call that a qubit saving.

A valid proposal must show at least one of the following in a concrete reversible schedule:

1. **Remainder aliasing:** two polynomial arrays are never simultaneously needed and can share one physical register bank, with a reversible reconstruction path.
2. **Released-register stash:** quotient/swap information is stored in wires that are provably released by a division-by-x or shift step, then replayed and uncomputed.
3. **Implicit coefficient access:** Bézout coefficients are reconstructed from a compact transition representation rather than retained as full polynomial arrays.
4. **Measurement-based uncomputation:** scratch information is measured and erased while preserving the required phase/sign, with the classical correction implemented exactly.

The Q6 decomposition may be used to index the low/high six-bit halves of a shared bank, but it must not increase peak live width or Toffoli count enough to offset any saving.

## 4. Required experiment before claiming progress

Use one fixed DQI instance and the same official verifier/configuration for all variants. Record:

| Variant | Required measurement |
|---|---|
| Official/reference decoder | peak live qubits Q, mean Toffolis T, failure upper bound epsilon+ |
| Published in-place baseline | same three quantities, with source/version pinned |
| Q6-coordinate schedule | same three quantities; include all basis-conversion and cleanup gates |
| Ablation without Q6 coordinates | same schedule and verifier, to isolate whether Q6 itself helps |

The comparison must use the official objective
\[
R(\epsilon_+)Q^2T,
\]
not just a gate count or nominal register width. The score is a strict improvement only if the measured objective decreases and the official verifier accepts the circuit.

## 5. Acceptance criteria

- **PASS / EXACT_CERTIFICATE:** reversible schedule has a proved input-output action and cleans every ancilla on all accepted branches.
- **NUMERIC:** measured peak live qubits, mean Toffolis, and failure bound from the pinned verifier.
- **CONDITIONAL:** any estimate based on a published source or a restricted input family.
- **OPEN:** a Q6-specific reduction in peak live width or official DQI objective.

No Q6-specific decoder-space reduction is established in this dossier. The correct next step is to port or independently reproduce one in-place remainder schedule, then run a controlled Q6-vs-polynomial-basis ablation. Until then, the exact GF(64) tower is an algebraic coordinate bridge, not a decoder optimization.

## 6. Provenance and reproducibility

This dossier summarizes published techniques and states an experiment protocol. It does not copy an external circuit, claim authorship of published optimizations, or claim a verifier result. Pin the exact source commit, verifier version, instance parameters, and measurement configuration before reporting any numerical comparison.

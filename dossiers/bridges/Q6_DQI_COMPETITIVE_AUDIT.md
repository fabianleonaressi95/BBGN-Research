# Q6–DQI competitive audit: tower multiplication is not the winning route

**Date:** 2027-01-01  
**Parent:** PR #77, `Q6_DQI_GF4096_TOWER_FIELD_AUDIT.md`  
**Scope:** compare exact Q6 quadratic-tower coordinates with public kickmix DQI arithmetic. This is a negative performance audit, not a rejection of the field-theoretic identity.

## Executive result

The identity
\[
\mathbb F_{2^{12}}\cong \mathbb F_{2^6}[u]/(u^2+Tu+N)
\]
is exact, and each 12-bit symbol can be stored as two six-bit coefficients. However, **the straightforward Q6/Karatsuba multiplication does not improve the nonlinear-operation count** over direct degree-12 multiplication. It is also worse than the public five-GF(16)-evaluation construction and the reported GF(4^6)-CRT construction. It should not be submitted as a multiplication improvement.

## Public prior art found

1. The public `baihufox3210/quantum-circuit-competition` implementation contains:
   - `dqi_optimized_circuit.py`: quadratic-tower inversion over GF(2^6);
   - `dqi_tower_product_circuit.py`: a product implementation using five GF(16) evaluations.
   Source files:
   - https://github.com/baihufox3210/quantum-circuit-competition/blob/main/verifiers/dqi/dqi_optimized_circuit.py
   - https://github.com/baihufox3210/quantum-circuit-competition/blob/main/verifiers/dqi/dqi_tower_product_circuit.py

2. A separate public entry reports a stronger DQI arithmetic path:
   https://github.com/MaricelPS/verifiable-quantum-compilation
   Its README reports multiplication reduced from 63 to 54 and then 42 AND/Toffoli operations using a GF(4^6) Chinese-remainder construction with 14 GF(4) products, and a 6.35x DQI task improvement. These are author-reported, verifier-backed figures; this repository has not independently rebuilt that full decoder.

## Corrected kickmix nonlinear-cost comparison

The kickmix recursive polynomial multiplier has the recurrence
\[
P(1)=1,\qquad P(n)=2P(\lceil n/2\rceil)+P(\lfloor n/2\rfloor).
\]
For the relevant sizes:
\[
P(2)=3,\quad P(3)=7,\quad P(4)=9,\quad P(6)=21,\quad P(12)=63.
\]

The Q6 quadratic-tower Karatsuba formula
\[
(a+bu)(c+du)=(ac+Nbd)+(ad+bc+Tbd)u
\]
uses three GF(64) multiplications, hence
\[
3P(6)=3\cdot21=63.
\]
Direct GF(2^12) multiplication costs
\[
P(12)=63.
\]
The five-GF(16)-evaluation product costs
\[
5P(4)=5\cdot9=45.
\]
The public GF(4^6)-CRT construction reports 14 GF(4) products, corresponding to
\[
14P(2)=14\cdot3=42
\]
in this same leaf-count model.

| Construction | Nonlinear GF(2) leaves | Status |
|---|---:|---|
| Direct GF(2^12) | 63 | recurrence-derived |
| Q6 quadratic tower: 3 × GF(64) | 63 | recurrence-derived |
| Five GF(16) evaluations | 45 | recurrence-derived |
| GF(4^6) CRT: 14 × GF(4) | 42 | public construction; leaf model |

The companion script independently asserts the recurrence values and all four comparisons.

**Caveat:** these are nonlinear-leaf counts only. They exclude CNOTs, controlled-input ANDs, workspace, circuit scheduling, measurement-based uncomputation, and verifier-specific costs. The official DQI metric also depends quadratically on the total live qubit count and includes a failure-rate repetition factor.

## Implication for BBGN/Q6

- **EXACT_CERTIFICATE:** the Q6 two-register coordinate representation of GF(2^12), its basis conversion, and the multiplication identity in the parent dossier.
- **NEGATIVE RESULT (structural cost audit):** the direct three-GF(64)-product implementation ties direct GF(2^12) multiplication at 63 leaves; it does not reduce nonlinear multiplication cost.
- **OPEN:** whether Q6 coordinates help the decoder's live-register layout, in-place remainder packing, or reversible recomputation schedule.
- **OPEN:** any relation between the project's 2,016 admissible Q6 pairs and the DQI instance parameter r=2016. Equality of the integers is not a mathematical identification.

## Decision

Do not replace public multiplication designs with the naive Q6 quadratic-tower multiplier. Preserve the exact field identification as a reusable coordinate result. Redirect work to **decoder-space reduction**: register lifetimes, in-place remainder packing, reversible replay, and measurement-based uncomputation, measured with the official DQI verifier.

## Sources

- Kickmix recursive field multiplication: https://github.com/quantumlib/Qualtran/blob/main/kickmix/src/kickmix/gen/gf_arithmetic/gen_gf_mul.cc
- Kickmix conventions: https://github.com/quantumlib/Qualtran/blob/main/docs/kickmix/conventions.md
- Competition scoring and task definition: https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/overview

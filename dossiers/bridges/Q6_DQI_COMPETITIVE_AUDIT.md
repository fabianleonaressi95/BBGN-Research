# Q6–DQI competitive audit: tower multiplication is not the winning route

**Date:** 2027-01-01  
**Parent:** PR #77, `Q6_DQI_GF4096_TOWER_FIELD_AUDIT.md`  
**Scope:** compare the exact Q6 quadratic-tower coordinates with public kickmix DQI arithmetic. This is a negative performance audit, not a rejection of the field-theoretic identity.

## Executive result

The identity
\[
\mathbb F_{2^{12}}\cong \mathbb F_{2^6}[u]/(u^2+Tu+N)
\]
is exact, and each 12-bit symbol can be stored as two six-bit coefficients. However, **the straightforward Q6/Karatsuba multiplication is dominated by already-public DQI multiplication designs**. It should not be submitted as a performance improvement.

## Public prior art found

1. The public `baihufox3210/quantum-circuit-competition` implementation contains:
   - `dqi_optimized_circuit.py`: quadratic-tower inversion over GF(2^6);
   - `dqi_tower_product_circuit.py`: a product implementation using five GF(16) evaluations (a cubic-tower product).
   This is direct prior art for tower-field arithmetic in the same competition. Source files:
   - https://github.com/baihufox3210/quantum-circuit-competition/blob/main/verifiers/dqi/dqi_optimized_circuit.py
   - https://github.com/baihufox3210/quantum-circuit-competition/blob/main/verifiers/dqi/dqi_tower_product_circuit.py

2. A separate public entry reports a stronger DQI arithmetic path:
   https://github.com/MaricelPS/verifiable-quantum-compilation
   Its README reports:
   - inversion reduced from 315 to 78 Toffolis using a tower representation;
   - multiplication reduced from 63 to 54 and then 42 AND/Toffoli operations using a GF(4^6) Chinese-remainder construction with 14 GF(4) products;
   - DQI task improvement 6.35× under the competition metric.
   These are the author's published, verifier-backed figures; this audit has not independently rebuilt their full decoder.

## Exact kickmix nonlinear-cost comparison

The kickmix source `gen_gf_mul` uses three recursive polynomial products (Karatsuba). The polynomial-product recursion has
\[
P(1)=1,\qquad P(2n)=3P(n)
\]
for the even sizes used here. Consequently:
\[
P(4)=9,\qquad P(6)=27,\qquad P(12)=81.
\]
The degree-12 field multiplier's three size-6 polynomial products therefore account for 63 Toffoli-like ANDs in this recursive model.

For the Q6 quadratic-tower formula
\[
(a+bu)(c+du)=(ac+Nbd)+(ad+bc+Tbd)u,
\]
the Karatsuba form requires three GF(64) multiplications:
\[
p=ac,\quad q=bd,\quad r=(a+b)(c+d).
\]
At 21 nonlinear operations per GF(64) multiplication, this is
\[
3\cdot27=81
\]
before the 12 controlled-input ANDs and before any linear-map / workspace costs.

For the public cubic-tower product, the five GF(16) evaluations each require 9 nonlinear operations in the same recursive kickmix model:
\[
5\cdot9=45,
\]
again before the controlled-input ANDs and linear overhead. Thus the straightforward Q6 quadratic-tower product is already worse in nonlinear count (63 vs 45), and it carries wider six-bit evaluation registers. It cannot be claimed as a DQI multiplication improvement.

For reference, the public GF(4^6) CRT construction reports 42, below both estimates above.

**Caveat:** these are structural counts derived from the kickmix recursive multiplication implementation and the cited constructions, not a complete compiled-circuit measurement. The official verifier's total qubit count, peak live workspace, mean Toffoli count, failure-rate bound, and final score remain decisive.

## Implication for BBGN/Q6

- **EXACT_CERTIFICATE:** the Q6 two-register coordinate representation of GF(2^12), its basis conversion, and the multiplication identity in the parent dossier.
- **NEGATIVE RESULT (structural cost audit):** the direct three-GF(64)-product implementation is not competitive against the public five-GF(16)-evaluation product, and is also above the reported 42-operation GF(4^6) CRT multiplier.
- **OPEN:** whether Q6 coordinates help the decoder's memory layout, reversible state packing, or recomputation schedule. The DQI score is \(R(\epsilon_+)Q^2T\), so reducing live qubits can outweigh a modest arithmetic cost.
- **OPEN:** any relation between the project's 2,016 admissible Q6 pairs and the DQI instance parameter \(r=2016\). Equality of the integers is not a mathematical identification.

## Decision

Do not replace the public cubic-tower or GF(4^6)-CRT multiplier with the naive Q6 quadratic-tower multiplier. Preserve the exact field identification as a reusable coordinate result. Redirect the next experiment to **decoder-space reduction**: register lifetimes, in-place remainder packing, reversible replay, and measurement-based uncomputation, with the official DQI verifier as the arbiter.

## Sources

- Kickmix recursive field multiplication implementation: https://github.com/quantumlib/Qualtran/blob/main/kickmix/src/kickmix/gen/gf_arithmetic/gen_gf_mul.cc
- Kickmix field and little-endian conventions: https://github.com/quantumlib/Qualtran/blob/main/docs/kickmix/conventions.md
- Competition scoring and task definition: https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/overview

# Q6–DQI prior-art audit: the GF(64) level is already present in the best public tower

**Date:** 2027-01-01  
**Parent:** PR #77  
**External reference inspected:** `MaricelPS/verifiable-quantum-compilation`, DQI implementation on `main`.  
**Scope:** compare the exact Q6 subfield bridge with the actual public DQI decoder architecture. No external circuit is copied into this repository.

## 1. New finding: Q6's GF(64) is not a new arithmetic layer

The external DQI implementation constructs
\[
GF(2^{12})=GF((GF(2^3)^2)^2).
\]
Its intermediate field is
\[
GF(2^6)=GF(2^3)[v]/(v^2+v+\lambda),
\]
and its outer extension is another quadratic extension to GF(2^12).

The Q6–DQI dossier independently identifies the unique GF(2^6) subfield of GF(2^12) using \(\beta=\alpha^{65}\). Finite fields have a unique subfield of each order dividing the extension degree. Therefore these are two coordinate descriptions of the same abstract GF(64) subfield, though their polynomial bases and chosen generators need an explicit linear isomorphism before circuit wires can be identified.

**Consequence:** Q6's six-bit half-register is mathematically aligned with the intermediate GF(64) level already used by the public tower multiplier. It is not an additional compression or a new arithmetic decomposition.

## 2. Corrected cost comparison: keep the cost models separate

The public implementation documents:
- GF(2^3) multiplication: 6 ANDs;
- GF(2^6) multiplication: 18 ANDs;
- GF(2^12) multiplication through the nested tower: 54 ANDs;
- GF(2^12) inversion: 78 ANDs.

Its later GF(4^6)-CRT multiplier uses 14 GF(4) products at 3 ANDs each, hence 42 ANDs. Separately, the kickmix built-in polynomial multiplier has 63 Toffoli operations for GF(2^12).

These are different constructions and reported cost conventions. The valid comparison is:
- naive Q6 quadratic-tower/Karatsuba in the earlier recurrence model: 63 nonlinear leaves;
- public optimized nested tower: 54 ANDs;
- public GF(4^6)-CRT multiplier: 42 ANDs.

The naive Q6 formula does not beat either public construction. Do not mix the 63-leaf recurrence with the 54/42 optimized bilinear-network counts as though they were measurements from one compiled circuit.

## 3. Decoder algorithm prior art: the remaining bottleneck is not the GF(64) basis

The public v4 DQI implementation reports the following official-verifier results in its own README:

| Version | Q | Toffolis/shot | Score improvement |
|---|---:|---:|---:|
| Reference | 1,893 | 5,725,108 | 1.00× |
| v1: nested tower arithmetic | 1,867 | 4,146,652 | 1.42× |
| v2: fixed-schedule divsteps | 2,046 | 1,075,138 | 4.52× |
| v3: packed remainders and recomputed swaps | 1,811 | 1,089,324 | 5.55× |
| v4: GF(4^6)-CRT multiplier | 1,811 | 966,684 | 6.35× |

These are external author-reported, verifier-backed results, not independently reproduced here.

The public decoder's principal space technique is:
1. run 70 fixed-schedule Bernstein–Yang-style divsteps on reversed remainders;
2. pack both remainders into one 143-register array, with one remainder growing from the bottom and the other reversed from the top;
3. reuse the register released by exact division by x as a quotient stash slot;
4. recompute most swap bits and store only a seven-bit exception index;
5. replay transition matrices in reverse to reconstruct the key-equation outputs and empty the stash;
6. borrow idle syndrome registers during Forney evaluation.

The public README identifies one remaining small target: share the phase-2 \(v_f\) and \(v_g\) arrays, estimated there at roughly two registers. This is a more credible next space experiment than changing the GF(64) basis.

## 4. What is a legitimate Q6 experiment now?

The only nontrivial Q6-specific hypothesis worth testing is whether the explicit Q6 basis can simplify *the schedule and ownership of the shared register bank* without changing the arithmetic network or increasing peak live qubits.

A controlled experiment must:
- pin the external/public algorithm version and official verifier version;
- implement the same divstep and stash schedule in a clean, independently authored classical model;
- verify exact recovery of every quotient and the final \(\sigma,\omega\) polynomials;
- compare one packed bank in the Q6 subfield basis against the same bank in the native polynomial basis;
- include all basis conversion, scratch cleanup, and exceptional branches;
- then compile both circuits and compare \(R(\epsilon_+)Q^2T\).

A mere 6+6 bit relabeling is a no-op. A basis change is useful only if it reduces the number of live linear forms, scratch registers, or controlled operations in a measured implementation.

## 5. Evidence labels and decision

- **EXACT_CERTIFICATE:** Q6's GF(64) subfield is the unique order-64 subfield of GF(4096); the parent dossier's explicit coordinates are exact.
- **EXTERNAL NUMERIC:** public v4 reports Q=1,811, T=966,684 and score improvement 6.35× under its verifier.
- **NEGATIVE RESULT:** the naive Q6 quadratic-tower multiplier does not improve the public 54-AND nested tower or 42-AND CRT multiplier.
- **OPEN:** Q6-basis register scheduling or phase-2 \(v_f/v_g\) array sharing yields any further improvement.
- **NOT CLAIMED:** no independent reproduction, circuit compilation, verifier PASS, or Kaggle score is reported by BBGN-Research in this dossier.

## Sources and provenance

- Public implementation and its DQI README: https://github.com/MaricelPS/verifiable-quantum-compilation
- Public decoder v4 source: https://github.com/MaricelPS/verifiable-quantum-compilation/blob/main/dqi/decoder.py
- Public nested tower arithmetic: https://github.com/MaricelPS/verifiable-quantum-compilation/blob/main/dqi/tower.py
- Public classical divstep model: https://github.com/MaricelPS/verifiable-quantum-compilation/blob/main/dqi/model/two_phase.py
- Public packed-layout model: https://github.com/MaricelPS/verifiable-quantum-compilation/blob/main/dqi/model/packed.py
- DQI optimized EEA paper: https://research.google/pubs/verifiable-quantum-advantage-via-optimized-dqi-circuits/

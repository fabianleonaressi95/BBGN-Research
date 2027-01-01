# F5 — Whole-circuit composition theorem

**Initial status: OPEN.** Assemble F1–F4 into a theorem about the exact serialized circuit submitted to the competition verifier.

## Target statement

Let U_DQI be the unitary (or, for measurement-assisted circuits, the corrected overall channel) implemented by the exact circuit artifact. For every valid syndrome S, mask M, and clean ancillary state, the target is
`U_DQI |S⟩|M⟩|0_A⟩ = (-1)^⟨e(S),M⟩ |S⟩|M⟩|0_A⟩`,
where e(S) is the error vector specified by F1/F2 and
`⟨e(S),M⟩ = Σ(j=0..4094) popcount(bits(e_j(S)) & M_j) mod 2`.
Copy any additional output/register constraints verbatim from the official verifier.

## Composition proof

- F1 fixes the code, field, coordinate maps, and meanings of S, e, and M.
- F2 proves the decoder computes e(S) on the promised input domain.
- F3 proves the reversible embedding computes/uncomputes required values and restores protected registers and ancillas.
- F4 proves controlled operations contribute exactly the required phase.
- The composition theorem substitutes the F2 result into F3 and applies F4, after reconciling every interface and register permutation.

## Artifact identity and refinement

A source-level semantic theorem is not yet a theorem about the submitted artifact. Bind the proof to exact source commit and file hashes, build script and toolchain versions, generated .kmb/.kmx SHA-256, serialized register/operation inventory, and verifier version/register/phase conventions. Any source, compiler, field-basis, register-order, or artifact change invalidates the binding until refinement checks are repeated.

## Separate verifier evidence

An official finite-shot PASS is NUMERIC evidence for the verifier's sampling distribution and confidence bound, not a proof for every admissible basis input. A reproducible build hash is an EXACT_CERTIFICATE for artifact identity, not semantic correctness.

## Theorem target

**F5 theorem (conditional template).** Assuming F1 specification lemmas, F2 decoder correctness, F3 reversible-block and cleanup correctness, and F4 phase correctness, the exact identified DQI artifact implements the target transformation on the full stated input domain. Until those dependencies and artifact-refinement obligations are discharged, F5 remains OPEN.

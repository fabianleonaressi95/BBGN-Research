# DQI carry — source-closure findings and boundary correction

**Parent:** PR #116  
**Branch:** `research/dqi-892-exactness-and-q6-optimization`  
**Status:** SOURCE_CLOSURE_PARTIAL / CARRY_RECURRENCE_OPEN

## 1. Why this addendum exists

A second source inspection found a committed 892 derivative, `kaggle/dqi/frontier892/hybrid_g892.py`, and its build-time patch set. These are useful to audit the carry design, but they are **not** the unmodified 893 source and must not be used as proof of the 893 recurrence.

The original 893 source bundle is identified by the reproducible-build record:
- bundle SHA-256: `a7f22360aa7d1f5137b8cd2c6525e7eb05f826a031fcd751ce56f388aee5fafe`;
- source root inside the bundle: `blocks/dqi/pro-q18-900/source`;
- portable transformation root: `portable_builder`.

The bundle itself is not committed in this repository. The 892 build script requires an external `QCC_ASSETS` directory and checks the bundle and build-script hashes before patching it. Therefore the imported `ref` implementation and the complete unmodified 893 source dependency closure are not currently available from this repository tree.

## 2. What the committed 892 derivative establishes

The 892 README explicitly describes its carry as a modification of the admitted 893 source. It changes the carry start from group 7 to group 9, skips pole branches for groups 7 and 8, and applies partial marker tests for selected groups. Its own README labels the structural pole law as a 102,400-shot probe, not an algebraic proof.

The patch file makes the modifications explicit:
- `carry_start = 9`;
- `POLE_BITS = {10: 12, 11: 12, 12: 16, 13: 20, 14: 22}`;
- the partial-marker selector returns `marker[12:24] + marker[:k-12]`;
- groups 7 and 8 have their pole computation skipped;
- fold zero flags 18–20 are skipped by a build-time hook.

These are experimental modifications and do not certify the exact 893 carry.

## 3. Important P6 exception: do not infer it from the generic carry recurrence

The 892 README reports that P6 is measured in the forward pass and recomputed in reverse at group 7 as a zero-test on the N word of group 6, with a CZ repayment. It also records a group-6 pole example with (w=30), (N=0), (L\ne0), and explains that the generic form

\[
P_6=P_7\land Z_{24}(M_6)
\]

misses this case.

This is an important warning: the P6 boundary is not interchangeable with the generic adjacent-group carry. The admitted 893 transformation instead retains P6 explicitly as a separate observer/state. The two designs must not be conflated.

The 892 README also records that replacing P6 reconstruction by `zero(N word)` without the AND condition fails on even weights; its stated stress test reports 256/256 failures at (w=16). These are source/documentation findings for the 892 experiment, not a proof of the 893 implementation.

## 4. Correct proof boundary for the 893 carry

For the admitted 893 schedule, P6 is a separate retained state and the carried history concerns groups 7–15, with P16 retained as the quantum anchor. The candidate recurrence for a marker (M_h) belonging to group h is

\[
P_h=P_{h+1}\land Z_{24}(M_h),
\qquad h=7,\ldots,15.
\]

The local helper proves only the Boolean function

\[
(P,M)\longmapsto P\land[M=0^{24}].
\]

To prove the recurrence, the source-level derivation still needs:
1. the exact imported group transition that defines (P_h);
2. the exact output ordering of `combine`;
3. the definition of the marker associated to group h;
4. the invariant linking the group transition to the all-zero marker condition;
5. the full measurement/transcript and phase semantics of the original 893 path.

The committed 892 helper `pole_bits` is not a proof of these facts: it deliberately truncates the 24-bit marker for selected groups.

## 5. Repository inspection result

The recursive tree of the PR head contains the 892 derivative and the analytical dossiers, but does not contain:
- `blocks/dqi/pro-q18-900/source/exp/new/a01/companion.py`;
- the module imported as `ref` by that companion source;
- the implementation of `ref.external_chain_step`;
- the implementation of `combine`;
- the original `portable_builder/transform.py` and `portable_builder/carry_hybrid.py` as source files.

The 893 build provenance and the source bundle hash are present in the conversation's `log5.pdf`, but a provenance hash is not a substitute for the missing source bytes.

## 6. Status update

| Statement | Status |
|---|---|
| 892 derivative changes carry start to group 9 and uses partial marker tests | **EXACT_SOURCE_FACT** |
| 892 derivative skips groups 7/8 and F18–F20 | **EXACT_SOURCE_FACT** |
| 892 documentation identifies a P6 boundary exception | **DOCUMENTED_COUNTEREXAMPLE / SOURCE-LEVEL CLAIM** |
| Local full-marker AND computes (P\land Z_{24}(M)) | **EXACT_CERTIFICATE**, conditional on builder primitive semantics |
| 893 recurrence for groups 7–15 on all legal reachable inputs | **OPEN** |
| Complete 893 phase-debt cancellation and ancilla cleanup | **CONDITIONAL / OPEN** |
| Anti-Twin intertwining with the DQI group action | **OPEN** |

## 7. Next required artifact

Retrieve the exact immutable source bundle matching the recorded SHA-256 and inspect its import closure. Then derive the recurrence from the original `ref` transition, not from the 892 patched derivative. If the bundle cannot be obtained, the correct conclusion remains **OPEN**; no inference from the 892 sample laws is admissible as a proof of 893 correctness.

No circuit is changed, no 892 candidate is promoted, and no PR is merged.

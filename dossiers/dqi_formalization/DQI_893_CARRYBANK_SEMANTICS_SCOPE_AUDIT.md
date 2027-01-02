# DQI 893 — CarryBank semantics and scope audit

**Status:** EXACT_SOURCE_READ / EXACT_BOOLEAN_PHASE_DELTA / OPEN (candidate-faithful legal-syndrome propagation and full quantum effect).
**Branch:** `research/dqi-893-sequential-carry-witness`
**No circuit modification.**

## 1. Source-level CarryBank protocol

The pinned `portable_builder/carry_hybrid.py` implements:

- Forward `push(g)`: extracts `token["pole"]`. For groups 7..15 it allocates one classical bit, applies `hmr(flag, mask[0])`, frees the measured flag, and stores the mask. Group 16 retains its pole flag as the live carry.
- Reverse `take(g)`: for (g<16), applies `cz(self.flag, mask_g)), frees the mask, and returns the live flag.
- Reverse transition: after the pole-controlled swap, it constructs the preceding flag with
  [
  P_{g-1}^{\rm rec}=P_g^{\rm rec}\land Z_{24}(N_{g-1}),
  ]
  using `previous_pole`, then stores it as the next live carry.

Thus the adjacent-pole identity is not merely an optimization convenience: it is the predicate needed to reconstruct the control used by the reverse `cz` repayment.

## 2. Exact Boolean phase delta

Let (m_g\in\{0,1\}) be the classical outcome stored by `hmr` for group (g). In the Boolean branch model, the repayment contributes
[
(-1)^{m_g P_g}.
]
If the reconstructed flag is (P_g^{\rm rec}) rather than the actual (P_g), the ratio between the intended and reconstructed repayment is
[
(-1)^{m_g(P_g\oplus P_g^{\rm rec})}.
]
Consequently, when (P_g\ne P_g^{\rm rec}), the two repayments differ on the (m_g=1) branch. This is an exact truth-table statement about the CarryBank protocol. It does not, by itself, establish the probability of that branch or the final decoder's observable error; that requires tracking the HMR instrument, all entanglement and the final output measurement.

## 3. What the current witness establishes

The current local witness at the first two homogeneous nodes gives
[
P_8=1,\qquad N_8^{out}=0,\qquad P_9=0.
]
The reconstruction formula therefore returns
[
P_8^{\rm rec}=P_9\land Z_{24}(N_8^{out})=0.
]
Hence (P_8\oplus P_8^{\rm rec}=1), and the Boolean phase ratio at the group-8 repayment is ((-1)^{m_8}).

This establishes the exact point where the CarryBank's stated invariant is needed, and the branchwise phase discrepancy if that invariant fails. It is stronger than merely noting that a pole recurrence is false, but it is not yet a full quantum-state counterexample.

## 4. Critical scope correction: hybrid prefix

The q18 hybrid installer in `portable_builder/transform.py` sets
[
\texttt{homogeneous\_start}=6,\quad
\texttt{carry\_start}=7,
]
and changes `EXTERNAL_HOMOGENEOUS` and `SELECT` from `range(8,17)` to `range(6,17)`. It explicitly retains (P_6), while the CarryBank carries groups 7..16.

The existing `carry_legal_syndrome_witness.py` and `carry_weight_stratified_screen.py` currently run ordinary-node transitions for groups 0..7, then homogeneous groups 8 and 9. Therefore:

- Their local gi=8→9 homogeneous transition is source-aligned.
- Their **legal-syndrome prefix is not yet candidate-faithful**, because the hybrid candidate changes groups 6 and 7 to the homogeneous path.
- The stratified output (32/140 in the current focused run) is diagnostic for the model implemented by those tests; it must not be interpreted as a measured failure rate or a candidate-893 legal-input failure rate.

This is a material limitation. The legal weight-one result and all 140 stratified cases must be rerun through the actual hybrid prefix (groups 0..5 ordinary, group 6 retained explicitly, groups 7..16 hybrid homogeneous/carry protocol) before assigning them to the submitted candidate.

## 5. Next exact audit

Implement a source-faithful state/branch simulator for the installed hybrid transformation, including:

1. groups 0..5 ordinary;
2. group 6 homogeneous with its explicit pole observer and retained (P_6);
3. groups 7..16 homogeneous, with the exact `push` / `take` / `advance` order;
4. every marker passed to `previous_pole` after the pole swap and normalization;
5. the HMR outcome (m_g) and its CZ repayment, retaining a symbolic phase bit rather than replacing it with a guessed probability.

For each legal RS error, report separately:
- actual forward pole flags;
- reconstructed reverse flags;
- stored HMR outcomes;
- phase-debt polynomial / branchwise phase ratio;
- final decoded output.

Only a mismatch in the final quantum/classical output or an exact nontrivial residual phase on a supported branch can promote this to a full candidate-level correctness counterexample.

## 6. CI result for the current model

The focused reproducibility workflow completed **PASS** on head `0e0cb10ef6b7af21c20350713de77ee002860fa6`. The stratified screen ran 140 cases and reported 32 predicate mismatches:
- odd weights 1,3,5,7,9,11,13,15: 4/4 each;
- all other tested weights 2..35: 0/4 each.

These counts describe the current test model only. The prefix mismatch above prevents treating them as candidate-level results. The Q6 bridge audit was still running when this note was prepared.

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


## 7. Exact hybrid chronology (expanded)

The installer patch inserts the CarryBank operations at the forward/reverse dispatch boundary. Its operational chronology is:

| Group | Forward handling | Reverse handling |
|---|---|---|
| 0–5 | ordinary node | ordinary inverse |
| 6 | homogeneous node; observer may inspect the pole, but the original token retains (P_6) | uses the explicit (P_6) in the token; no CarryBank lookup |
| 7–15 | homogeneous node; `push` measures (P_g) into one stored bit (m_g), then frees that pole wire | `take(g)` applies (CZ(P_g^{rec},m_g)), frees (m_g), and returns the live reconstructed pole |
| 16 | homogeneous node; `push` retains (P_{16}) as the live carry, without an HMR mask | `take(16)` returns that live pole without a repayment CZ |

During reverse processing of a group (g>7), immediately after the pole-controlled swap, the installer computes
[
P_{g-1}^{rec}=P_g^{rec}land Z_{24}(N_{g-1}^{marker})
]
and calls `advance(g,next_pole)`. At (g=7), it passes `None`, so the bank closes with no reconstructed (P_6); reverse group 6 returns to the explicit token pole. This is why the hybrid candidate's carry invariant is specifically about the chain (P_7,ldots,P_{16}), not about a carry through group 6.

For every measured group (g=7,ldots,15), define the branchwise debt bit
[
delta_g=m_g(P_goplus P_g^{rec}).
]
The accumulated repayment phase is exactly
[
(-1)^{sum_{g=7}^{15}delta_g}.
]
This is a symbolic Boolean phase ledger. It is not a probability calculation and does not assert that a particular ((m_7,ldots,m_{15})) branch has nonzero support after the complete quantum computation.

## 8. Current completion boundary

The source-level hybrid dispatch and CarryBank chronology are now pinned. The next computation still required is the candidate-faithful forward state propagation through groups 0–16, including the fused chart installed by the transform, followed by reverse marker reconstruction and branch-support analysis. The existing Python legal-syndrome and stratified scripts do not implement that transformed prefix, so they remain explicitly non-candidate-faithful.

**No candidate-level failure is claimed in this addendum.** The exact local homogeneous recurrence counterexample remains an algebraic certificate; the legal-RS witness and 32/140 screen remain results for the earlier, non-hybrid prefix model.


## 9. HMR branch phase: global versus relative (scope refinement)

The Boolean repayment ledger gives a branch-dependent sign
\[
s_{\mathbf m}=(-1)^{\Delta(\mathbf m)},\qquad
\Delta(\mathbf m)=\sum_{g=7}^{15}m_g(P_g\oplus P_g^{\rm rec})\pmod 2.
\]
A sign difference is not automatically an observable error. If the HMR outcomes \(\mathbf m\) are irreversibly recorded as classical outcomes and the sign multiplies the entire Kraus operator of each fixed branch, then
\[
(s_{\mathbf m}K_{\mathbf m})\rho(s_{\mathbf m}K_{\mathbf m})^*
=K_{\mathbf m}\rho K_{\mathbf m}^*,
\]
so that branch-global sign cancels in the conditional density operator.

A discrepancy can affect an observable only if it is not global on the complete branch state—for example, if it is relative between coherent components/register sectors, or if branches are coherently recombined before decoherence. The current Boolean ledger does not decide which case holds in the complete installed circuit.

### Exact next proof obligation

The candidate-faithful audit must therefore retain the HMR instrument and all registers that can carry coherence through finish_partial_chart, the reverse marker reconstruction, and final output extraction. For each supported outcome branch it must determine whether the CarryBank sign is:
1. a scalar phase on the entire branch Kraus operator (operationally invisible after classical conditioning); or
2. a relative phase within the branch state / between coherently recombined branches (potentially observable).

Required deliverables are (i) branch support or an exact symbolic support certificate, (ii) the complete branch operator or an equivalent state-transition certificate, and (iii) a final output comparison. A Boolean pole mismatch alone, even with a nonzero formal phase bit, is insufficient.

**Status:** this phase-observability question is OPEN. No candidate-893 observable failure is claimed by this dossier.


## 10. CI refresh on the phase-observability addendum

The documentation head `77164690fa32b86b29c78e85fc96fb48ce7eee0f` has two associated GitHub Actions runs, both completed successfully:

- `BBGN focused reproducibility`, run `53296326935` (run number 581): **SUCCESS**.
- `Q6 PR12–PR16–PR17 Bridge Audit`, run `53296326981` (run number 614): **SUCCESS**.

This confirms the configured workflow suite passes on the current documentation head. It does not upgrade the CarryBank result to a candidate-faithful quantum certificate: the workflow's legal-syndrome and stratified scripts still implement the earlier ordinary-0..7 / homogeneous-8..9 prefix, as documented above. In particular, CI success must not be read as validation of HMR branch support, fused-chart coherence, or final output equivalence. Those remain **OPEN**.

No circuit source or test script was changed in this CI refresh.

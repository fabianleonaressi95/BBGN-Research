# DQI 893 — exact carry, phase-debt invariant, and Anti-Twin interface

**Status:** ANALYTICAL_CERTIFICATE / SOURCE_PROOF_OBLIGATIONS_OPEN  
**Target:** `research/dqi-892-exactness-and-q6-optimization`  
**Reference:** admitted `hybrid6-guard893`; this dossier does not modify its circuit.  
**PR policy:** draft remains open; no merge.

## 1. Scope and evidence boundary

This dossier isolates the measurement-based carry used by the 893-qubit implementation. It distinguishes:

1. exactness of the Boolean predicate computed by `previous_pole`;
2. correctness of the adjacent-pole recurrence on the legal reachable domain;
3. cancellation of measurement-induced phase;
4. clean restoration of registers and ancillas;
5. compatibility with the Q6 Anti-Twin cap decomposition.

These are separate obligations. A proof of one does not imply the others.

The available source excerpt contains `CarryBank`, `previous_pole`, and the transformed `external_node_chain` call site. It does **not** contain the implementation of the imported `ref.external_chain_step` or the definition and bit ordering of `combine`. Consequently, this dossier does not claim a source-complete derivation of the reachable marker invariant.

## 2. Carry schedule and indexing

The transformed chain retains P6 explicitly and carries groups 7 through 16.

Forward:
- group 16 retains the quantum flag;
- groups 7 through 15 are Hadamard-measured into classical mask bits;
- the measured flag qubit is released.

Reverse, at group g:
- `take(g)` applies `CZ(current_flag, mask[g])`;
- the inverse group operation is performed;
- for g > 7, `previous_pole` computes the candidate preceding flag from the current flag and the marker belonging to group g-1;
- `advance(g, next_flag)` installs that reconstructed flag.

The recurrence actually required by this indexing is therefore

\[
C_g:\qquad P_{g-1}(x)=P_g(x)\land Z_{24}(M_{g-1}(x)),
\qquad g=8,\ldots,16,
\]

where

\[
Z_{24}(M)=1\iff M=0^{24}.
\]

Equivalently, writing h=g-1 for the marker's group,

\[
P_h=P_{h+1}\land Z_{24}(M_h),
\qquad h=7,\ldots,15.
\]

P6 is kept explicit at the boundary. The code path sets the reconstructed flag to `None` when reversing group 7; it does not justify extending this recurrence to P6.

**Indexing warning:** the recurrence must be attached to the marker actually passed by the source expression `combine(words[4*(gi-1):4*(gi-1)+2])`. Until `combine` and the imported group construction are inspected, the symbolic marker name (M_{g-1}) is a schedule-level label, not a certified bit-level encoding.

## 3. Exactness of the local predicate circuit

The helper `previous_pole(builder,current,marker)` asserts a 24-bit marker, flips all marker bits, computes a conjunction of `current` with all 24 flipped bits using an AND ladder, uncomputes the 23 intermediate ladder nodes, restores the marker, and returns the final flag.

At the Boolean level, its returned function is exactly

\[
P_{\mathrm{new}}=P_{\mathrm{current}}\land [M=0^{24}].
\]

This is an **EXACT_CERTIFICATE for the local Boolean function**, conditional only on the builder primitives `init_and` and `del_and` implementing the stated reversible AND and its exact inverse, and on the documented clean-ancilla contract.

It is not by itself a proof that the returned flag equals the previous group's pole predicate. That equality is precisely (C_g).

## 4. Phase-debt invariant for the measured flags

Let (x) denote all coherent data registers at the relevant point, and suppose the flag is coherently correlated as

\[
\sum_x \alpha_x |x\rangle |P_h(x)\rangle.
\]

A Hadamard-basis measurement of this flag, with classical outcome (m_h\in\{0,1\}), induces the branch phase

\[
(-1)^{m_hP_h(x)}.
\]

The reverse carry applies the controlled-Z correction using a reconstructed predicate (P_h^{\mathrm{rec}}), producing

\[
(-1)^{m_hP_h^{\mathrm{rec}}(x)}.
\]

The net branch phase is

\[
(-1)^{m_h(P_h(x)\oplus P_h^{\mathrm{rec}}(x))}.
\]

Hence the exact phase-debt cancellation condition is

\[
\boxed{P_h^{\mathrm{rec}}(x)=P_h(x)
\quad\text{for every }x\text{ in the coherent support}.}
\]

If all (C_g) hold on that support, the reconstructed flags are exact by reverse induction from the retained P16 flag, and every stored measurement bit is repaid by its corresponding CZ.

This argument proves cancellation of this particular measurement-induced phase only. Full coherent correctness additionally requires:
- no other later operation to depend on the discarded quantum flag except through the recorded measurement bit and the accounted-for phase;
- the measurement transcript to be handled consistently across all branches;
- all borrowed marker bits to be restored;
- all AND-ladder ancillas and temporary flags to be returned to their required clean states;
- all other phases from the inverse group operations to be accounted for.

Thus the phase result is **CONDITIONAL**, not yet a complete unitary-equivalence proof of the whole decoder.

## 5. What must be proved from the group construction

For each h=7,...,15, prove the identity

\[
\forall x\in\mathcal D_{h+1}:
\quad
P_h(x)=P_{h+1}(x)\land [M_h(x)=0^{24}],
\]

where \(\mathcal D_{h+1}\) is the exact reachable domain immediately before the corresponding inverse reconstruction.

The proof must derive:
1. the exact definition of each (P_h) from the decoder's group construction;
2. the exact 24-bit marker (M_h), including the output order of `combine`;
3. the transition law between adjacent group states;
4. the domain invariants preserved by `external_chain_step`;
5. why no additional condition involving L, head registers, chart flags, or phase masks is needed.

A truth-table or exhaustive test can falsify a proposed recurrence and produce counterexamples, but finite sampling is not a universal proof unless the tested state space is itself exhaustively the full legal domain.

The current source bundle does not expose the imported `ref.external_chain_step` implementation or `combine` definition. Until that dependency is retrieved, the recurrence remains **OPEN**.

## 6. Anti-Twin cap interface

On the 64-dimensional Q6 coefficient space, let

\[
W_+=\operatorname{span}\{e_v:|v|\geq5\},\qquad
W_-=\operatorname{span}\{e_v:|v|\leq1\},
\]

and let (W_0=(W_+\oplus W_-)^\perp). Then

\[
\dim W_+=7,\qquad \dim W_-=7,\qquad \dim W_0=50.
\]

For the cap operator (A_{\rm cap}=Q_+-Q_-),

\[
A_{\rm cap}|_{W_+}=+I,\qquad
A_{\rm cap}|_{W_-}=-I,\qquad
A_{\rm cap}|_{W_0}=0.
\]

These are exact statements about the Q6 coefficient representation. They do not yet imply a decomposition of the DQI 24-bit marker or of the decoder's quantum registers.

To transfer the Anti-Twin result to DQI, one must exhibit:
- a specified encoding/intertwiner (J) from the relevant DQI marker/register space to the Q6 representation;
- the actual group transformation (T_h);
- its induced Q6 action (U_h), satisfying (J T_h=U_h J) on the admitted domain;
- a proof of the desired cap-sector covariance, for example (U_h A_{\rm cap}=A_{\rm cap}U_h), or an explicitly stated sector permutation/anti-commutation law.

Do **not** identify the Q6 antipodal basis permutation (e_v\mapsto e_{v\oplus63}) with raw bitwise complement of the 24-bit DQI marker. They are different maps unless an encoding theorem proves otherwise. In particular, a raw complement sends the zero marker to the all-ones marker and does not preserve (Z_{24}).

The Anti-Twin decomposition is therefore a candidate structural diagnostic, not a demonstrated compression of the nine classical carry bits.

## 7. Certificate ledger

| Claim | Status | Reason |
|---|---|---|
| `previous_pole` computes (P\land Z_{24}(M)) | **EXACT_CERTIFICATE** | Direct Boolean semantics of the full 24-bit AND ladder; builder inverse contract assumed |
| Marker restoration by `previous_pole` | **CONDITIONAL** | Explicit X/un-X structure; requires exact reversible builder primitives |
| Adjacent-pole recurrence (C_g) on every legal reachable input | **OPEN** | Imported group transition and marker encoding not present in the inspected source bundle |
| Reverse reconstruction of all carried flags | **CONDITIONAL** | Follows by induction from P16 if every (C_g) holds |
| Cancellation of each measured-flag phase | **CONDITIONAL** | Follows if reconstructed predicate equals the original on the full coherent support |
| Complete coherent equivalence of the carry schedule | **OPEN** | Other flag dependencies, phases, transcript semantics, and cleanup still require audit |
| Q6 Anti-Twin sector covariance of DQI | **OPEN** | No DQI-to-Q6 intertwiner or induced group action established |
| Compression of nine history bits using Anti-Twin | **OPEN** | Cannot follow from the cap decomposition alone |

## 8. Required next source artifact

The next source-level deliverable is the dependency closure for:
- the import alias `ref` in `companion.py`;
- `ref.external_chain_step`;
- `combine`;
- the group table `ref.groups` and coefficient table `ref.ks`;
- the exact legal input/reachable-state invariant.

Once these definitions are available, derive (C_g) symbolically and add a machine-checkable exhaustive or algebraic certificate for the relevant domain. Keep that proof separate from finite-shot verifier evidence.

## 9. Project decision

Do not change the admitted 893 circuit on the basis of this dossier. Do not promote the 892 candidate. First prove the 893 carry recurrence and its complete phase/cleanup semantics; only then evaluate whether the Anti-Twin structure yields a safe storage-lifetime or encoding optimisation.

**No merge requested or performed.**

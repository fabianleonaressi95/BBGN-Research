# DQI — analytical exactness audit and Q6 optimisation plan

**Branch:** `research/dqi-892-exactness-and-q6-optimization`  
**Status:** ANALYTICAL_DOSSIER / IMPLEMENTATION_NOT_YET_PROVED  
**Scope:** preserve the admitted 893-qubit candidate; analyse the 892-qubit experiments without promoting an empirically passing approximation to an exact decoder.

## 1. Executive conclusion

The current 892-qubit line is not yet an exact replacement for `hybrid6-guard893`.

The exact-pole experiment makes one local predicate exact by inspecting all 24 marker bits. It does **not** make the complete 892 transformation exact: it retains the skipped pole branches for groups 7 and 8, the omitted zero flags for folds 18–20, and the 892-qubit guard/schedule changes. Its recorded official-verifier results include one value error on salt `s1` (102,400 shots), despite the verifier's top-level `PASS` status. Under this project's acceptance rule (zero value and zero phase errors on every required salt), it is not accepted.

The 893-qubit `hybrid6-guard893` remains the robust fallback: same circuit SHA256 across three salts, 307,200 verified shots, zero observed value errors and zero observed phase errors. This is empirical verification, not a proof of zero underlying error probability.

## 2. Evidence ledger

### 2.1 893-qubit fallback

From `docs/dqi/hybrid6-guard893-official-verification.md`:

- (Q=893).
- Static Toffoli count: 482,802.
- Operations: 63,176,209.
- Circuit SHA256: `fb2da4f299c4d41e421e5e57d07915599617291ab1c41d4e0fcefa6db1f2079c`.
- Three official verifier salts (empty, `s1`, `s2`), each 102,400 shots.
- Aggregate: 307,200 shots, zero observed value errors, zero observed phase errors.
- The dossier explicitly does not claim leaderboard optimality or mathematical zero error probability.

### 2.2 892-qubit approximate-carry candidate

From `kaggle/dqi/frontier892/README.md`:

- (Q=892).
- Static Toffolis: 482,341.
- Mean Toffoli: approximately 407,005.
- The documented implementation uses partial marker tests for some carry predicates:
  `POLE_BITS = {10: 12, 11: 12, 12: 16, 13: 20, 14: 22}`.
- The README records a Kaggle draw with two failing shots and score 23.93, versus no failures and score 23.97677 for the 893 candidate.

### 2.3 892-qubit exact-pole experiment

From `kaggle/dqi/frontier892-exact/README.md`:

- Circuit SHA256: `4b665d08ed9d1ec720a956652a460e4caa6dea5d5ff7cecac02c6e08149b5e60`.
- (Q=892), static Toffoli 482,379, 63,172,710 operations.
- Full 24-bit marker predicate was used for the carry test.
- Empty salt: 0 value / 0 phase errors.
- `s1`: 1 value / 0 phase errors.
- `s2`: 0 value / 0 phase errors.
- Therefore exactness of this local carry predicate is **not** sufficient to establish exactness of the full transformation.

## 3. Logical audit: where the current 892 proof stops

The current 892 README documents five distinct transformations. They must be audited separately; combining them under the label “892 exact” hides the actual proof obligations.

### A. P6 measurement and reconstruction

The implementation measures the P6 pole into a classical bit, frees the pole qubit, reconstructs a pole later from a zero-test on a marker, and uses a controlled-Z correction.

This is a measurement-based uncomputation pattern. It must be proved against the precise semantics of the circuit IR and the verifier. In particular, establish:

1. which computational-basis predicate is measured;
2. whether the measured bit is retained and correlated with later data;
3. the exact phase introduced by measurement and the CZ repayment;
4. that the reconstructed predicate equals the original predicate on every admitted input, not merely on sampled error patterns;
5. that all temporary qubits are returned to (|0\rangle) and all classical bits are consumed consistently.

A truth-table test over all 24-bit markers is feasible for a single predicate, but it does not replace a proof of the complete controlled phase and uncomputation sequence.

### B. Skipped P7/P8 pole branches

The documented structural claim is

\[
P_g=1 \iff (w\text{ odd})\land(w\le 2g-1).
\]

The README describes this as observed in a 102,400-shot probe. A finite sample does not prove the biconditional for every valid input. If the identity follows from the decoder's algebraic invariants, those invariants and the derivation must be written down and checked against the exact source representation.

Until then, skipping groups 7 and 8 is a heuristic omission, not a theorem.

### C. Omitted fold zero flags F18–F20

The recorded rule is

\[
F_j=1 \iff w\le 32-j
\]

with an additional parity condition, checked in the repository only for weights 10–35. That finite range audit is useful evidence but does not prove the rule on all legal decoder states. The proof must derive the fold invariant and show that the omitted flags are identically zero on the full reachable state space. If they are not identically zero, their effect must be computed and uncomputed exactly rather than omitted.

### D. Partial marker carry tests

A partial marker test can have false positives whenever the uninspected marker bits violate the full zero predicate. The full 24-bit exact-pole experiment removes this particular approximation. It does not repair B or C.

### E. 892-qubit guard and altered schedule

A resource guard is not a correctness argument. The builder's peak-live-qubit count, allocation/free discipline, and the semantics of each modified schedule point must be checked independently. The final circuit must preserve the reference decoder's output and phase on every valid input.

## 4. A precise acceptance theorem to target

Let (D_{\mathrm{ref}}) be the reference decoder transformation and (D_{892}) the proposed 892-qubit circuit. Let (\mathcal H_{\mathrm{in}}) be the full legal input subspace and let (A) denote all ancillas.

The required functional statement is not merely agreement on sampled bitstrings. We need an exact relation of the form

\[
D_{892}(|x\rangle|0_A\rangle)
=
e^{i\theta(x)}
D_{\mathrm{ref}}(|x\rangle)|0_A\rangle
\qquad \forall |x\rangle\in\mathcal H_{\mathrm{in}},
\]

where the phase (e^{i\theta(x)}) is either identically 1 or is explicitly shown to be a harmless global phase on the relevant subspace. If relative phases depend on (x), they are not harmless.

For coherent correctness, extend the equality by linearity to arbitrary superpositions in (\mathcal H_{\mathrm{in}}). If the competition verifier defines a narrower classical-input contract, state that contract explicitly and prove exactly that contract; do not silently claim a stronger unitary equivalence.

The resource statement is separate:

\[
Q_{\max}(D_{892})\le 892,
\]

with all allocated quantum ancillas released and all required classical outputs valid. Only after both functional correctness and resource accounting pass should the official score be compared.

## 5. Analytical route to an exact 892 candidate

The safest strategy is not to delete a rare branch. It is to preserve its exact semantics while changing its storage lifetime.

### Step 1 — classify each temporary predicate

For every predicate (p=f(x)), record:

- source register (x);
- exact Boolean function (f);
- first and last use;
- whether it controls a bit flip, phase, swap, or branch;
- whether (x) remains unchanged until the last use;
- whether (f(x)) can be recomputed at the point of use;
- exact uncomputation procedure and phase effect.

This creates a dependency/liveness graph. Two predicates may share one physical ancilla only if their live intervals do not overlap and the first predicate is exactly uncomputed before the second is written.

### Step 2 — restore omitted branches exactly

Do not skip P7/P8 or F18–F20 on the basis of rarity. First reintroduce their exact computation and use as a correctness control. Then seek a lower-peak schedule:

- compute predicate;
- perform its controlled operation;
- uncompute predicate immediately;
- reuse the same ancilla for the next predicate.

This trades additional Toffoli depth for lower peak (Q), without changing the Boolean function.

### Step 3 — prove or replace P6 measurement-based uncomputation

Treat P6 separately. Compare the measurement-based construction with a coherent compute/use/uncompute implementation. The former is admissible only if its semantics are proven under the exact circuit model and verifier contract. The latter is the reference-safe control. A measured classical bit is not automatically equivalent to a coherent ancilla.

### Step 4 — exact carry recurrence

For each carry transition, prove the recurrence symbolically from the marker encoding. If the exact recurrence is

\[
P_{g-1}=P_g\land [M_g=0],
\]

then implement the full zero test unless a derived invariant proves some marker coordinates are fixed on every reachable state. A restricted-bit test is acceptable only after proving the omitted coordinates are logically redundant on the reachable set.

### Step 5 — optimise the field multiplier independently

For the quadratic tower (GF(4096)=GF(64)[u]/(u^2+Tu+N)), write (x=a+bu), (y=c+du). Then

\[
xy=(ac+Nbd)+(ad+bc+Tbd)u.
\]

Karatsuba gives

\[
p=ac,\quad q=bd,\quad r=(a+b)(c+d),
\]

and hence

\[
xy=(p+Nq)+(r+p+(T+1)q)u.
\]

This reduces four base-field products to three algebraic products, but it does **not** automatically reduce reversible Toffoli count. The implementation must account for:
- reversible input linear maps (a+b), (c+d);
- temporary product registers (p,q,r);
- coefficient multiplication by (N) and (T+1);
- output accumulation;
- clean uncomputation of all intermediates.

Compare the exact reversible cost and peak-live-qubit schedule against the existing multiplier. Keep this experiment separate from the pole/flag correctness changes so that any score movement has an attributable cause.

## 6. Where Q6 genuinely enters — and where it does not yet

There are two mathematically different uses of “Q6” in this project:

1. The six-dimensional binary/vector-space and (GF(64)) algebraic representation used as the base field of the quadratic tower.
2. The six-Majorana Clifford representation and its encoded logical qubit.

The first is directly relevant to the decoder's field arithmetic.

The second is a quantum encoding. It is not automatically a replacement for six classical field coordinates or for the decoder's physical work qubits. To use the Majorana logical qubit in the DQI circuit, construct an explicit encoding map (V), then prove gate intertwining:

\[
V G_{\mathrm{logical}} = G_{\mathrm{physical}} V
\]

for every gate used by the proposed arithmetic/decoder block, and prove that ancilla preparation, measurement, and reset preserve the code space. Until this map and gate set exist, the Majorana qubit is a potential encoding/compilation tool, not a demonstrated resource reduction.

The near-term Q6 contribution is therefore rigorous field representation and multiplier optimisation. The Majorana/logical-qubit contribution is a separate, testable extension.

## 7. Score budget

The recorded score model is

\[
S=R(\epsilon_+)Q^2T.
\]

Using the recorded 892 and 893 summaries, if (R) is held fixed, the 892 candidate can tolerate only

\[
\frac{T_{892}}{T_{893}}
<
\left(\frac{893}{892}\right)^2
\approx 1.002244
\]

to retain a lower (Q^2T) cost. This is a relative budget of approximately 0.2244% in (T), not a correctness allowance. The exact score comparison must use the verifier's actual (R) and (T) fields from the same verifier protocol and salt policy.

Correctness is a hard constraint; score optimisation is performed only inside the set of correct circuits.

## 8. Required experiment matrix

Keep the following variants isolated and record the circuit SHA256 for every build:

| Variant | P6 | P7/P8 | F18–F20 | Carry | Purpose |
|---|---|---|---|---|---|
| A: admitted 893 | current reference implementation | retained | retained | reference | correctness fallback |
| B: 892 baseline | measured/reconstructed | skipped | skipped | partial | historical comparison only |
| C: 892 exact-pole | measured/reconstructed | skipped | skipped | full 24-bit | isolates carry approximation |
| D: 892 exact-control | coherent reference first | retained | retained | full exact | test whether schedule/liveness alone reaches 892 |
| E: 892 P6 audit | coherent vs measured proof pair | retained | retained | full exact | isolate measurement semantics |
| F: multiplier ablation | unchanged from D | retained | retained | full exact | measure tower/Karatsuba effect alone |

For each candidate record: build provenance, exact source diff, circuit SHA256, (Q_{\max}), static and mean Toffoli, reaction depth, operations, official verifier status, value errors, phase errors, salt, and shot count.

## 9. Promotion rules

A candidate may be called **EXACT_BUILD** only if:
- every omitted branch/flag is restored or proved unreachable from exact invariants;
- every measurement-based uncomputation has a phase/correctness proof for the verifier contract;
- every ancilla is clean and the output map is exact;
- a complete source-to-circuit provenance record exists.

A candidate may be called **OFFICIAL_EMPIRICAL_PASS** only if the official verifier reports zero value errors and zero phase errors for every required salt, with unchanged circuit SHA256 across runs.

A candidate may replace the 893 fallback only after both gates pass and its official score is computed. A verifier top-level `PASS` with a nonzero error counter does not satisfy this project's stricter promotion rule.

## 10. Immediate next mathematical deliverable

The next implementation should be a **predicate-liveness audit**, not another speculative patch:

1. enumerate P6, P7–P14 and F18–F20 predicates;
2. derive each Boolean function from the source encoding;
3. record all consumers and the earliest safe uncompute point;
4. construct a peak-live-qubit schedule with exact compute/use/uncompute;
5. compare the resulting maximum live qubits with 892.

This directly tests the strongest remaining hypothesis: the missing qubit may be recoverable by exact lifetime scheduling, without dropping rare cases or changing the decoder's mathematical function.

No baseline circuit is modified by this dossier. No PR is merged.
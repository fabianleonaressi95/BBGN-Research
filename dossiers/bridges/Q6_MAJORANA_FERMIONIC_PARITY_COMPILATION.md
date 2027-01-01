# Q6–Majorana fermionic-parity compilation bridge

**Parent:** PR #77, branch `research/q6-dqi-gf64-tower-audit`  
**Status:** algebraic dictionary established; physical/compiler implementation OPEN.  
**Related audit:** `scripts/audits/q6_dqi_shared_parity_synthesis.py`  
**Pinned arithmetic source:** `MaricelPS/verifiable-quantum-compilation`, commit `23cbf3b0ce340474866a2cd66faa0ca5ec6c8639`.

## 1. Scope and precise claim

This dossier gives an exact algebraic encoding of the *linear parity signals* in the 42-term Q6–DQI bilinear multiplier as commuting fermionic occupation-parity observables.

It does **not** identify Q6 with a physical Majorana device, show that braiding implements the multiplier, or claim a topologically protected implementation. The nonlinear AND layer remains a separate resource.

## 2. Fermionic convention

Use two independent banks, (X) and (Y), each containing 12 complex fermionic modes. Thus there are 24 complex modes, equivalently 48 Majorana generators:
[
\gamma_0,\ldots,\gamma_{47},\qquad
\{\gamma_a,\gamma_b\}=2\delta_{ab}.
]
For each mode (j), choose
[
\gamma_{2j}=c_j+c_j^\dagger,\qquad
\gamma_{2j+1}=-i(c_j-c_j^\dagger).
]
With this convention,
[
Z_j=1-2n_j=-i\gamma_{2j}\gamma_{2j+1}.
]
The (Z_j) are Hermitian involutions and commute for distinct modes.

For a 12-bit mask (s\in\mathbb F_2^{12}), define
[
Z_X(s)=\prod_{j:s_j=1}Z_{X,j},\qquad
Z_Y(s)=\prod_{j:s_j=1}Z_{Y,j}.
]
On an occupation basis state labelled by bit strings (x,y\in\mathbb F_2^{12}),
[
Z_X(s)|x\rangle=(-1)^{s\cdot x}|x\rangle,
\quad
Z_Y(t)|y\rangle=(-1)^{t\cdot y}|y\rangle.
]
Therefore the Boolean parity bits represented by the Q6 linear forms are exactly
[
b_X(s)=\frac{I-Z_X(s)}2=s\cdot x\pmod 2,
\quad
b_Y(t)=\frac{I-Z_Y(t)}2=t\cdot y\pmod 2
]
on the computational/occupation basis.

Every such observable is a product of disjoint-pair Majorana bilinears. All these parity observables commute, including between the two independent banks.

## 3. Meaning of the shared XOR-DAG

A shared XOR-DAG node with mask (s=a\oplus b) represents
[
Z_X(s)=Z_X(a)Z_X(b)
]
(and analogously in the (Y) bank), because the occupation-parity generators commute and square to identity. Thus common subexpressions in the classical parity network have an exact commuting-observable counterpart.

The current greedy audit reports, for the 42 bilinear terms:

| Bilinear form | Independent parity preparation + unpreparation | Shared XOR-DAG compute + uncompute | Estimated clean parity ancillas |
|---|---:|---:|---:|
| `MUL_TK_K` | 728 CNOT | 314 CNOT | 124 |
| `MUL_KK_K` | 840 CNOT | 356 CNOT | 136 |

These are the values printed by focused GitHub Actions run `53104340427` (job `164444110049`), whose shared-parity step completed successfully. The CNOT figures are the audit's linear parity-network model, not a compiled Majorana-gate count. Ancillas are abstract clean parity-signal workspaces, not asserted to be physical Majorana zero modes.

## 4. Nonlinear AND is not supplied by the parity dictionary

For two commuting parity bits (b_X(s)) and (b_Y(t)), the joint-one projector is
[
\Pi_{11}(s,t)=b_X(s)b_Y(t)
=\frac{(I-Z_X(s))(I-Z_Y(t))}{4}.
]
This gives an exact operator expression for each Boolean AND leaf on occupation-basis inputs.

However, a reversible multiplier must compute, preserve, combine, and uncompute these nonlinear values. A projector identity alone is not a gate implementation. In particular:

- Majorana bilinear braids in the standard idealized model generate Clifford operations; they do not automatically provide the required Toffoli/AND action.
- A measurement-based implementation would need a fully specified parity-measurement protocol, ancilla preparation, feed-forward, and correction rules.
- A unitary implementation would need an explicit non-Clifford resource or interaction model.
- The current XOR-DAG estimate does not include these costs, measurement depth, routing, error correction, or physical-qubit overhead.

Consequently, the exact parity-observable dictionary is established, while a Majorana realization of the full 42-AND multiplier remains OPEN.

## 5. Proposed next compiler experiment

A meaningful next comparison should keep the nonlinear layer fixed and compile only the parity interface in two ways:

1. Independent parity extraction for every bilinear term.
2. Shared parity extraction using the greedy XOR-DAG, with explicit lifetime and uncomputation of each parity ancilla.

For each candidate, record:
[
(\text{parity measurements},\text{clean ancillas}_{\max},
\text{non-Clifford resources},\text{measurement rounds},
\text{feed-forward depth},\text{logical error budget}).
]
The compiler must verify the complete reversible truth table, not merely the parity eigenvalues.

A useful first target is a small exact instance (e.g. 3 or 4 modes per bank) before attempting the full 12+12-mode multiplier. This will expose whether shared parity signals reduce total measurement/ancilla cost after their lifetimes and uncomputation are included.

## 6. Evidence labels

- **EXACT_CERTIFICATE (algebraic):** (Z_X(s)) and (Z_Y(t)) reproduce the Q6 linear parity forms on occupation-basis states; their products implement XOR of masks and all such observables commute.
- **PASS (software audit):** shared XOR-DAG estimator completed in CI run `53104340427`; focused suite: 42 tests and 72 subtests passed.
- **NUMERIC / HEURISTIC:** 728→314 and 840→356 CNOT parity-network estimates, with 124 and 136 abstract clean ancillas respectively.
- **OPEN:** physical Majorana encoding, parity-measurement schedule, non-Clifford AND realization, fault-tolerant overhead, and full compiled comparison.
- **NOT CLAIMED:** Majorana braiding advantage, quantum advantage, topological protection of the full multiplier, or reduction in physical qubits.

## 7. Reproducibility

- [Shared-parity XOR-DAG audit](../../scripts/audits/q6_dqi_shared_parity_synthesis.py)
- [PR #77](https://github.com/fabianleonaressi95/BBGN-Research/pull/77)
- [Pinned upstream tower emitter](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/tower.py)


## 8. Exact parity-observable reuse audit (new)

Added `scripts/audits/q6_dqi_majorana_parity_reuse.py` and wired it into
`.github/workflows/bbgn-focused-reproducibility.yml`.

For each 42-term bilinear representation, the audit compares 84 independent
requests (one X-bank and one Y-bank parity request per AND term) with the
number of distinct masks in each bank. A repeated mask denotes the same
commuting occupation-parity observable and can be measured once in a
destructive occupation-basis evaluation, with its classical result reused by
all consuming AND terms.

The script exhaustively checks every distinct parity observable on all 4096
occupation strings in its bank, and checks all four joint parity outcomes for
each of the 42 AND projectors. It also reports the Majorana-string weight
(2 times the Hamming weight of the Q6 mask) for each distinct observable.

**Interpretation boundary:** this reuse is valid for destructive,
occupation-basis parity measurement followed by classical post-processing.
It is not a coherent/reversible multiplier: measurement collapses the
occupation-basis input, and classical post-processing does not preserve the
quantum input/output map. The audit does not price a physical multi-Majorana
measurement gadget, ancilla preparation, feed-forward, fault tolerance, or
hardware depth. Commutation alone does not prove a one-round physical schedule.

CI run is pending at the time of this dossier update; no PASS is claimed until
the new job completes.


### Result of the exact audit (CI run 53104945331, step 10)

The negative result is decisive for this reuse hypothesis:

| Representation | Independent X/Y requests | Distinct commuting observables | Reuse |
|---|---:|---:|---:|
| `MUL_TK_K` | 84 | 84 | 0 |
| `MUL_KK_K` | 84 | 84 | 0 |

All 84 masks are distinct across the two banks in each representation. Therefore **there is no reduction in the number of parity measurements by deduplicating identical Majorana parity observables**. The exhaustive eigenvalue checks (4096 occupation states per distinct mask) and all 42 four-outcome AND-projector truth tables passed.

The Majorana-string weights (number of Majorana generators in each product) were reported by CI:
- `MUL_TK_K`: X counts by weight `{2:2, 4:7, 6:7, 8:8, 10:3, 12:3, 14:4, 16:6, 18:2}`; Y counts `{2:2, 6:2, 8:1, 10:10, 12:12, 14:6, 16:6, 18:2, 20:1}`.
- `MUL_KK_K`: X and Y each have `{2:2, 6:2, 8:1, 10:10, 12:12, 14:6, 16:6, 18:2, 20:1}`.

**Consequence:** the prior XOR-DAG CNOT reductions (728→314 and 840→356) concern reversible linear parity-network synthesis, not reuse of duplicate measured observables. The measurement-deduplication route yields zero savings and is rejected. The remaining meaningful route is coherent parity-network scheduling/liveness and its ancilla/depth trade-off, while separately accounting for the 42 nonlinear AND resources.


## 9. Lifetime-aware coherent parity-DAG scheduler

Added `scripts/audits/q6_dqi_majorana_liveness_schedule.py` and a dedicated
focused-CI step. Unlike the earlier all-at-once estimate, this script makes
the greedy XOR DAG explicit as reversible CNOT nodes and schedules the 42
bilinear leaves in several deterministic orders (natural, reverse, and cyclic
rotations).

For each AND/Toffoli leaf it:
1. recursively computes the two required parity outputs into clean ancillas;
2. applies one abstract Toffoli (the nonlinear layer is fixed at 42);
3. decrements each parity node's remaining-consumer count;
4. uncomputes dead XOR nodes in reverse dependency order as soon as their last
   consumer is gone;
5. recomputes a shared node if a later output needs it after it was cleaned,
   charging those extra CNOTs.

The script first certifies the exact GF(2) mask of every emitted output against
the source form. It reports compute CNOTs, uncompute CNOTs, recomputation count,
peak live clean parity ancillas, and the unchanged Toffoli count. It compares
the peak with an independent in-place parity-accumulation baseline (zero
*clean parity ancillas* in that abstract model); this is a resource trade-off,
not a hardware-equivalent comparison.

**Evidence status:** scheduler step and complete focused job passed in CI run
`53105319968` (job `164447137887`); numerical results are recorded in Section 10.

**Limits:** this is a logical reversible CNOT/Toffoli schedule. It does not
compile a physical Majorana multi-parity measurement, supply a non-Clifford
Toffoli realization, or estimate routing, error correction, hardware depth,
or physical qubits.


## 10. Lifetime-aware scheduler results — CI PASS

GitHub Actions run `53105319968`, job `164447137887`, completed successfully.
The scheduler step passed, the GF(2) output-mask certificates held, and the
focused regression suite finished with **42 tests and 72 subtests passed**.

| Representation | Fixed Toffoli leaves | Independent parity CNOT estimate | Shared-DAG parity CNOT (compute + uncompute) | Peak live clean parity ancillas, best tested order | Peak, worst tested order |
|---|---:|---:|---:|---:|---:|
| `MUL_TK_K` | 42 | 728 | 314 (157 + 157) | 40 | 47 |
| `MUL_KK_K` | 42 | 840 | 356 (178 + 178) | 42 | 56 |

The scheduler tested **43 deterministic orders** for each representation
(natural order, reverse order, and cyclic rotations). In the best tested order,
no XOR node had to be recomputed. The nonlinear count remained exactly 42.

**Interpretation:** relative to the all-at-once shared-DAG estimate, lifetime
management lowers the observed peak from 124 to 40 clean parity ancillas for
`MUL_TK_K`, and from 136 to 42 for `MUL_KK_K`, without increasing the
parity CNOT totals in the best tested schedules. The tested order sensitivity
is visible in the worst peaks (47 and 56 respectively).

These figures are **NUMERIC / HEURISTIC logical-circuit estimates**, not
compiled hardware costs. The independent baseline uses in-place parity
accumulation and therefore zero *clean parity ancillas* in this abstract
model; it is not a hardware-equivalent comparison. CNOT counts cover only
the reversible linear parity network. The 42 Toffoli leaves are abstract
fixed nonlinear operations; this audit does not implement them with Majorana
braiding or a physical non-Clifford gadget.

**Still OPEN:** globally optimal ordering, depth optimization, physical
Majorana parity measurement, non-Clifford realization, routing, fault-tolerant
overhead, and end-to-end DQI decoder compilation or score improvement.


## 11. Expanded parity-leaf order search

The lifetime-aware scheduler supplements the 43 structured orders with
**4,096 seeded random permutations** of the 42 nonlinear leaves for each
representation: **4,139 candidate orders per representation**. The seed is
fixed (`20270101 + term_count`) so CI runs are reproducible. Every candidate
is checked to be a permutation of all leaves; exact GF(2) output-mask checks
and reversible uncomputation invariants remain active.

The objective is lexicographic: minimize peak live clean parity ancillas,
then total parity CNOTs, then recomputation count. The focused CI run
`53105635156` (job `164448066355`) passed, including 42 tests and 72
subtests. The best observed results were:

| Representation | Candidate orders | Best peak clean parity ancillas | Worst tested peak | Parity CNOTs | Toffoli leaves | Recomputed XOR nodes |
|---|---:|---:|---:|---:|---:|---:|
| `MUL_TK_K` | 4,139 | 40 | 57 | 314 (157 + 157) | 42 | 0 |
| `MUL_KK_K` | 4,139 | 38 | 64 | 356 (178 + 178) | 42 | 0 |

For `MUL_KK_K`, the random-order search improves the best structured-order
peak from 42 to 38 clean parity ancillas, with unchanged parity CNOT total
and no XOR recomputation. For `MUL_TK_K`, the best peak remains 40. These
are observed heuristic minima, not global optima.

**Evidence boundary:** these are NUMERIC / HEURISTIC logical-circuit
estimates. The baseline uses in-place parity accumulation and is not a
hardware-equivalent comparison. CNOT counts cover only the reversible linear
parity network; the 42 Toffoli leaves remain abstract nonlinear operations.
No physical Majorana implementation, backend compilation, routing, fault-
tolerant overhead, or end-to-end DQI decoder improvement is established.
The broader bridge-audit workflow was still running when these focused
results were recorded.


## 12. Deterministic pair-swap refinement of parity-leaf order

The seeded permutation search is followed by a local-search pass over the 12
best-ranked candidate orders. For each start, the optimizer evaluates every
pairwise swap of the 42 nonlinear leaves, accepts the lexicographically best
strict improvement (peak live clean parity ancillas, parity CNOT total,
recomputed XOR nodes), and repeats for at most three passes. It records the
number of evaluated swaps and starts that terminate at a pair-swap local
optimum. Ties are resolved deterministically by the leaf-order tuple.

The search is reproducible and asserts that its result is no worse under the
same objective than the best of the original 4,139 candidate orders. This is
a local heuristic: it does not explore arbitrary multi-leaf permutations
exhaustively and cannot certify a global optimum.

**Evidence status:** implementation added on branch
`research/q6-dqi-parity-swap-refinement`; CI results pending. No ancilla
improvement is claimed until the workflow passes and reports the measured
results. All previous limitations remain: abstract CNOT/Toffoli model only,
with no physical Majorana gadget, backend compilation, routing, or
end-to-end decoder claim.


## 13. Single-leaf insertion-neighborhood refinement

The pair-swap search is extended with a deterministic insertion neighborhood.
For each seed order, every ordered pair of distinct positions is evaluated:
one nonlinear leaf is removed and reinserted at the destination position.
The optimizer accepts the best strict lexicographic improvement under the
existing objective (peak live clean parity ancillas, parity CNOT total,
recomputed XOR nodes), with the leaf-order tuple as deterministic tie-break.

Seeds comprise the best pair-swap-refined order plus the 12 best orders from
the original 4,139-order scan. Each seed receives at most two best-improvement
passes. The implementation counts all schedule evaluations, deduplicates
identical seeds, and asserts that the insertion result is no worse than both
the pair-swap result and the original scan minimum.

This is a larger local neighborhood than pair swaps, but still not an
exhaustive search over all permutations and not a global-optimality
certificate.

**Evidence status: focused CI PASS.** GitHub Actions run
`53112121996` completed successfully: the scheduler ran and the focused
regression suite reported **42 tests and 72 subtests passed**. The broader
bridge-audit workflow is not used as a gate for this scheduling experiment.

The deterministic search evaluated 43,050 insertion schedules per
representation. For `MUL_TK_K`, the best peak remained **33** clean parity
ancillas (from 33 after pair-swap refinement); 1 start reached a single-leaf
insertion local optimum. For `MUL_KK_K`, the focused run recorded a best
peak of **30** (the prior pair-swap result was 34); 7 starts reached a
single-leaf insertion local optimum. In both representations the parity
CNOT totals remained **314** and **356**, respectively, with **42 abstract
Toffoli leaves** and **zero XOR recomputations**. The insertion search
evaluated 43,050 schedules per representation; pair-swap refinement had
evaluated 30,135 schedules for `MUL_TK_K` and 24,108 for `MUL_KK_K`.

These are NUMERIC / HEURISTIC results for a deterministic local search, not
a global-optimality certificate. The bridge-audit workflow was still
in progress when this focused result was recorded. All previous evidence
limits remain: logical reversible CNOT/Toffoli scheduling only, abstract
Toffoli leaves, and no physical Majorana gadget, backend compilation,
routing, fault-tolerant overhead, or end-to-end DQI decoder gain.


## 14. Contiguous two-leaf insertion neighborhood

The single-leaf insertion refinement is extended with a deterministic
block-relocation neighborhood. Each candidate removes a contiguous block
of two adjacent nonlinear leaves and reinserts that block at every distinct
position in the shortened order. The objective and deterministic tie-break
are unchanged: peak live clean parity ancillas, total parity CNOTs,
recomputed XOR nodes, then the leaf-order tuple.

The search starts from the best single-leaf insertion order and the three
best orders from the original seeded scan. Each start receives at most two
best-improvement passes. Identical starts are deduplicated; the implementation
counts schedule evaluations and starts terminating at a block-insertion
local optimum. It asserts that the result is no worse than the single-leaf
insertion result, the pair-swap result, or the original 4,139-order scan.

**Evidence status: focused CI PASS.** GitHub Actions run
`53112452389` completed successfully; the focused regression suite reported
**42 tests and 72 subtests passed**. The bridge-audit workflow is not used as
a gate for this scheduling experiment.

The two-leaf block search evaluated **11,480** schedules for
`MUL_TK_K` and **13,120** for `MUL_KK_K`. It did not improve the
single-leaf insertion result: the best peaks remained **33** and **30**
clean parity ancillas, respectively. The parity CNOT totals remained
**314** and **356**, with 42 abstract Toffoli leaves and zero XOR
recomputations. One `MUL_TK_K` start and two `MUL_KK_K` starts reached
block-insertion local optima.

This is a bounded local-search result, not an exhaustive permutation search
or global-optimality proof. The model still contains abstract Toffoli leaves
and does not implement a physical Majorana measurement or non-Clifford
gadget, backend compilation, routing, fault-tolerant overhead, or end-to-end
DQI decoder gain.


## 15. Contiguous three-leaf insertion neighborhood

The block-relocation search now evaluates both contiguous blocks of length
two and length three, using the same seed set, two best-improvement passes,
lexicographic resource objective, deterministic order tie-break, and exact
scheduler invariants. This tests a wider local neighborhood while keeping
the nonlinear leaf set and all logical resource assumptions fixed.

The implementation also reports the single-leaf insertion result separately
from the block-refined result, avoiding ambiguity when comparing successive
search neighborhoods. **Evidence status: focused CI PASS.** GitHub Actions run
`53112868490`, job `164470487065`, completed successfully. The focused
regression suite reported **42 tests and 72 subtests passed**.

With contiguous block lengths two and three enabled, the scheduler evaluated
**22,400** block-relocation schedules for `MUL_TK_K` and **25,600** for
`MUL_KK_K`. The best peaks remained **33** and **30** clean parity
ancillas, respectively: no improvement over the single-leaf insertion
results. Parity CNOT totals remained **314** and **356**, with 42 abstract
Toffoli leaves and zero XOR recomputations. One `MUL_TK_K` start and two
`MUL_KK_K` starts reached block-search local optima.

The CI output reports the combined length-two/length-three neighborhood;
it does not isolate a separate length-three-only optimum. Therefore the
supported conclusion is that this combined neighborhood did not improve
the best known schedules. The result remains NUMERIC / HEURISTIC, not a
global-optimality certificate. The 42 Toffoli leaves remain abstract; no
physical Majorana protocol, backend compilation, routing, fault-tolerant
overhead, or end-to-end DQI decoder gain is established.

**Limits:** this remains a deterministic local heuristic. It is not a
global-optimality proof, does not exhaust all permutations, and does not
change the abstract 42-Toffoli nonlinear layer into a physical Majorana
protocol. No compiled depth, routing, fault-tolerant qubit count, or
end-to-end decoder score is inferred.


## 16. Contiguous four-leaf insertion neighborhood

The next bounded refinement extends the deterministic block-relocation
neighborhood to contiguous block lengths two, three, and four. It retains
the same seeds, two best-improvement passes, lexicographic objective,
deterministic tie-break, exact GF(2) mask checks, and clean-uncomputation
invariant. The report continues to expose the single-leaf insertion result
separately from the block-refined result.

**Evidence status: focused CI PASS.** GitHub Actions run
`53113222803`, job `164471597438`, completed successfully. The focused
regression suite reported **42 tests and 72 subtests passed**.

With contiguous block lengths two, three, and four enabled, the scheduler
evaluated **32,774** block-relocation schedules for `MUL_TK_K` and
**37,456** for `MUL_KK_K`. The best peaks remained **33** and **30**
clean parity ancillas, respectively: no improvement over the single-leaf
insertion results. Parity CNOT totals remained **314** and **356**, with
42 abstract Toffoli leaves and zero XOR recomputations. One `MUL_TK_K`
start and two `MUL_KK_K` starts reached block-search local optima.

The CI output reports the combined length-two/three/four neighborhood; it
does not isolate a separate length-four-only optimum. The supported
conclusion is that this combined neighborhood did not improve the best
known schedules. This remains NUMERIC / HEURISTIC, not a global-optimality
certificate.

**Limits:** logical reversible CNOT/Toffoli scheduling only. The 42 Toffoli
leaves remain abstract; no physical Majorana measurement protocol,
non-Clifford implementation, backend compilation, routing, fault-tolerant
overhead, or end-to-end DQI score is claimed.


## 17. Contiguous five-leaf insertion neighborhood

The next bounded refinement extends the deterministic block-relocation
neighborhood to contiguous block lengths two, three, four, and five. It
retains the same seed set, two best-improvement passes, lexicographic
resource objective, deterministic order tie-break, exact GF(2) mask
certificates, and clean-uncomputation invariant. The script reports the
single-leaf insertion result separately from the combined block-refined
result.

**Evidence status: focused CI PASS.** GitHub Actions run
`53113720864`, job `164473122097`, completed successfully. The focused
regression suite reported **42 tests and 72 subtests passed**.

With contiguous block lengths two, three, four, and five enabled, the
scheduler evaluated **42,616** block-relocation schedules for `MUL_TK_K`
and **48,704** for `MUL_KK_K`. The best peaks remained **33** and **30**
clean parity ancillas, respectively: no improvement over the single-leaf
insertion results. Parity CNOT totals remained **314** and **356**, with
42 abstract Toffoli leaves and zero XOR recomputations. One `MUL_TK_K`
start and two `MUL_KK_K` starts reached block-search local optima.

The CI output reports the combined length-two/three/four/five neighborhood;
it does not isolate a separate length-five-only optimum. The supported
conclusion is that this combined neighborhood did not improve the best
known schedules. This remains NUMERIC / HEURISTIC, not a global-optimality
certificate.

**Limits:** logical reversible CNOT/Toffoli scheduling only. The 42 Toffoli
leaves remain abstract; no physical Majorana measurement protocol,
non-Clifford implementation, backend compilation, routing, fault-tolerant
overhead, or end-to-end DQI score is claimed.


## 18. Contiguous six-leaf insertion neighborhood

The next bounded refinement extends the deterministic block-relocation
neighborhood to contiguous block lengths two, three, four, five, and six.
It retains the same seed set, two best-improvement passes, lexicographic
resource objective, deterministic order tie-break, exact GF(2) mask
certificates, and clean-uncomputation invariant. The single-leaf insertion
result remains reported separately from the combined block-refined result.

**Evidence status: focused CI PASS.** GitHub Actions run
`53113967608`, job `164473909192`, completed successfully. The focused
regression suite reported **42 tests and 72 subtests passed**. The bridge
audit also completed successfully in run `53113967616`; it is not used as
a gate for the scheduling experiment.

With contiguous block lengths two, three, four, five, and six enabled, the
scheduler evaluated **51,940** block-relocation schedules for `MUL_TK_K`
and **59,360** for `MUL_KK_K`. The best peaks remained **33** and **30**
clean parity ancillas, respectively: no improvement over the best
single-leaf insertion results. Parity CNOT totals remained **314** and
**356**, with 42 abstract Toffoli leaves and zero XOR recomputations. One
`MUL_TK_K` start and two `MUL_KK_K` starts reached block-search local
optima.

The CI output reports the combined length-two through length-six
neighborhood; it does not isolate a separate length-six-only optimum.
The supported conclusion is that this combined neighborhood did not
improve the best known schedules. This remains NUMERIC / HEURISTIC, not a
global-optimality certificate. The PR was merged into
`research/q6-dqi-parity-block5-insertion-search` by the repository owner
(commit `169b3288d34373a04c5f41db6b59e78cff1b2259`); no merge into `main`
is implied.

**Limits:** NUMERIC / HEURISTIC logical scheduling only. The 42 Toffoli
leaves remain abstract; this bounded local search is not a global-optimality
proof and does not establish a physical Majorana measurement protocol,
non-Clifford implementation, backend compilation, routing, fault-tolerant
overhead, or end-to-end DQI score.


## 19. Contiguous seven-leaf insertion neighborhood

The next bounded refinement extends the deterministic block-relocation
neighborhood to contiguous block lengths two, three, four, five, six, and
seven. It retains the same seed set, two best-improvement passes,
lexicographic resource objective, deterministic order tie-break, exact
GF(2) mask certificates, and clean-uncomputation invariant. The
single-leaf insertion result remains reported separately from the combined
block-refined result.

**Evidence status: focused CI PASS.** GitHub Actions run
`53115013200`, job `164477195256`, completed successfully. The focused
regression suite reported **42 tests and 72 subtests passed**. The bridge
audit also completed successfully in run `53115013269`; it is not used as
a gate for the scheduling experiment.

With contiguous block lengths two through seven enabled, the scheduler
evaluated **60,760** block-relocation schedules for `MUL_TK_K` and
**69,440** for `MUL_KK_K`. The best peaks remained **33** and **30**
clean parity ancillas, respectively: no improvement over the best
single-leaf insertion results. Parity CNOT totals remained **314** and
**356**, with 42 abstract Toffoli leaves and zero XOR recomputations. One
`MUL_TK_K` start and two `MUL_KK_K` starts reached block-search local
optima.

The CI output reports the combined length-two through length-seven
neighborhood; it does not isolate a separate length-seven-only optimum.
The supported conclusion is that this combined neighborhood did not
improve the best known schedules. This remains NUMERIC / HEURISTIC, not a
global-optimality certificate.

**Limits:** NUMERIC / HEURISTIC logical scheduling only. The 42 Toffoli
leaves remain abstract; this bounded local search is not a global-optimality
proof and does not establish a physical Majorana measurement protocol,
non-Clifford implementation, backend compilation, routing, fault-tolerant
overhead, or end-to-end DQI score.



## 20. Contiguous eight-leaf insertion neighborhood

The next bounded refinement extends the deterministic block-relocation
neighborhood to contiguous block lengths two, three, four, five, six, seven,
and eight. It retains the same seed set, two best-improvement passes,
lexicographic resource objective, deterministic order tie-break, exact
GF(2) mask certificates, and clean-uncomputation invariant. The
single-leaf insertion result remains reported separately from the combined
block-refined result.

**Evidence status: focused CI PASS.** GitHub Actions focused run
`53115805334`, job `164479672758`, completed successfully. The focused
regression suite reported **42 tests and 72 subtests passed**.

With contiguous block lengths two through eight enabled, the scheduler
evaluated **69,090** block-relocation schedules for `MUL_TK_K` and
**78,960** for `MUL_KK_K`. The best peaks remained **33** and **30**
clean parity ancillas, respectively; parity CNOT totals remained **314**
and **356**; the nonlinear layer remains 42 abstract Toffoli leaves with
zero XOR recomputations. Thus the expanded neighborhood produced **no
improvement** over the best known schedules. One `MUL_TK_K` start and
two `MUL_KK_K` starts reached block-search local optima.

The CI output reports the combined length-two through length-eight
neighborhood; it does not isolate a separate length-eight-only optimum.
This remains NUMERIC / HEURISTIC, not a global-optimality certificate.

**Limits:** NUMERIC / HEURISTIC logical scheduling only. The 42 Toffoli
leaves remain abstract. This bounded local search is not a
global-optimality proof and does not establish a physical Majorana
measurement protocol, non-Clifford implementation, backend compilation,
routing, fault-tolerant overhead, or end-to-end DQI score.


## 21. Iterated perturbation and insertion descent

The next search changes strategy rather than extending contiguous block
lengths. Starting from the best length-eight block-refined order, it creates
eight deterministic perturbations using one through six pair swaps, then
runs the existing best-improvement single-leaf insertion descent (two
passes) from each perturbed order. The incumbent is retained, so this
procedure cannot worsen the recorded objective. Random seed: 20270109.

**Evidence status: PASS — focused reproducibility CI.** Workflow
53116112281, job 164480641915, completed successfully: 42 tests and 72
subtests passed. The scheduler output is unchanged from the incumbent:
- MUL_TK_K: 33 peak clean parity ancillas, 314 parity CNOTs, 42 abstract
  Toffoli leaves, zero XOR recomputations.
- MUL_KK_K: 30 peak clean parity ancillas, 356 parity CNOTs, 42 abstract
  Toffoli leaves, zero XOR recomputations.

The perturbation phase evaluated 27,552 insertion candidates for MUL_TK_K
and 25,830 for MUL_KK_K. Four of eight perturbed starts (MUL_TK_K) and two
of eight (MUL_KK_K) reached a local optimum. Neither variant improved the
prior length-2–8 block-insertion incumbent. This closes this bounded
multi-start experiment with no resource improvement; it does not establish
a global optimum.

**Limits:** NUMERIC / HEURISTIC logical scheduling only. The 42 Toffoli
leaves remain abstract. This search does not establish a physical Majorana
measurement protocol, non-Clifford implementation, backend compilation,
routing, fault-tolerant overhead, or end-to-end DQI score.

## 22. Aligning the parity schedule with the Kaggle DQI objective

The official DQI loss is
\[
R(\epsilon_+)\,Q^2T,
\]
where \(Q\) is the total peak qubit count and \(T\) is the mean Toffoli count per shot. CNOT count is not an explicit term in this loss. The competition's evaluation page is the authority for the metric:
https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/overview/evaluation

This changes how the parity-DAG experiment should be interpreted.

- The scheduler in this dossier models XOR-parity nodes and their clean-ancilla lifetimes. It does **not** emit a kickmix circuit, compute the complete decoder's peak \(Q\), or run the official DQI verifier.
- Its objective tuple (peak parity-DAG ancillas, parity CNOTs, recomputations) is a local scheduling heuristic, not the Kaggle loss.
- The reported 33 / 30 parity-DAG ancillas and 314 / 356 parity CNOTs leave the 42 abstract Toffoli leaves unchanged. The perturbation search did not improve those results.
- The companion source-level multiplier audit also describes an in-place parity preparation model with zero *additional parity-DAG ancillas*. It estimates CNOT work for that model, but does not yet emit or verify a kickmix circuit. The AND-target scratch used to accumulate each bilinear term is a separate resource and must be counted by an actual emitter.

Because CNOTs are not directly priced, trading extra parity CNOTs for extra live qubits is not automatically beneficial. If the in-place model is implemented with the same 42 Toffolis, correct MBU cleanup, and no additional peak qubits beyond its shared AND scratch, it dominates a shared-DAG variant that adds 30 or 33 simultaneously live parity ancillas. This is a **conditional cost conclusion**, not a circuit PASS: the in-place schedule still needs an exact kickmix implementation and official verifier run.

**Decision:** stop extending the 30 / 33-ancilla local search for Kaggle purposes. Preserve it as a CNOT-saving logical schedule result only. The competition-facing work must now optimize the complete DQI decoder's measured \(R(\epsilon_+)Q^2T\), with all ancillas, phase corrections, and failure statistics included.

**Next required artifact:** a kickmix DQI candidate generator and an official-verifier report. The current repository contains field/bilinear audits and local scheduling models, but no complete DQI `.kmb`/`.kmx` generator or official verifier assets.

No Kaggle score is claimed here.
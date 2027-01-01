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

**Evidence status:** implementation committed; focused CI run
`53105266180` was still running when this dossier text was added. No numerical
liveness result or PASS is claimed until the scheduler step completes.

**Limits:** this is a logical reversible CNOT/Toffoli schedule. It does not
compile a physical Majorana multi-parity measurement, supply a non-Clifford
Toffoli realization, or estimate routing, error correction, hardware depth,
or physical qubits.


## 10. CI status correction and next evidence gate

The workflow run `53105266180` (run 367, commit
`b9ce6a76a96bd169e2106fcbb55172ac5552fdee`) ended with conclusion
`cancelled`. It is therefore **not** evidence that the liveness scheduler
passed or failed. In particular, no liveness metrics are promoted to a
result on the basis of that run.

The next evidence gate is a fresh focused-CI execution of
`scripts/audits/q6_dqi_majorana_liveness_schedule.py`. A valid PASS must
show, for both `MUL_TK_K` and `MUL_KK_K`, all tested deterministic orders
finish with no live parity ancillas, preserve exactly 42 nonlinear
Toffoli leaves, and retain the exact GF(2) output-mask assertions in
`build_dag`. The resulting CNOT and peak-live-ancilla figures remain
logical resource estimates, not physical Majorana or backend compilation
results.

**Current classification:** parity-observable dictionary
EXACT_CERTIFICATE; static XOR-DAG estimate NUMERIC/HEURISTIC; measurement
deduplication NEGATIVE RESULT (zero duplicates); lifetime-aware coherent
schedule OPEN pending a completed CI run. The Majorana physical/compiler
realization remains OPEN.


## 11. Lifetime-aware scheduler: measured CI output

The scheduler was executed on the PR head `e702613d805cae1f8d072c2591cba1a42bd5259f` in GitHub Actions run **53124003233** (focused reproducibility, run number 429). The scheduler step completed successfully, and the same job finished with **42 tests and 72 subtests passed**.

The exact emitted metrics were:

| Representation | Independent prepare+unprepare CNOT estimate | Shared-DAG compute+uncompute CNOT | Best tested peak clean ancillas | Worst tested peak clean ancillas | Recomputed XOR nodes | Toffoli leaves |
|---|---:|---:|---:|---:|---:|---:|
| `MUL_TK_K` | 728 | **314** | **40** | 47 | 0 | 42 |
| `MUL_KK_K` | 840 | **356** | **42** | 56 | 0 | 42 |

For both representations, the best and worst tested orders have identical compute/uncompute CNOT totals (157+157 for `MUL_TK_K`; 178+178 for `MUL_KK_K`). The 43 tested orders are the natural order, reverse order, and 41 cyclic rotations. No tested order triggers recomputation. Order selection changes the peak live clean-ancilla count, not the CNOT count.

Relative to the independent parity-network estimate, the shared-DAG schedule reduces the logical linear-network CNOT estimate by:

- `MUL_TK_K`: 728 - 314 = **414 CNOT (56.87%)**;
- `MUL_KK_K`: 840 - 356 = **484 CNOT (57.62%)**.

The preferred candidate remains `MUL_TK_K`: its shared-DAG total is 42 CNOT lower than `MUL_KK_K` and its best tested peak is 2 clean ancillas lower. The earlier basis-folding ablation independently found `MUL_KK_K` worse on the pinned decoder schedule; this scheduler result does not reverse that decision.

**Evidence classification:**
- **PASS (software/CI):** scheduler command completed; all 43 deterministic orders for each representation returned with no residual live parity ancillas; the job's focused tests passed.
- **NUMERIC (logical resource model):** CNOT and peak-clean-ancilla values in the table. These are not backend-compiled counts.
- **EXACT_CERTIFICATE (within the script's GF(2) model):** each DAG output mask is asserted equal to its source linear form before scheduling.
- **OPEN:** physical Majorana measurement implementation, non-Clifford realization of the 42 Toffoli leaves, routing, physical qubit count, measurement/feed-forward depth, fault-tolerant overhead, and end-to-end DQI score.

**Important comparison caveat:** the independent baseline's zero clean parity ancillas comes from in-place parity accumulation, while the shared schedule uses explicit clean ancillas (40 or 42 at its best). These are different workspace conventions; the CNOT reduction is meaningful inside the stated logical parity-network model, but it is not a hardware-equivalent Pareto comparison. No physical Majorana advantage is claimed.

Reproduction: `python scripts/audits/q6_dqi_majorana_liveness_schedule.py`.


## 12. Nonlinear fanout and parallel Clifford+T reference (CI run 53124440754)

Added `scripts/audits/q6_dqi_majorana_nonlinear_fanout.py` to the focused
reproducibility workflow. GitHub Actions run **53124440754** (run number 437,
commit `02ec113b63196f557c04fc568703173efacdf832`) completed successfully:
all 13 workflow steps passed, including the nonlinear audit and the focused
test suite (**42 tests, 72 subtests**).

For both `MUL_TK_K` and `MUL_KK_K`, the audit reports the same nonlinear
structure:

| Quantity | Result |
|---|---:|
| Bilinear AND / abstract Toffoli leaves | 42 |
| Distinct X controls | 42 |
| Distinct Y controls | 42 |
| Abstract Toffoli supports pairwise disjoint | PASS |
| Reference exact Clifford+T T-count (7 T per Toffoli) | 294 |
| Reference parallel T-depth | 3 |
| Clean AND target ancillas | 42 |
| Output-fanout CNOTs | 246 |
| Maximum fanout of one AND result | 10 |
| Maximum AND terms feeding one output bit | 26 |

The output-bit fan-in vector is
`[22, 12, 20, 26, 22, 24, 22, 22, 20, 22, 22, 12]`.
Both representations have identical values in this audit; hence the
nonlinear fanout calculation does not distinguish them.

### Resource trade-off: sequential liveness versus all-at-once parallelism

Combining this audit with the preceding liveness and shared-DAG reports gives
two different logical scheduling points for `MUL_TK_K`:

| Schedule point | Parity CNOT compute+uncompute | Peak clean parity workspace | Nonlinear layer |
|---|---:|---:|---|
| Lifetime-aware sequential leaves | 314 | 40 (best of 43 tested orders) | 42 leaves processed serially by the scheduler |
| All-at-once parity materialization | 314 | 124 clean parity ancillas | 42 disjoint Toffolis can occupy one parallel layer |

The all-at-once point additionally needs 42 clean AND-target ancillas, so its
explicit workspace count is 124 parity ancillas + 42 AND targets = **166 clean
work ancillas**, excluding data/input registers and any implementation
overhead. The lifetime-aware scheduler's 40 figure counts parity ancillas
only; that scheduler does not model the target-ancilla lifetime of a concrete
Toffoli gadget, so it must not be presented as a complete total-qubit count.

Under the standard exact 7-T Toffoli reference decomposition, the all-at-once
disjoint layer has 294 T gates and T-depth 3. If the 42 leaves are instead
serialized one after another, the corresponding reference T-depth is 126
(42 sequential Toffoli layers × 3 T-depth each). This is a schedule-level
comparison only: it assumes the parity controls have already been computed,
does not include the CNOT depth of their XOR DAG, and is not a physical
compiler result.

The 246 output-fanout CNOTs are applied to distribute the 42 nonlinear
results into the 12 output bits. The 42 AND targets can only be uncomputed
after this fanout has consumed them.

**Evidence classification:**
- **PASS (CI/software):** the new fanout audit and focused workflow passed
  in run `53124440754`.
- **EXACT_CERTIFICATE (abstract combinatorial structure):** the script
  verifies 42 distinct X controls, 42 distinct Y controls, unique control
  pairs, and pairwise-disjoint abstract Toffoli supports for each variant.
- **NUMERIC (reference resource model):** 294 T, T-depth 3 in the fully
  parallel layer, 246 output-fanout CNOTs, and the workspace counts above.
- **OPEN:** physical Majorana-native nonlinear gadget; parity-network
  Clifford depth and routing; measurement/feed-forward; error correction;
  hardware qubit count; and end-to-end DQI performance.

**Critical limitation:** the 7-T/3-T-depth construction is a conventional
Clifford+T reference for Toffoli, not a Majorana-native implementation.
The parallel T-depth assumes all 84 parity controls are simultaneously
available. No topological protection, quantum advantage, or hardware-depth
claim follows from this audit.

Reproduction: `python scripts/audits/q6_dqi_majorana_nonlinear_fanout.py`.


## 13. Exact optimal CNOT output-fanout edge colouring (CI run 53125007152)

Added `scripts/audits/q6_dqi_majorana_fanout_edge_coloring.py` and wired it
into the focused reproducibility workflow. GitHub Actions run **53125007152**
(run number **451**, commit
`9e0407d9ba20242de8596482548fb8d07635fa29`) completed successfully:
all workflow steps passed, including this audit and the focused test suite
(**42 tests, 72 subtests**).

### Graph model

For each of `MUL_TK_K` and `MUL_KK_K`, form the bipartite graph
`G=(L,R,E)`:
- `L`: the 42 AND-result ancillas;
- `R`: the 12 output-bit targets;
- one edge `(i,j)` for each CNOT from AND result `i` to output bit `j`.

The exact graph has 246 edges. Its maximum left degree is 10 and its
maximum right degree is 26. A gate-disjoint CNOT layer is a matching, so
any schedule requires at least
`Delta(G)=26` layers. By the bipartite edge-colouring theorem, the
edge-chromatic number is exactly `Delta(G)`.

### Constructive certificate and result

The audit constructs a simple 26-regular bipartite supergraph by adding
dummy vertices and an exact bipartite b-matching, decomposes that supergraph
into 26 perfect matchings, and restricts the resulting colours to the 246
real edges. It verifies every real edge appears exactly once and that no
layer repeats a source or target vertex.

Both variants produce the same layer loads:

`[10, 10, 9, 8, 7, 8, 7, 8, 8, 8, 11, 9, 10, 9, 11, 10, 11, 11, 11, 10, 11, 11, 11, 10, 8, 9]`

| Quantity | `MUL_TK_K` | `MUL_KK_K` |
|---|---:|---:|
| Fanout CNOTs | 246 | 246 |
| Maximum AND-source degree | 10 | 10 |
| Maximum output-bit degree | 26 | 26 |
| Gate-disjoint CNOT layers | **26** | **26** |
| Lower bound `Delta(G)` | 26 | 26 |
| Optimality gap | **0** | **0** |

**EXACT_CERTIFICATE:** 26 layers are both achieved by the explicit edge
colouring and forced by the degree-26 output vertex. This is optimal for
the gate-disjoint logical fanout subproblem.

**Important boundary:** this does not mean 26 layers for the entire
multiplication circuit. It schedules only the 246 output-fanout CNOTs after
the AND results exist. It excludes parity-DAG computation/uncomputation,
Toffoli/AND scheduling, connectivity and routing, SWAP insertion,
measurement/feed-forward, QEC, and physical Majorana implementation.
The layer loads are not hardware utilization estimates.


## 14. Integrated feasible logical schedule: parity, nonlinear layer, fanout, cleanup

Added `scripts/audits/q6_dqi_majorana_integrated_schedule.py` and wired it
into focused CI. This is the first single schedule that accounts for the
complete reversible logical multiplier path in the stated abstract model.

The schedule intentionally does **not** assume all 84 parity controls are
available at once. For each of the 42 bilinear terms it:
1. computes the two required parity outputs into clean ancillas;
2. applies one abstract Toffoli into a clean AND-result target;
3. uncomputes dead parity-DAG nodes immediately after that leaf;
4. retains all 42 AND-result targets while the 246 output CNOTs are applied
   in the previously certified 26 gate-disjoint matching layers;
5. recomputes the parity controls and applies the same 42 Toffolis again to
   clear the AND-result targets.

Thus target cleanup is included rather than silently leaving 42 garbage
ancillas. The parity-DAG liveness scheduler checks all 43 deterministic leaf
orders and chooses the minimum-peak tested order; each pass has zero
recomputed XOR nodes and leaves no live parity ancillas.

### Conservative serial schedule totals

| Quantity | `MUL_TK_K` | `MUL_KK_K` |
|---|---:|---:|
| Parity CNOTs, including compute/uncompute and target cleanup | 628 | 712 |
| Abstract Toffoli operations (compute + cleanup) | 84 | 84 |
| Output-fanout CNOTs | 246 | 246 |
| Certified gate-disjoint fanout layers | 26 | 26 |
| Conservative serial logical-depth upper bound | **738** | **822** |
| Peak clean parity ancillas | 40 | 42 |
| AND-result targets retained through fanout | 42 | 42 |
| Peak clean work ancillas in this schedule | **82** | **84** |

The logical-depth upper bound counts each parity CNOT and each abstract
Toffoli as one serial layer, followed by the 26 certified fanout layers.
It is a feasible schedule upper bound, **not an optimal-depth result**.
Under the conventional 7-T Toffoli reference, the 84 Toffolis contribute
T-depth 252 if serialized; the corresponding weighted reference bounds are
906 and 990 layers respectively. This Clifford+T figure is not a
Majorana-native implementation.

**Evidence classification:**
- **EXACT_CERTIFICATE (logical schedule):** dependency-respecting sequential
  execution; parity ancillas are cleaned after each nonlinear leaf; all
  42 AND targets are retained until their 246 fanout CNOTs have run and are
  then cleared; the 26 fanout layers are an exact optimal edge-colouring.
- **NUMERIC (conservative upper bound):** 738 / 822 abstract logical layers
  and peak 82 / 84 clean work ancillas under the explicit serial schedule.
- **OPEN:** optimal parallel resource-constrained scheduling, physical
  connectivity/routing, Majorana-native nonlinear gadget, measurement and
  feed-forward, QEC, and backend compilation.

Reproduction:
`python scripts/audits/q6_dqi_majorana_integrated_schedule.py`.


## 15. Seeded leaf-order search for parity workspace

Added `scripts/audits/q6_dqi_majorana_leaf_order_search.py` to search
deterministically for term-consumption orders that reduce peak live parity
ancillas. It starts from the 43 deterministic baseline orders and explores
8 seeded restarts of 6,000 pair-swap steps each (48,000 candidate schedules),
using the exact lifetime-aware evaluator from section 12.

The objective is lexicographic: minimize peak live parity ancillas first,
then total parity CNOTs, then recomputed XOR nodes. Every candidate is
checked by the existing simulator; the winning schedule must execute all
42 Toffoli leaves, clean all parity ancillas, and have zero recomputed XOR
nodes. The seed is fixed for reproducibility.

This is a heuristic search over leaf permutations, **not a proof of global
optimality** and not yet a parallel gate scheduler. Its result is a measured
resource point that can guide the next joint depth/workspace optimization.

Evidence labels:
- **EXACT_CERTIFICATE:** correctness and cleanup of each evaluated schedule
  under the logical XOR/Toffoli model.
- **NUMERIC:** best peak workspace and CNOT count found by the seeded search.
- **OPEN:** globally optimal leaf order, joint parallel scheduling, physical
  connectivity/routing, and Majorana-native implementation.

Reproduction:
`python scripts/audits/q6_dqi_majorana_leaf_order_search.py`.

Clarification to section 14: “parity cleaned after each nonlinear leaf” means
each signal is released when its final consumer has executed, with recursive
reverse-DAG uncomputation; a shared parity node may remain live across several
leaves until its final use. The cleanup pass repeats this same lifetime-aware
schedule to erase the retained AND targets.



## 16. Gate-disjoint parallel logical list scheduler

Added `scripts/audits/q6_dqi_majorana_parallel_list_scheduler.py` and wired
it into the focused reproducibility workflow.

Unlike the aggregate serial upper-bound calculation in section 14, this
audit emits an explicit reversible gate stream. It keeps the X and Y input
banks disjoint, allocates distinct parity ancillas, and includes:
- parity-DAG compute, the 42 nonlinear Toffolis, and liveness-aware parity
  uncompute;
- all 246 output-fanout CNOTs, using the exact 26-colour matching schedule;
- a second parity/Toffoli pass to clear all 42 retained AND targets.

For each gate, the scheduler records its support (two wires for CNOT and
three for Toffoli) and the preceding gate on each touched wire. The ASAP
list scheduler places a gate only after all of its per-wire predecessors.
Consequently, gates in a common layer have pairwise-disjoint wire support,
and the emitted layered schedule preserves the sequential circuit on every
wire. The fanout block is separated by phase barriers and retains the
constructively certified 26 matching layers.

The script evaluates all 43 deterministic baseline leaf orders for each
representation and selects the smallest observed depth, breaking ties by
clean-workspace count, CNOT count, and order. This is a finite candidate
search, not a proof of globally minimum depth.

**Evidence classification:**
- **EXACT_CERTIFICATE (logical schedule):** every emitted gate has its
  per-wire predecessor constraints respected; each parallel layer is
  checked for wire-disjointness; parity ancillas return to zero; all 42 AND
  targets are cleared after output fanout; the 246 fanout CNOTs use the
  exact 26-layer edge-colouring.
- **NUMERIC (candidate ASAP schedule):** parallel depth, depth reduction,
  and peak logical clean-work ancillas are reported by CI after execution.
  These are schedule results, not physical hardware depth.
- **OPEN:** global gate-order/depth optimality, routing and connectivity,
  Majorana-native nonlinear gadgets, measurement/feed-forward, QEC, and
  backend compilation.

The serial reference for `MUL_TK_K` remains 738 abstract layers
(628 parity CNOT + 84 Toffoli + 26 fanout layers). The new list scheduler
is intended to find a lower feasible logical depth while retaining the
same reversible gate count; do not interpret a lower logical depth as a
hardware or Majorana-native result until those implementation layers exist.

Reproduction:
`python scripts/audits/q6_dqi_majorana_parallel_list_scheduler.py`.


## 17. Joint parallel-depth / ancilla Pareto search

Added `scripts/audits/q6_dqi_majorana_joint_schedule_search.py` and wired it
into the focused reproducibility workflow immediately after the 43-order
parallel list-scheduler audit.

The new search evaluates each sampled 42-leaf permutation with the same
reversible gate-stream builder and ASAP per-wire list scheduler. It records
the pair
`(parallel logical depth, peak live parity ancillas)` and retains the
nondominated sampled points. This directly joins the two previously separate
experiments: the 48,051-candidate lifetime/ancilla search and the 43-order
parallel-depth search.

The deterministic search uses seed `20270101`, eight shuffled restarts,
and 1,500 adjacent-in-sequence pair-swap proposals per restart, plus the 43
baseline orders. Duplicate permutations are evaluated only once. The fanout
edge-colouring is cached per representation so the search does not repeat the
same exact 26-colour construction for every candidate.

**Evidence gate:** the new script is committed but its first CI execution is
pending. No Pareto coordinates or improved depth/ancilla claims are asserted
until the workflow prints the completed search results.

**Evidence classification:**
- **EXACT_CERTIFICATE (per candidate):** each sampled order is checked by the
  same scheduler for reversible gate counts, per-wire sequential order,
  disjoint wire support in every parallel layer, parity cleanup, and the
  fixed 26-layer fanout block.
- **NUMERIC (pending):** sampled Pareto frontier in logical depth versus
  peak live parity ancillas.
- **OPEN:** global joint optimum, physical connectivity/routing, Majorana-native
  nonlinear AND, measurement/feed-forward, QEC, and backend compilation.

Reproduction:
`python scripts/audits/q6_dqi_majorana_joint_schedule_search.py`.


## 18. Ready-gate priority-policy search

Added `scripts/audits/q6_dqi_majorana_priority_scheduler_search.py` and
wired it into focused CI after the leaf-order Pareto search.

This experiment changes a second degree of freedom that section 17 held
fixed: the priority used to select among gates that are simultaneously ready
in the per-wire dependency DAG. For each sampled leaf order, it constructs
the reversible parity/Toffoli compute and cleanup streams, derives each
gate's predecessor/successor relations from the touched wires, and runs
eight deterministic ready-gate policies:

- critical-path first, with Toffoli or CNOT tie preference;
- reverse critical-path tie order;
- Toffoli-first and CNOT-first;
- high-wire-load-first and low-wire-load-first;
- reverse source-index order.

A layer is formed by greedily selecting a maximal set of currently ready
gates with pairwise-disjoint wire support. All predecessors of a selected
gate must have completed in earlier layers. The 246 output-fanout CNOTs
remain in their previously certified 26 edge-colouring layers, separated
from compute and cleanup by phase barriers. The fanout colouring is cached
across candidates.

The deterministic sample consists of the 43 baseline leaf orders plus up
to eight seeded shuffled orders (seed `20270102`), crossed with the eight
priority policies. Duplicate leaf orders are removed. This is a finite
policy/order search, not an exhaustive search over all valid topological
schedules.

**Evidence classification:**
- **EXACT_CERTIFICATE (per emitted candidate):** per-wire dependency order,
  pairwise wire-disjoint layers, parity cleanup, 42 compute and 42 cleanup
  Toffolis, and the representation-specific CNOT totals are asserted.
- **NUMERIC (pending CI):** best logical depth and sampled depth/workspace
  Pareto frontier. No improvement is claimed until the workflow reports it.
- **OPEN:** globally optimal scheduling, physical connectivity/routing,
  Majorana-native nonlinear AND, measurement/feed-forward, QEC, and backend
  compilation.

Reproduction:
`python scripts/audits/q6_dqi_majorana_priority_scheduler_search.py`.


## 19. Two-stage joint leaf-order / ready-gate priority search

Added `scripts/audits/q6_dqi_majorana_hybrid_priority_search.py` and wired it
into focused CI after the first ready-gate priority experiment.

The earlier section 17 search found a useful depth/workspace Pareto frontier
by evaluating 12,040 leaf orders with the fixed ASAP scheduler. Section 18
then crossed eight ready-gate policies with 51 orders, but that smaller sample
did not improve the earlier frontier. This new experiment combines the two
search dimensions in two stages:

1. Evaluate the same 12,040 deterministic leaf orders with the existing
   certified ASAP scheduler. Retain all baseline rotations and sampled
   Pareto witnesses, plus candidates ranked by depth, peak parity workspace,
   and a balanced depth/workspace score.
2. Cross the resulting shortlist with all eight ready-gate priority policies
   from section 18. Every candidate is evaluated by the same reversible
   gate-stream builder and dependency/disjointness checker.

The shortlist is deliberately bounded (nominally 64 ranked candidates plus
the 43 baseline orders and any additional Pareto witnesses). This concentrates
the more expensive priority-policy search on candidates that performed well
under ASAP, without claiming that the shortlist contains every promising
topological order.

The script reports both the stage-one ASAP frontier and the stage-two hybrid
frontier, and explicitly compares the latter against the previously reported
section 17 points:
- `MUL_TK_K`: (76,43), (80,41), (84,40), (90,39), (100,38);
- `MUL_KK_K`: (76,42), (82,40).

The new run must determine whether any strict Pareto improvement exists;
no improvement is asserted before CI output is available.

**Evidence classification:**
- **EXACT_CERTIFICATE (per stage-two candidate):** per-wire dependency order,
  pairwise wire-disjoint layers, parity cleanup, 42 compute and 42 cleanup
  Toffolis, and representation-specific CNOT totals.
- **NUMERIC (pending CI):** two-stage sampled frontier and any improvement
  over the section 17 points.
- **OPEN:** exhaustive topological scheduling optimum, physical routing,
  Majorana-native nonlinear AND, measurement/feed-forward, QEC, and backend
  compilation.

Reproduction:
`python scripts/audits/q6_dqi_majorana_hybrid_priority_search.py`.

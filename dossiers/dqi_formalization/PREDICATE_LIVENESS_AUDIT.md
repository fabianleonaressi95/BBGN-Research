# Predicate-liveness audit — DQI reversible decoder

**Status:** SOURCE-LEVEL_EXACT_ACCOUNTING / GLOBAL_PEAK_NOT_YET_RECONSTRUCTED  
**Source:** `kaggle/dqi/decoder.py` on `research/q6-dqi-kaggle-submission-kit`  
**Purpose:** establish exact local ancilla lifetimes before proposing any 892-qubit schedule.

## 1. Important correction: ZeroTest is coherent, not measurement-uncomputed

The source comment says:

> “flag = (reg == 0) by an AND tree, uncomputed by measurement.”

But the implementation of `ZeroTest.uncompute()` reverses the AND ladder with `builder.del_and(...)`, then frees the ladder ancillas. There is no measurement in this class. For this decoder source, `ZeroTest` is a coherent compute/uncompute gadget.

This distinction matters: the local decoder flags are not evidence that the P6 measurement/reconstruction in the outer transform has already been proved. They are separate mechanisms.

## 2. Exact scratch cost of the source ZeroTest

For an (n)-bit register, `ZeroTest.compute()` builds a balanced binary AND tree over the complemented input bits. Every internal tree node is allocated as one ancilla. A full binary tree with (n) leaves has (n-1) internal nodes, so:

\[
A_{ZT}(n)=n-1.
\]

The returned flag is the root node and remains live until `uncompute()`. All (n-1) nodes are then reversed with `del_and` and freed. This count is exact for this implementation, not an asymptotic estimate.

Relevant instances:

| Predicate | Input width | AND-tree ancillas |
|---|---:|---:|
| `delta == 0` | 7 | 6 |
| `c == 0` | 12 | 11 |
| `X == t+1` | 7 | 6 |
| `VF[0] == 0` | 12 | 11 |
| 24-bit marker zero | 24 | 23 |

## 3. Local liveness ledger

Counts below include only temporary qubits allocated by the listed helper, not its source registers, caller-owned targets, persistent decoder registers, multiplier scratch, or outer transform state.

### 3.1 `_delta_ge1()`

- `ZeroTest(delta)`: 6
- predicate output `p`: 1
- sign bit is borrowed from `delta`, not allocated.

Peak temporary count: **7**.

### 3.2 `_post_u(c)`

It computes (u=(\delta\le0)\land(c\ne0)).

- `_delta_ge1()`: 7
- `ZeroTest(c)`: 11
- output `u`: 1

Peak temporary count: **19**. The returned cleanup first reverses `u), then the (c=0) tree, then `_delta_ge1`.

### 3.3 `_x_eq(t)`

- seven-bit equality is reduced to a zero test;
- `ZeroTest(X)`: 6.

Peak temporary count: **6**.

### 3.4 `_sb_post_compute(c,t,sb)`

The actual order is:

1. compute `_post_u(c)` and retain its 19 temporary qubits;
2. compute `_x_eq(t)`, adding 6;
3. form `sb ^= u AND NOT(eq)`;
4. uncompute equality;
5. uncompute `u` and its dependencies.

Thus the local predicate gadget reaches:

\[
19+6=\boxed{25}
\]

simultaneously live temporary qubits, in addition to the caller-allocated `sb`.

`_sb_post_uncompute` has the same local peak because it recomputes the same controls to reverse the AND.

### 3.5 `_pre_flags()` and `_exception_write()`

- `_delta_ge1()`: 7
- `ZeroTest(A[-1])`: 11
- `_exception_write` allocates one additional `ex` while those flags are live.

Combined local peak during exception marking: **19**, plus the caller's `sb` where present. The flags are then coherently uncomputed.

### 3.6 `_sb_exact(sb,;compute)`

- `_delta_ge1()`: 7
- `ZeroTest(VF[0])`: 11

Peak: **18** temporary qubits, plus caller-owned `sb`.

### 3.7 `_consume_x(c,t,sb)`

- `_post_u(c)`: 19
- one `ex) ancilla

Peak: **20** temporary qubits, plus caller-owned `sb`.

## 4. What this proves — and what it does not

**PROVED from source structure:** the helper-local scratch counts above, assuming `alloc_qubits` and `free` have their documented builder semantics and the balanced tree has the stated widths.

**NOT YET PROVED:** that the global circuit peak can be reduced by six qubits, or that any of these local peaks coincide with the 893-qubit high-water mark. The persistent register schedule, `Pool`, `TowerInverse`, multiplier scratch, outer chart flags, and carry bank may dominate the peak at different program points.

The 25-qubit local peak in `_sb_post_compute` is a target for optimisation, but a local saving only reduces total (Q_{\max}) if it overlaps the global maximum-live point.

## 5. Safe optimisation experiments

### Experiment L1 — fused predicate emitter

Replace the staged `_post_u` + `_x_eq` helper with a specialised emitter for

\[
sb\mathrel{\oplus}=
(\delta\le0)\land(c\ne0)\land(X\ne t+1).
\]

The emitter must:
- preserve all source bits;
- XOR exactly the same Boolean predicate into the caller's `sb`;
- return every work qubit to (|0\rangle);
- introduce no relative phase;
- be tested exhaustively on the 7-bit `delta`, 12-bit `c`, and 7-bit `X` truth table where feasible via factorisation, with a formal Boolean identity for the full domain.

A naive fusion may not save ancillas: the three reductions still need intermediate information. The goal is to share reduction nodes and use the target `sb` as a final conjunction node where the gate API permits it.

### Experiment L2 — lifetime-aware scheduling

Build an event trace with records:

`(program_point, alloc/free, register, width, symbolic_predicate, consumers)`.

The trace must include:
- all decoder persistent arrays `A`, `stash`, `VF`, `VG`, `delta`, `X`;
- `Pool.acquire/release/resize` decisions;
- `TowerInverse` allocations and releases;
- `self.scratch` lifetime;
- every temporary flag tree;
- outer transform chart/carry/P6 registers.

Only then can the exact global high-water point be identified.

### Experiment L3 — predicate workspace reuse

A tree workspace may be reused only after the root-dependent controlled operation is complete and the entire tree has been coherently uncomputed. Reusing an internal node while the root is still live changes the predicate. Reuse must be certified by the event trace, not inferred from lexical scope.

## 6. Why the six-qubit target is plausible but not yet established

The staged `_sb_post_compute` helper has a 25-qubit local temporary peak. If a fused construction can reduce this peak, the gain may be relevant to the 893→892 target. But the arithmetic above does not establish that one fewer global qubit is enough: it shows six units of local scratch overlap that are candidates for removal, not a proven six-qubit reduction in circuit (Q_{\max}).

The decisive next artifact is the global event trace and exact peak-live ledger. It must be generated from the same pinned source and compared against the emitted circuit's measured maximum. Until that reconciliation exists, the global liveness result remains **OPEN**.

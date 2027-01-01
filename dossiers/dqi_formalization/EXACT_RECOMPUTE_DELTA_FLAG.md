# Exact recomputation schedule for `_delta_ge1`

**Classification:** BOOLEAN_IDENTITY_PROVED / CIRCUIT_PATCH_CANDIDATE / GLOBAL_DQI_GAIN_OPEN

## 1. Finding

In `decoder.py`, `_delta_ge1()` currently computes the seven-bit zero-test tree, derives

\[
p=[\delta\ge 1]=[\neg sign]\land[\delta\ne0],
\]

and retains all six internal ZeroTest ancillas until the caller's cleanup. The returned bit (p) is already a sufficient summary of the original zero-test result. The six-node tree can therefore be uncomputed immediately and reconstructed only when (p) itself must be uncomputed.

This is exact because (delta) is unchanged throughout the lifetime of (p) in each current call site:
- `_post_u` uses (p), then cleans up before its caller changes `delta`;
- `_pre_flags` uses (p) to form `sb`, then cleans up before the divstep changes `delta`;
- `_sb_exact` uses (p) to form/erase `sb`, then cleans up before returning.

This stability condition is essential. If a future caller mutates `delta` before cleanup, this recomputation schedule is invalid for that caller.

## 2. Candidate replacement

Replace the existing `_delta_ge1` helper with:

```python
def _delta_ge1(self):
    """p = (delta >= 1); retain only p, not the ZeroTest workspace."""
    b = self.b
    ztd = ZeroTest(b, self.delta)
    dz = ztd.compute()
    sign = self.delta[DELTA_BITS - 1]
    p = b.alloc_qubits(1)[0]
    b.x(km.array([sign, dz]))
    b.init_and(sign, dz, p)
    b.x(km.array([sign, dz]))

    # p now stores the complete predicate. The six-node tree is no
    # longer needed and is coherently returned to zero immediately.
    ztd.uncompute()

    def cleanup():
        # Reconstruct the same control bit to reverse the AND into p.
        ztd2 = ZeroTest(b, self.delta)
        dz2 = ztd2.compute()
        b.x(km.array([sign, dz2]))
        b.del_and(sign, dz2, p)
        b.x(km.array([sign, dz2]))
        b.free(p)
        ztd2.uncompute()

    return p, sign, cleanup
```

No measurement is introduced. No data register is modified. The new helper computes the same (p), and its cleanup is the exact inverse of the compute operation, with the control ([\delta=0]) recomputed from the unchanged `delta` register.

## 3. Boolean and reversible correctness

Let (Z(\delta)=[\delta=0]) and let (s) be the sign bit. The original helper applies NOT to (s) and (Z), then computes their AND into clean target (p), then restores the controls. Thus

\[
p=(\neg s)\land(\neg Z(\delta)).
\]

The new helper applies exactly the same sequence, so its forward map is identical. It then applies the inverse ZeroTest circuit, which returns its work register to zero and leaves (p) unchanged.

At cleanup, `ZeroTest` recomputes the same (Z(\delta)), because `delta` has not changed. The same NOT/AND-inverse/NOT sequence clears (p), after which the second ZeroTest inverse clears its work register. Therefore:

\[
|\delta\rangle|0_{W}\rangle|0_p\rangle
\longmapsto
|\delta\rangle|0_{W}\rangle|p(\delta)\rangle
\longmapsto
|\delta\rangle|0_{W}\rangle|0_p\rangle.
\]

The construction is coherent and phase-free provided `del_and` is the exact inverse of `init_and`, as used elsewhere in this source.

## 4. Exact local peak reduction

For a 7-bit `delta`, `ZeroTest` uses (7-1=6) temporary AND nodes.

Original `_post_u(c)` simultaneous temporaries:
- six `delta)-tree nodes;
- (p);
- eleven nodes for `ZeroTest(c)`;
- (u).

Total: (6+1+11+1=19).

With immediate uncomputation:
- (p) remains live;
- the `delta)-tree is zero and released;
- eleven `c)-tree nodes;
- (u).

Total: (1+11+1=13).

Then `_sb_post_compute` computes the six-node `X == t+1` test while (p,u) and the (c)-tree remain live. Its maximum falls from

\[
19+6=25
\quad\text{to}\quad
13+6=\boxed{19}.
\]

The same six-qubit reduction applies to the local peaks of `_pre_flags`, `_sb_exact`, and `_consume_x` whenever their `delta` value remains stable until cleanup.

This is a **six-ancilla local peak reduction**, not yet a six-qubit reduction in the complete DQI circuit.

## 5. Required caller audit

Before enabling the patch, verify that each call site preserves `self.delta` until cleanup:

| Caller | Predicate lifetime | Delta mutated before cleanup? |
|---|---|---|
| `_post_u` | through its returned cleanup | No in current callers |
| `_sb_post_compute` | through `clu()` | No |
| `_sb_post_uncompute` | through `clu()` | No |
| `_pre_flags` in `_p1` | through `cleanup()` | No |
| `_pre_flags` in `_p1_rev` | through `cleanup()` | No |
| `_sb_exact` | within helper | No |
| `_consume_x` | within helper | No |

The table is based on the currently inspected source. Any future caller must satisfy the same condition.

## 6. Important boundary: does this solve 893 → 892?

Not by itself. The 892 experiment's own README states that the 893-qubit high-water mark occurs in **unextract**, at the overlap of 840 syndrome qubits, the current pole, explicit P6, (R) and (D) (24 qubits each), and three chart flags. The `TwoPhaseDecoder` helper above belongs to the decoder's separate reversible computation.

Consequently, this patch is a valid exact memory optimisation for the decoder, but it cannot be credited with reducing the reported 893 unextract peak unless a combined build's event trace shows that the decoder scratch is live at that same global high-water point. The current evidence says it is not.

The actual one-qubit target remains the unextract schedule. In particular, the README's live-set accounting is:

\[
840+1_{pole}+1_{P6}+24_R+24_D+3_{chart}=893.
\]

The P6 measurement/reconstruction frees one qubit but introduces a classical record and a phase-repayment obligation. The other route is to remove/recompute one of the three chart flags or reduce the live width of the GF(64) inverse, with an exact proof of its controls and cleanup. The source bundle containing `normalize_first_half` and the width-adaptive inverse is not tracked as an ordinary file in this branch, so no unverified patch to those routines is proposed here.

## 7. Acceptance tests for this candidate

1. Build the original and modified decoder from the same pinned source and environment.
2. Assert identical logical output and phase on exhaustive small instances of the helper; for the full decoder use the official verifier and fixed shared seeds.
3. Compare emitted circuit SHA256 only as provenance, not as a correctness proof.
4. Record local peak ancillas and whole-circuit (Q_{max}) separately.
5. Do not promote the patch as a DQI 892 solution unless the *unextract* peak also falls to 892 with every omitted pole and fold branch restored.

**Conclusion:** exact local reduction (25\to19) for `_sb_post_compute` is derived. The global 893→892 reduction remains OPEN and must be attacked in `unextract`, not inferred from this decoder optimisation.

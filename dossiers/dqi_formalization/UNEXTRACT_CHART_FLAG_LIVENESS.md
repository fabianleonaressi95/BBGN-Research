# DQI unextract: chart/pole flag liveness — exact boundary audit

**Classification:** SOURCE_PATCH_AUDIT / RECOMPUTATION_CONDITION_PROVED / GLOBAL_892_ROUTE_OPEN  
**Branch:** `research/dqi-892-exactness-and-q6-optimization`  
**PR:** #116 (draft; no merge)

## 1. The actual global peak

The 892 build dossier states that the 893-qubit high-water point occurs in `unextract`, with live set

\[
L= S_{840}\sqcup\{p_{current}\}\sqcup\{p_6\}\sqcup R_{24}\sqcup D_{24}\sqcup C_3,
\qquad |L|=840+1+1+24+24+3=893.
\]

The three chart flags are not interchangeable with the current pole or with the explicit P6 record. Removing one of these objects is a genuine 893→892 route only if every later consumer can be served and the removed object is restored/uncomputed coherently.

## 2. What the committed 892 patch actually changes

The tracked patch `kaggle/dqi/frontier892/patches/g892.json` contains this source rewrite in `frozen_chart.py`:

```python
# before
pole=zero_flag24(b,D);b.cswap(pole,N,D)

# after
pole=None if gi in (7, 8) else zero_flag24(b,D)
if pole is not None:b.cswap(pole,N,D)
```

This confirms that the omitted groups 7 and 8 remove both a 24-bit zero predicate and its controlled swap. It does **not** show that one of the three persistent chart flags is redundant. These are distinct liveness objects and must not be conflated.

The patch also changes the carry start from group 7 to group 9 and adds a width-adaptive carry bank. Those are approximation-bearing changes, not exact lifetime scheduling.

## 3. Exact dependency obstruction to naïve recomputation

Let

\[
z(D)=[D=0],\qquad U_z: |D\rangle|0_p\rangle\mapsto|D\rangle|z(D)\rangle.
\]

The chart step is

\[
|N,D,p=0\rangle
\xrightarrow{U_z}
|N,D,z(D)\rangle
\xrightarrow{CSWAP_{z(D)}}
|N',D',z(D)\rangle.
\]

After the controlled swap, the old value of D is generally no longer in D. In particular, on the branch z(D)=1, the swap exchanges D=0 with N, so the new D is N. Consequently, the identity

\[
z(D')=z(D)
\]

is false in general. One cannot clear the stored pole flag by simply recomputing `zero_flag24` on the post-swap D register.

A safe coherent cleanup is available only after reversing the controlled swap:

\[
CSWAP_{z(D)}^{-1}=CSWAP_{z(D)}
\]

restores the original pair (N,D), after which (U_z^{-1}) clears the flag. Thus the flag's lifetime necessarily spans the interval between the forward and reverse controlled swaps unless a second, independently proved invariant supplies the original predicate.

This is an exact dependency statement, not an implementation guess.

## 4. Where one qubit might still be removed

The viable exact options are now sharply constrained:

1. **Chart flag recomputation from untouched inputs.** Find a chart flag (c_i=f_i(X)) whose source tuple X is unchanged throughout the interval between its last and first consumer in the reverse pass. Then compute immediately before the first consumer, reverse the controlled use, and uncompute before X changes. This requires source-level proof of X and complete consumer ordering.
2. **Predicate aliasing.** Two of the three chart flags may share one physical wire only if their live intervals are disjoint and the first is uncomputed before the second is written. Equality of their Boolean values is not required; non-overlap is.
3. **Reduce inverse workspace.** The width-adaptive GF(64) inverse may have an internal workspace bit whose lifetime overlaps the chart flags. Reuse is valid only after the workspace predicate has been uncomputed; reducing the inverse's maximum live width could lower the peak without changing the chart map.
4. **P6 proof route.** The measured-P6 construction already claims to release one wire, but it transfers the obligation to a classical record and a phase-repayment CZ. It is not a free deletion. Its coherent-channel equivalence must be proved under the verifier's measurement semantics.

## 5. What cannot be claimed from the current tracked source

The pinned source bundle is imported externally by `build.sh`; the actual `frozen_chart.py` and the width-adaptive inverse implementation are not committed as ordinary source files in this repository. The tracked JSON contains exact search-and-replace fragments, but not the surrounding function bodies, complete chart-flag definitions, or all consumers.

Therefore the present repository evidence does not identify which of (C_3) has a source tuple stable across its lifetime. No exact patch to remove one of them can be justified from the visible fragment alone.

The next necessary input is the exact pinned source bundle (or at least complete `frozen_chart.py`, the called chart-normalisation routine, and the GF(64) inverse implementation). Until then, a concrete source rewrite would be fabricated.

## 6. Acceptance criterion for an exact 892 schedule

A proposed flag-lifetime rewrite must provide:

- Boolean definition (c_i=f_i(X)) and exact source-register list X;
- all forward and reverse consumers, in execution order;
- proof X is unchanged over the recomputation interval;
- compute/use/uncompute gate sequence, including phase behaviour;
- event trace showing the maximum live set drops from 893 to 892;
- all P7/P8 and F18–F20 branches restored, full 24-bit carry predicates, and unchanged logical channel;
- official verifier zero value errors and zero phase errors on every required salt, with a fixed circuit hash.

**Conclusion:** the chart-flag route remains OPEN, but its proof obligation is now explicit. The only concrete pole snippet in the tracked patch demonstrates why post-swap recomputation from D is invalid; it does not license deleting a chart flag. No 892 exact claim is made.

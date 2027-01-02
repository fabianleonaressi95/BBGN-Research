# DQI 893 — source-aligned adjacent-pole counterexample

**Status:** EXACT_CERTIFICATE (local homogeneous recurrence and legal sparse syndrome) / CONDITIONAL (unrestricted prefix) / OPEN (official-distribution impact).  
**Scope:** first two homogeneous nodes in pinned q18 decoder, zero-based groups gi=8 and gi=9.  
**Circuit:** unchanged; PR remains unmerged.

## 1. Source alignment

The exact q18 final_decoder/decode.py has
```python
EXTERNAL_HOMOGENEOUS = frozenset(range(8, 17))
```
and dispatches to external_node_chain only for those indices. Thus gi=7 is an ordinary node; the earlier 7→8 witness was not aligned to the homogeneous-chain dispatch. The corrected test uses gi=8→9.

For each homogeneous node gi, the source sets
[
c_g=2g,quad kappa_i=(2i)^2+2i+K,quad
q_{j,g}=kappa_{lfloor j/2floor}+kappa_g,quad K=2048.
]
The 24-bit field is represented as (a+by), (y^2+y=K), with
[
(a+by)(c+dy)=(ac+Kbd)+(ad+bc+bd)y.
]
The source computes the pole flag from (D=0), swaps (N,D), then normalizes. The N-pair postprocessing is zero-preserving, so the post-swap N output is the next homogeneous node's head (H_{2g}).

## 2. Exact local witness: gi=8→9

Set (H_1=1), all other (H_0,ldots,H_{15}=0). The exact affine pole map is
[
D_8(0)=mathtt{0x0006AC},quad D_8(1)=mathtt{0x0002BE},quad
D_8(N)=D_8(0)+mathtt{0x000412}N.
]
Choosing (N_8^{in}=mathtt{0x000110}) gives
[
D_8=0,quad N_8^{pre-cswap}=mathtt{0x000BE7},quad P_8=1.
]
The pole swap and zero-preserving normalization/local shear give (H_{16}=N_8^{out}=0).

For gi=9, set (N_9^{in}=0), reuse the first 16 heads, and append (H_{16}=0), (H_{17}=L_8^{out}). For five tested values of (H_{17}), (D_9=mathtt{0x0007BB}
e0), so (P_9=0). Hence (P_8=1) but (P_9land Z_{24}(N_8^{out})=0).

## 3. Legal RS-syndrome witness

The source-aligned legal-syndrome test now removes the unrestricted-domain caveat for existence of a counterexample. Take
[
e_0=1,qquad e_j=0 (j
e0).
]
Then (operatorname{wt}(e)=1le35), and under the official syndrome convention
[
S_i=sum_{j=0}^{4094}e_jalpha^{(i+1)j},
]
we have (S_i=1) for every (i=0,ldots,69). The exact initial 70×70 map, ordinary nodes gi=0..7, and homogeneous nodes gi=8,9 give
[
P_8=1,quad N_8^{out}=0,quad P_9=0.
]
The proposed identity (P_8=P_9land Z_{24}(N_8^{out})) therefore fails on an actual legal RS syndrome, not merely on an arbitrary 70-register input.

This is a **support-level** counterexample, not a claim that the official verifier is likely to sample it. The benchmark draws the weight from the squared principal-eigenvector coordinates; for the OPI parameters the weight-1 probability is numerically about (3.4	imes10^{-24}). Thus the existence of this legal input does not establish a measurable effect on the 102,400-shot official score. The exact probability and aggregate failure mass over all affected weights remain a separate quantitative question.

## 4. Prefix audit

Groups gi=0..7 are ordinary nodes. For gi=1..7, all (q_{j,g}
e0) and the XOR-sum of their inverses is zero. The ordinary-node maps are triangular and reversible when their measurement transcript is retained. The source initial 70×70 matrix has exact rank 70 over GF((2^{12})). The unrestricted-prefix test records these algebraic checks; the explicit legal syndrome above independently establishes that at least one failure state is in the allowed RS image.

## 5. Reproduction

```bash
python tests/dqi/carry_adjacent_pole_counterexample.py
python tests/dqi/carry_prefix_reachability_unrestricted.py
python tests/dqi/carry_legal_syndrome_witness.py
```

All three tests use exact finite-field arithmetic and no third-party dependencies. No circuit is changed by these audits.

## 6. Weight-law impact bound and stratified screen

The official verifier's `optimal_dqi_weights(4095,35,12,2016)` returns the principal unit eigenvector (w_0,\ldots,w_{35}) of its specified symmetric tridiagonal matrix, and the sampler draws (W=k) with probability (w_k^2). Conditional on (W=k), it chooses (k) distinct positions uniformly and (k) nonzero field symbols uniformly from (GF(2^{12})^*\). This is visible in the verifier implementation and is the contract described by QArena.

Recomputing that eigenvector with double-precision symmetric eigensolving gives
[
\Pr[W=1]=3.2189518468051096\times10^{-24}.
]
The particular witness (e_0=1) therefore has probability
[
\Pr[e=e_0]=\frac{\Pr[W=1]}{4095\cdot4095}
=1.9195819952591815\times10^{-31}.
]
Even the pessimistic event that **every** weight-one error is a failing input has per-shot probability at most (3.219\times10^{-24}). Over 102,400 independent shots, the union bound is (3.297\times10^{-19}). The specific witness's 102,400-shot union bound is (1.966\times10^{-26}). These bounds apply only to weight one; they do not bound failures at weights 2–35.

A new deterministic stratified screen samples four legal errors at each fixed weight 1–35, with distinct uniform positions and uniform nonzero symbols. It runs the exact source-aligned syndrome map and the exact local decoder-value model. This is diagnostic sampling only: it is not exhaustive and does not replace the official verifier. Its output is recorded by the focused CI workflow.

The same high-precision eigenvector gives \(\Pr[W<19]=3.466155701968961\times10^{-6}\), so a 102,400-shot run has expected count 0.355 of such low-weight samples (approximately 29.9% probability of at least one). Thus the weight-one witness is negligible, but this alone cannot dismiss all low weights: weights 2–18 collectively carry more mass, and their failure status must be screened separately. The distribution is concentrated at weights 27–34, so the high-weight strata are the most important practical screen.\n\nThe correct practical conclusion is therefore narrow: the universal adjacent-pole identity is false on the legal input set, while the discovered weight-one witness has negligible mass under the official distribution. The total failure probability over weights 2–35 remains OPEN until a complete algebraic classification or a sufficiently strong bound is proved.

# DQI 893 — exact local counterexample to the unrestricted carry recurrence

**Parent:** PR #116  
**Status:** EXACT_LOCAL_COUNTEREXAMPLE / PREFIX_REACHABILITY_OPEN  
**No circuit modification; no merge.**

## 1. Claim under audit

The carry reconstruction uses

\[
P_{g-1}^{\rm rec}=P_g\land Z_{24}(N_{g-1}),
\]

where (P_i=[D_i=0]), and the marker is

\[
N_{g-1}=\operatorname{combine}(\texttt{words}[4(g-1):4(g-1)+2]).
\]

The required adjacent-pole identity is therefore

\[
[D_{g-1}=0]=[D_g=0]\land[N_{g-1}=0].
\]

## 2. Pole-relevant exact transition

In the recovered DQI-39 source:
- (GF(2^{12})) uses polynomial (0x1053);
- (K=2048);
- (GF(2^{24})) is represented as (a+b y), (y^2+y=K);
- (kappa_i=(2i)^2+2i+K);
- the head scalar at position (j) in group (g) is (q_{j,g}=\kappa_{\lfloor j/2\rfloor}+\kappa_g);
- the group correction is (c_g=2g).

The head (H_j=a_j+b_jy) is conjugated around the product by
(a_j\mapsto a_j+c_gb_j). The corrected-product operation changes (L), not (D). The Frobenius square on (D) and its inverse square cancel. Thus the pole-relevant state update is exactly

\[
\widetilde H_j=(a_j+c_gb_j)+b_jy,
\]

\[
(D',N')=
\begin{cases}
(N+\widetilde H_0,\ q_{0,g}D),&j=0,\\
(N+\widetilde H_jD,\ q_{j,g}D),&j>0.
\end{cases}
\]

The first line is also the product formula with (D=1).

## 3. Exact witness at the first carried transition

Take group (g=7), with 14 heads:
- (H_1=1);
- (H_j=0) for all (j\ne1);
- initial (N_7=0x05A).

The first two head scalars are

\[
q_{0,7}=q_{1,7}=\kappa_0+\kappa_7=0x05A.
\]

The first step gives (D_1=N_7=0x05A), (N_1=0x05A). The second step gives

\[
D_2=0x05A+1\cdot0x05A=0,
\]

and all remaining zero heads preserve (D_7=0). Exact evaluation in the stated field gives

\[
\boxed{D_7=0,\qquad N_7=0x00005A\ne0.}
\]

The following group-8 chain has heads (H_0,\ldots,H_{13}) as above, followed by
(H_{14}=N_7=0x05A) and (H_{15}=L_7=0), with initial (N_8=0). Its exact output is

\[
\boxed{D_8=0x0006AC\ne0.}
\]

The post-node local shear on (N_7) is (a\mapsto a+14b). Since (N_7=0x05A) has (b=0), the marker remains nonzero after that shear.

Therefore

\[
P_7=1,\qquad P_8=0,\qquad Z_{24}(N_7)=0,
\]

so

\[
P_8\land Z_{24}(N_7)=0\ne1=P_7.
\]

This is an exact algebraic counterexample to the recurrence on the unrestricted local register domain.

## 4. Reproducibility

Run:

```bash
python tests/dqi/carry_adjacent_pole_counterexample.py
```

The script implements only the finite-field operations and pole-relevant state transition. It asserts the witness and prints the exact values. It has no third-party dependencies.

## 5. What this does — and does not — establish

**Established:** the adjacent-pole recurrence is not a formal identity of the unrestricted external-node-chain register transition. It cannot be justified solely by the local group algebra or by the zero-test implementation.

**Not established:** that this witness is reached after the actual prefix of extraction groups 0–6 in the admitted 893 decoder. The prefix uses reversible ordinary-node/jet transformations and local shears. Its image at the entrance to group 7 must be characterized before this local witness can be promoted to a full-decoder counterexample.

The initial 70-by-70 linear map in the recovered final-decoder geometry is invertible (the source's exact row-reduction routine requires a pivot in every column), but that alone does not settle the image of the preceding extraction prefix.

## 6. Required next proof

There are now two possible outcomes:

1. **Prefix exclusion theorem:** prove that every state reachable at the entrance to group 7 satisfies an invariant excluding (D_7=0\land N_7\ne0), and prove the other direction needed for the recurrence.
2. **Reachable counterexample:** construct a legal input whose prefix output equals the witness above (or another state violating the recurrence), then the 893 carry implementation is not exact on the full input domain.

Until one of these is done, the carry recurrence remains **OPEN**, and the carry optimization must not be described as exact.

The public DQI-39 snapshot is not yet byte-verified against the SHA-pinned bundle in log5.pdf; the witness is exact for the recovered source semantics. The pinned source's external-chain-step and group definitions must still be compared byte-for-byte before transferring the result as a certificate for the admitted 893 bundle.

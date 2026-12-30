# D30 — Singer anisotropy, barycentric response, and Q6 Hodge splitting

**Date:** 2026-12-30  
**Purpose:** connect existing formalized results without replacing their hypotheses or upgrading open bridges to theorems.  
**Status:** conditional naturality theorem PROVED; finite permutation-model certificate EXACT; direct Singer symmetry of the standard cubical Q6 Hodge pencil OPEN and obstructed by a concrete non-automorphism witness.

## 1. Existing results: preserve the original theorem boundaries

This dossier consolidates results already developed in the source repository `fabianleonaressi95/theorem`. It does not claim that they were first proved in this dossier.

| Source result | Established content | Boundary that must be retained |
|---|---|---|
| T253, `research/singer_anisotropy/T253_TorsionSinger.md` | Exact order-seven Singer action on the seven nonzero vectors of \\(\\mathbb F_2^3\\); exact Hamming-weight witness; torsion-free flat geometric countermodel with metric anisotropy; separate flat torsionful Cartan toy model | Singer/Hamming anisotropy does not imply torsion. A Q6 torsion contribution remains OPEN. |
| T170, `theorems/T170-extended-jitterbug-homothetic-barycentric-gradient-law.md` | Octahedral support geometry; facewise mean tangential-gradient formula; exponential-tilt barycentre response for the eight face centres; homothetic covariance law | A geometric support calculation is not a proof of the complete mechanical continuation. |
| T171, `theorems/T171-covariance-mediated-barycentric-response-law.md` | General finite-ensemble identity \\(c'=\\operatorname{Cov}_p(v,\\phi)\\); affine specialization \\(c'=\\Sigma g\\); log-partition gradient/Hessian; positivity, anisotropy and diameter bound; moving-landmark derivative | This is a finite-dimensional response theorem, not by itself a discrete de Rham gradient, a constitutive law, or a dynamics. |
| T173, `theorems/T173-q6-vertex-sector-spectral-theorem.md` | Q6 Hamming-degree vertex sectors; exact mass/stiffness scalar formulas; Hodge-1 low clusters with gradient dimension 6 and coexact/curl dimension 15 | The grading is not a left/right or chiral splitting. The Singer action is not a symmetry of the standard cubical Q6 graph. |
| T354, `research/fano_heptagonal_bipyramid/T354_split_hodge_transfer.md` | Q6-to-Q3 split cochain transfer, adapted positive-definite metric for every \\(\\lambda>0\\), exact Hodge-Laplacian intertwining under its hypotheses | The split is \\(\\operatorname{im}P\\oplus\\ker R\\), not automatically binocular left/right; Singer equivariance is not established. |

## 2. T253: anisotropy is not synonymous with torsion

Let
\\[
S=\\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\\end{pmatrix}
\\quad\\text{over }\\mathbb F_2.
\\]
Then \\(S^7=I\\), and it permutes the seven nonzero Fano vectors. But
\\[
e_3=(0,0,1)\\longmapsto Se_3=(1,1,0),
\\qquad \\operatorname{wt}(e_3)=1,quad
\\operatorname{wt}(Se_3)=2.
\\]
This is an exact obstruction to treating the Singer action as a Hamming-isometry.

T253 also supplies an independent real countermodel: an order-seven rotation preserves a flat affine connection with zero torsion but need not preserve a separately chosen constant anisotropic metric. Hence
\\[
\\text{Singer/metric anisotropy}\\not\\Rightarrow\\text{Cartan torsion}.
\\]
The separate flat-but-torsionful Cartan toy model demonstrates a possible odd transport response under orientation reversal. It is not a Q6 realization. The global BBGN torsion mechanism remains OPEN.

## 3. T171: the barycentre responds through covariance

For landmarks \\(v_i\\in\\mathbb R^d\\), positive baseline weights \\(a_i\\), and scalar potentials \\(\\phi_i\\), set
\\[
Z(\\tau)=\\sum_i a_i e^{\\tau\\phi_i},\\qquad
p_i=\\frac{a_i e^{\\tau\\phi_i}}{Z},\\qquad
c=\\sum_i p_i v_i.
\\]
Then
\\[
\\boxed{\\frac{dc}{d\\tau}
=\\operatorname{Cov}_{p}(v,\\phi).}
\\]
If \\(\\phi_i=g^Tv_i+\\phi_0\\), then
\\[
\\boxed{c'=\\Sigma g,\\qquad
\\Sigma=\\sum_i p_i(v_i-c)(v_i-c)^T.}
\\]
Equivalently, for \\(\\Psi(\\theta)=\\log\\sum_i a_i e^{\\theta^Tv_i}\\),
\\[
\\nabla\\Psi=c,\\qquad \\nabla^2\\Psi=\\Sigma\\succeq0.
\\]

This law is the bridge from a real landmark gradient to a barycentric displacement. It is not the same object as the cubical coboundary \\(d_0\\), nor the facewise tangential mean gradient \\(\\mathcal G_F[f]\\) in T170. Those objects can be related only after specifying a map between the landmark space and the cochain complex.

## 4. Conditional Singer naturality of the T171 response

**Theorem (equivariant covariance response).** Let a finite group element act on a finite landmark index set by a permutation \\(\\sigma\\). Suppose the real landmark representation is given by an invertible linear map \\(T\\) satisfying
\\[
v_{\\sigma(i)}=Tv_i,
\\]
and the weights and potentials are transported by
\\[
a'_{\\sigma(i)}=a_i,\\qquad
\\phi'_{\\sigma(i)}=\\phi_i.
\\]
Then the tilted probabilities are permuted, and
\\[
c'=Tc,\\qquad
\\Sigma'=T\\Sigma T^T.
\\]
For an affine potential, the transformed covector is
\\[
g'=T^{-T}g,
\\]
so
\\[
\\boxed{\\Sigma'g'=T\\Sigma g=T\\,\\frac{dc}{d\\tau}.}
\\]
Thus the T171 response is equivariant whenever the landmark realization, weights, and potential are equivariant.

**Proof.** The partition function is unchanged by reindexing. The probability at \\(\\sigma(i)\\) equals the original probability at \\(i\\). Substitution into the definitions of the first and second centered moments gives \\(c'=Tc\\) and \\(\\Sigma'=T\\Sigma T^T\\). Since \\(g'^Tv_{\\sigma(i)}=g^Tv_i\\), the affine potential is preserved. Finally \\(T^T T^{-T}=I\\), so \\(\\Sigma'g'=T\\Sigma g\\). \\(\\square\\)

**Singer specialization.** The seven-point Singer cycle always has an exact permutation representation on \\(\\mathbb R^7\\). In that permutation representation the preceding covariance law is an exact finite-dimensional identity. This is an algebraic lift of the seven-cycle; it is not a geometric embedding of the Fano plane in \\(\\mathbb R^2\\) or \\(\\mathbb R^3\\), and does not provide a Singer-equivariant realization of the base-7 spiral.

The accompanying audit checks the T171 derivative and affine specialization with rational arithmetic and checks covariance naturality under the exact seven-point permutation matrix.

## 5. T173: the actual Q6 gradient/curl decomposition

For the Q6 FEEC two-skeleton, T173 distinguishes the vertex Hamming-degree sectors
\\[
V_k=\\operatorname{span}\\{\\chi_T:|T|=k\\},\\qquad
\\dim V_k=\\binom6k,
\\]
and gives exact formulas for the vertex mass and stiffness pencil. At degree one the low edge Hodge clusters include
\\[
\\lambda_{\\rm grad}=12/7,\\quad
\\dim E_{\\rm grad}=6,
\\]
and
\\[
\\lambda_{\\rm curl}=24/13,\\quad
\\dim E_{\\rm coexact}=15.
\\]
The first is pure exact/gradient; the second is pure coexact/curl in the stated FEEC metric and refinement.

This is a genuine gradient-versus-curl distinction. It is **not** a two-channel left/right split, and the old proposed 3+3 split is explicitly superseded as a basis artefact.

Crucially, T253's Singer matrix changes Hamming weight 1 to 2. Therefore its diagonal action on \\(Q_6=\\mathbb F_2^3\\oplus\\mathbb F_2^3\\) is not an automorphism of the standard Hamming graph or its cubical edges. It consequently does not supply a chain map on the standard cubical cochain complex, and no commutation with the T173 Hodge Laplacian follows. This is the present obstruction, not a missing numerical eigenvalue calculation.

## 6. T354: an exact split-Hodge theorem, but a different splitting

T354 constructs a quotient/section pair \\(p,s\\) between the Q6 and Q3 cubical complexes. On cochains let \\(P=p^*\\) and \\(R=s^*\\). The chain identities give
\\[
RP=I,\\qquad E=PR,\\qquad E^2=E,
\\]
and
\\[
C^k(Q_6)=\\operatorname{im}P_k\\oplus\\ker R_k
\\]
as a direct sum of subcomplexes.

For every \\(\\lambda>0\\), the adapted inner product
\\[
\\langle u,v\\rangle_{k,\\lambda}
=\\langle R_ku,R_kv\\rangle_{Q_3}
+\\lambda\\langle(I-E_k)u,(I-E_k)v\\rangle_{Q_6}
\\]
is positive definite and makes the two summands orthogonal. Under this metric \\(P_k^*=R_k\\), so the Hodge Laplacians intertwine:
\\[
\\boxed{\\mathcal L_k^{Q_6,\\lambda}P_k
=P_k\\mathcal L_k^{Q_3}.}
\\]

**Consequence.** Because the differential preserves both orthogonal summands, its adjoint does too. Hence the Hodge Laplacian is block diagonal with respect to \\(\\operatorname{im}P_k\\oplus\\ker R_k\\), and the exact, coexact, and harmonic subspaces split accordingly.

This is a proved split-Hodge decomposition under T354's hypotheses. It is not a left/right binocular decomposition, and T354 does not establish that the Singer action preserves P, R, E, or the adapted metric.

## 7. What is now proved, and what remains open

| Statement | Status |
|---|---|
| T171 covariance response and affine \\(\\Sigma g\\) law | PROVED (existing theorem) |
| T253 order-seven Fano action and weight-change witness | EXACT_CERTIFICATE (existing audit) |
| T253 torsion-free anisotropic countermodel | PROVED (existing geometric countermodel) |
| T171 covariance law under an equivariant real landmark representation | PROVED (Theorem in §4) |
| Singer seven-cycle permutation lift on \\(\\mathbb R^7\\) and covariance naturality | EXACT_CERTIFICATE (new rational audit) |
| T173 Q6 gradient dimension 6 / coexact dimension 15 | PROVED / EXACT under T173 FEEC hypotheses |
| T354 split-Hodge transfer and adapted-metric intertwining | PROVED under T354 hypotheses; exact matrix certificate at \\(\\lambda=1\\) |
| Singer symmetry of the standard cubical Q6 Hodge pencil | OPEN; the diagonal Singer action is not cubical |
| Identification of T354's two summands with binocular left/right channels | OPEN |
| A map identifying T171's landmark gradient with Q6's discrete \\(d_0\\) or covariant gauge gradient | OPEN |
| A theorem coupling T171 barycentric response separately to exact and coexact Q6 components | OPEN |
| T253 anisotropy generated by BBGN torsion | OPEN |

## 8. Required next construction

A genuine two-sector theorem requires, in this order:

1. Define the two sectors as actual subspaces \\(C_A^k,C_B^k\\) of the same cochain complex, not merely as names for two three-bit blocks.
2. Construct projectors \\(\Pi_A,\Pi_B\\) satisfying \\(\Pi_A+\Pi_B=I\\), \\(\Pi_A\Pi_B=0\\), and \\(d\Pi_s=\Pi_s d\\). If cross-sector boundary terms are nonzero, retain them as coupling blocks rather than discarding them.
3. Specify an inner product and verify that the projectors are orthogonal; only then do the adjoints and Hodge Laplacian split.
4. Specify a real landmark map from cochains to \\(\\mathbb R^d\\), and prove its equivariance under the chosen Singer/sector action. This is what allows T171 to act on the Hodge components.
5. Define the left/right exchange and test the parity of the exact, coexact, and harmonic responses separately.
6. Only after these steps, compare the torsion-odd Cartan transport of T253 with the antisymmetric response.

Until these data exist, do not call the two F2^3 blocks “gradient sector” and “curl sector”: the former are the left/right coordinate channels, while exact/coexact are Hodge types inside a cochain complex. They are different decompositions.

## 9. Reproduction

Run:
```bash
python scripts/audits/q6_singer_barycentric_hodge_compatibility.py
python -m pytest -q tests/test_q6_singer_barycentric_hodge_compatibility.py
```

The audit uses only the Python standard library and rational arithmetic. It checks the finite T171 response identities, the Singer permutation representation on the seven Fano points, covariance naturality, and the non-cubical Singer witness. It does not numerically diagonalize Q6 and does not claim a new Q6 Hodge intertwiner.

## 10. Provenance

Existing source records in `fabianleonaressi95/theorem`:
- `research/singer_anisotropy/T253_TorsionSinger.md`
- `theorems/T170-extended-jitterbug-homothetic-barycentric-gradient-law.md`
- `theorems/T171-covariance-mediated-barycentric-response-law.md`
- `theorems/T173-q6-vertex-sector-spectral-theorem.md`
- `research/fano_heptagonal_bipyramid/T354_split_hodge_transfer.md`

This D30 is a crosswalk and a new conditional naturality theorem; it does not replace those original theorem files or import their entire numerical/mechanical branches.

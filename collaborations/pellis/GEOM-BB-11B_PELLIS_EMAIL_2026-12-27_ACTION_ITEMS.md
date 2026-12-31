# GEOM-BB-11B-P — Latest Pellis correspondence: Cartan IV, shell projections and Q6/SU(2)

**Correspondence:** Stergios Pellis, reply of 27 December 2026 to the 26 December RIFOR–BBGN reconstruction proposal.  
**Attachments sent for review:** *Foundations of Oriented Cartesian Projective Geometry*; *Appendix A — Mathematical Audit and Proposed Refoundation*; *Correction and Geometric Reconstruction of the Golden Spheres Resonance*.  
**Status:** agreed collaborative work plan; mathematical tasks remain to be proved. This addendum supersedes the earlier 3D spherical-shell emphasis as the main Pellis research direction.

## 1. What Pellis explicitly accepts

Pellis welcomes the reconstruction and agrees that:
- numerical agreement is not a mathematical derivation or physical prediction;
- original Pellis Functions and GSR material must be preserved and audited equation by equation, not discarded wholesale;
- each item must be classified as PROVED, EXACT_IDENTITY, NUMERICAL, CONDITIONAL or OPEN (with a further distinction between exact algebraic identities, finite-dimensional operator theorems, geometric theorems, numerical approximations and physical interpretations);
- coefficients in a fine-structure-constant formula must be derived independently of the target value;
- attribution must distinguish original definitions/results, new theorems, independent corrections and collaborative developments.

This is an active collaboration proposal, not endorsement of a completed physical derivation.

## 2. Exact golden shell identities

For \(\varphi=(1+\sqrt5)/2\) and \(R_n=R_0\varphi^{-n}\),
\[
d_n=R_n-R_{n+1}=R_0\varphi^{-(n+2)}
\]
because \(1-\varphi^{-1}=\varphi^{-2}\). The finite sum telescopes:
\[
\sum_{n=0}^{N}d_n=R_0-R_{N+1},
\qquad
\sum_{n=0}^{\infty}d_n=R_0.
\]
These are exact algebraic/geometric identities. Pellis's next question is stronger: can the golden scaling emerge from the intrinsic geometry, a variational principle, symmetry or spectral constraint rather than being imposed as a free parameter?

## 3. Cartan domain \(D^{IV}_5\): first mathematical milestone

Use
\[
D^{IV}_5=\{z\in\mathbb C^5:
1-2|z|^2+|z\cdot z|^2>0,\ |z\cdot z|<1\},
\]
with \(z\cdot z=\sum_{j=1}^5z_j^2\), and the symmetric-space description
\[
SO_0(5,2)/(SO(5)\times SO(2)).
\]
It is a rank-two bounded symmetric domain. A single Bergman distance \(r_B(z)\) is a useful first radial variable, but does not encode the complete invariant radial geometry.

The first task is to derive, rather than quote:
1. the Bergman kernel and its normalization;
2. the Bergman metric \(g_{i\bar j}=\partial_i\partial_{\bar j}\log K\);
3. the invariant volume measure;
4. the geodesic distance normalization;
5. the maximal abelian radial coordinates and Weyl chamber;
6. the radial Jacobian from the restricted-root system.

Pellis specifically requests an independent verification of
\[
J(t_1,t_2)=
\sinh(t_1-t_2)\sinh(t_1+t_2)
\sinh^3(t_1)\sinh^3(t_2).
\]
The natural candidate Weyl chamber is \(t_1>t_2>0\), but the coordinate normalization, root multiplicities and any global constant must be derived from the chosen Cartan/Bergman metric. Do not treat the displayed density as certified until this is done.

Given a verified density \(J\), the radial Laplacian is
\[
\Delta_{\rm rad}f=
\frac1J\left[
\partial_{t_1}(J\partial_{t_1}f)+
\partial_{t_2}(J\partial_{t_2}f)
\right].
\]
The corresponding weighted Hilbert space is \(L^2(\Omega,J\,dt_1dt_2)\), with quadratic form
\[
Q[f]=\int_\Omega
(|\partial_{t_1}f|^2+|\partial_{t_2}f|^2)J\,dt_1dt_2.
\]
Specify the domain, boundary conditions and closure; prove self-adjointness of the associated nonnegative operator. Do not assume the spectrum is discrete: establish compactness of the form-domain embedding or analyze the continuous spectrum.

## 4. Shell localization is not spectral projection

Pellis identifies an important operator-theoretic distinction:
- a geometric shell projection \(P_{m,n}\) is multiplication by the indicator of a measurable region in \((t_1,t_2)\);
- a spectral projection \(E_\Delta(-\Delta_B)\) is defined by the Borel functional calculus of the self-adjoint Laplace–Beltrami operator.

These are not automatically equal and need not commute. For a sharp shell \(P=\chi_S\), the formal commutator with the Laplacian contains interface distributions:
\[
[-\Delta_B,\chi_S]f
=-(\Delta_B\chi_S)f-2\langle\nabla\chi_S,\nabla f\rangle,
\]
interpreted distributionally or via quadratic forms. Compute this for rank-two shell boundaries, identify the appropriate trace/jump conditions, and test whether any smoothed shell windows or special invariant subspaces yield a controlled commutator. The shell weights
\[
w_{m,n}=\int_{S_{m,n}}|\Psi|^2\,d\mu_B
\]
are geometric localization probabilities when \(\Psi\) is normalized and the regions partition its support; they are not spectral projection weights unless an additional commutation/reduction result is proved.

## 5. Q6: preserve and prove the exact scalar result

Pellis endorses the finite-dimensional scalar intertwining as a valuable theorem in its own right. For \(Q_6=(\mathbb Z_2)^6\), the antipodal translation \(J(v)=v+\mathbf1\) commutes with the scalar graph Laplacian. For the two-component embedding
\[
Ue_v=\frac1{\sqrt2}
(e_v\otimes|+\rangle+e_{v+\mathbf1}\otimes|-\rangle),
\]
verify exactly
\[
U^\dagger U=I,\qquad \tau U=UJ,\qquad L_PU=UL_Q.
\]
Document the reducing subspaces and spectrum. Keep the theorem finite-dimensional: it does not prove a continuous two-sheeted spacetime or a Cartan-domain limit.

## 6. SU(2) deck covariance: resolve the \(R\) versus \(R^{-1}\) convention

For edge transporters \(A_i(v)\in SU(2)\), Pellis asks for the full derivation with both forward and reverse edges. With
\[
(J_R\psi)(v)=R\psi(v+\mathbf1),
\]
the displayed candidate covariance is
\[
A_i(v+\mathbf1)=R A_i(v)R^{-1}.
\]
However, depending on whether the deck action acts on the fibre by \(R\) or \(R^{-1}\), and on the convention for directed-edge transport, the conjugation can reverse. Do not choose by inspection: substitute the definition into the full covariant graph Laplacian, compute \(L_AJ_R-J_RL_A\) on a generic field, and derive the necessary and sufficient forward- and reverse-edge conditions. Then test the actual RGS–PRISM transporter data exactly, including exceptional edges and residuals. Only after this can one claim a reducing-sector decomposition.

## 7. Separate mathematical manuscripts

Pellis specifically welcomes two independent manuscripts:
1. **Cartan IV / Bergman spectral geometry:** kernel, metric, invariant measure, rank-two radial coordinates, restricted roots, Jacobian, self-adjoint Laplacian, shell localization and spectrum.
2. **Q6 operator theory:** exact scalar intertwining, antipodal reducing sectors, SU(2) transport, deck covariance and discrete-to-continuum programme.

A bridge between them requires explicit approximation maps, compatible measures and quadratic forms, Mosco/recovery-sequence estimates, and operator/spectral convergence. A single 64-vertex hypercube cannot establish a continuum limit.

## 8. Fine-structure constant and original Pellis Functions

Preserve the original expression and all original Pellis Functions as source-level mathematical objects. The exact algebraic evaluation of the golden-ratio expression is separate from the claim that it derives \(\alpha^{-1}\). The coefficients 360, 2 and 3, exponents, normalizations and residual terms must be independently derived.

A physical derivation requires an independently specified gauge field, kinetic normalization, matter coupling and, where relevant, renormalization prescription and scale. The Wyler expression and original GSR number are comparison targets, not construction inputs.

## 9. Attribution and collaboration record

Maintain a provenance ledger separating:
- original Pellis definitions, functions and GSR claims;
- exact algebraic/geometric identities;
- Naressi's independent corrections and newly constructed operator/geometric results;
- collaborative results with explicit contributors;
- numerical observations and physical conjectures.

Do not rewrite an original Pellis equation as if it were a new BBGN definition. Preserve original versions and record corrections as separate, traceable entries.

## 10. Immediate deliverables

1. Exact derivation of the \(D^{IV}_5\) Bergman kernel, metric and normalization.
2. Restricted-root table, Weyl chamber and proof of the displayed \(J(t_1,t_2)\).
3. Correct radial Laplacian, closed quadratic form, self-adjoint realization and spectral type.
4. Geometric-shell/spectral-projection commutator calculation.
5. Exact proof package for the scalar Q6 intertwiner.
6. Exact forward/reverse SU(2) deck-covariance calculation for actual transporter data.
7. Source-level theorem-by-theorem audit of all original Pellis Functions.
8. Two separate manuscript outlines and a contribution/provenance ledger.

## 11. Epistemic ledger

| Item | Status |
|---|---|
| Golden shell thickness and telescoping sum | EXACT_IDENTITY |
| Definition of \(D^{IV}_5\) and rank two | STANDARD MATHEMATICS |
| Displayed radial density \(J(t_1,t_2)\) in the chosen normalization | OPEN pending root/metric derivation |
| Weighted radial divergence operator given \(J\) | EXACT conditional on \(J\) |
| Self-adjoint spectral realization and spectral type | OPEN |
| Shell localization weights | EXACT under normalization/measurability |
| Geometric shell projection equals spectral projection | OPEN; generally not assumed |
| Scalar Q6 double-cover intertwining | PROVED in specified finite model, subject to complete certificate |
| SU(2) deck covariance for actual transporters | OPEN pending exact convention and computation |
| Cartan IV–Q6 continuum/spectral equivalence | OPEN |
| Fine-structure constant derivation | OPEN |

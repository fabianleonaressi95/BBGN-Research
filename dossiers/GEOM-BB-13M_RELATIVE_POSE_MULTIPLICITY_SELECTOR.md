# GEOM-BB-13M — Relative binocular pose and the Spin(6) multiplicity doublet

**Parent:** GEOM-BB-13G–13L.  
**Question:** Can the relative pose \(Q_{\rm bin}=R_L^{-1}R_R\) select one of the two \(SU(2)_L\)-doublets in the restriction of a chiral Spin(6) spinor?

## 1. Representation-theoretic carrier

From GEOM-BB-13L, for either chiral spin module,
\[
S^\pm\big|_{SU(2)_L\times SU(2)_R}\simeq
\mathbb C^2_L\otimes\mathbb C^2_R.
\]
The first factor is the \(SU(2)_L\) spin doublet; the second is its multiplicity space. Restricting to \(SU(2)_L\) alone gives two equivalent copies of \(\mathbf 2\).

By Schur's lemma, every operator commuting with the \(SU(2)_L\) action has the form
\[
I_2\otimes M,\qquad M\in\operatorname{End}(\mathbb C^2_R).
\]
Thus a candidate selection must act on the multiplicity factor, not on the physical doublet factor.

## 2. Relative pose acts on multiplicity

The relative rotation \(Q_{\rm bin}=R_L^{-1}R_R\in SO(3)\) is invariant under a common change of observer frame \(R_a\mapsto SR_a\). Choose a lift \(q\in SU(2)_R\) with \(\pi(q)=Q_{\rm bin}\). The lift acts on the multiplicity factor:
\[
I_2\otimes q.
\]
The two lifts \(q\) and \(-q\) induce the same \(SO(3)\) pose, but differ on spinors by the central sign.

Write
\[
q=aI-i\,\mathbf v\cdot\boldsymbol\sigma,\qquad
a^2+\|\mathbf v\|^2=1.
\]
For \(\mathbf v\ne0\), set \(\mathbf n=\mathbf v/\|\mathbf v\|\). Then
\[
P_\pm(\mathbf n)=\frac12(I\pm\mathbf n\cdot\boldsymbol\sigma)
\]
are Hermitian rank-one orthogonal projectors:
\[
P_\pm^2=P_\pm,\quad P_+P_-=0,\quad P_++P_-=I,\quad
\operatorname{tr}P_\pm=1.
\]
They define two \(SU(2)_L\)-stable rank-two subspaces
\[
\mathcal S_\pm=\mathbb C^2_L\otimes\operatorname{im}P_\pm.
\]
These are the two multiplicity-line candidates. This construction is spectral and not an arbitrary choice of a projector.

## 3. What is and is not determined by \(Q_{\rm bin}\)

The adjoint map \(SU(2)\to SO(3)\) forgets the sign of the lift. Under \(q\mapsto-q\), \(\mathbf v\mapsto-\mathbf v\), hence
\[
P_+(q)\longleftrightarrow P_-(q).
\]
Therefore the unordered pair \(\{\mathcal S_+,\mathcal S_-\}\) is determined by the relative pose, while the labels \(+\) and \(-\) require a lift/sign convention.

There is a useful local refinement. On the principal rotation chart \(0<\theta<\pi\), the rotation \(Q_{\rm bin}\) has a unique principal axis-angle logarithm
\[
Q_{\rm bin}=\exp(\theta[\mathbf n]_\times),\qquad 0<\theta<\pi.
\]
This fixes the lift with positive scalar part and orders the two projectors relative to the oriented principal axis. The construction is equivariant under common frame rotations. It does **not** extend continuously as a globally ordered choice over all of \(SO(3)\): the principal axis is undefined at the identity, and the angle-\(\pi\) locus is the branch cut where the axis orientation/lift choice is ambiguous.

At \(Q_{\rm bin}=I\), the multiplicity action is scalar and has no distinguished eigenline. At a half-turn, the two eigenspaces remain defined as an unordered pair, but the ordering is not fixed by \(SO(3)\) data alone.

## 4. No global \(SU(2)_R\)-equivariant line selector

There is no complex line \(\ell\subset\mathbb C^2_R\) invariant under the full fundamental \(SU(2)_R\) action. The fundamental representation is irreducible. Equivalently, if a rank-one projector \(P\) commuted with every \(q\in SU(2)\), Schur's lemma would force \(P\) to be scalar, impossible for a rank-one projector in dimension two.

Consequently, no global selection of one multiplicity doublet can be made from the \(SU(2)_R\)-symmetric Clifford data alone. A noncentral relative pose reduces the stabilizer and supplies an axis, allowing a local spectral splitting; the degenerate and branch-cut cases prevent a globally continuous ordered selection.

## 5. Fano/Singer status

The Fano local \(C_3\) construction supplies an oriented cyclic structure only after choosing an orientation on a particular Fano line. The stabilizer of a line induces the full \(S_3\), so a global \(GL(3,2)\)-equivariant cyclic orientation was already shown impossible in GEOM-BB-13A.

No canonical homomorphism from the Fano/Singer action to the present \(SU(2)_R\) multiplicity action has yet been constructed. Therefore Fano/Singer cannot presently be invoked to resolve the lift sign or select one of the two lines. A proposed map must be an explicit intertwiner and must pass the global stabilizer test.

## 6. Exact audit

The companion audit uses a rational unit quaternion
\[
q=\frac35 I-i\frac45\,\mathbf n\cdot\boldsymbol\sigma,
\qquad
\mathbf n=(2/3,-1/3,2/3),
\]
and exact rational/complex arithmetic to check the projector identities, eigenline exchange under \(q\mapsto-q\), conjugation covariance, and common-frame invariance of \(Q_{\rm bin}\). The audit certifies these finite algebraic identities; it does not prove a physical binocular interpretation.

## 7. Claim ledger

| Claim | Status |
|---|---|
| Multiplicity space of the \(SU(2)_L\)-doublet is \(\mathbb C^2_R\) | PROVED |
| Relative \(SU(2)_R\) lift acts on multiplicity | PROVED, given the subgroup embedding of 13L |
| Spectral rank-one projectors for noncentral \(q\) | PROVED |
| Unordered pair of candidate doublets determined by \(Q_{\rm bin}\) | PROVED |
| Ordered local selection on principal chart \(0<\theta<\pi\) | PROVED |
| Global continuous ordered selection over all \(SO(3)\) | IMPOSSIBLE |
| Full \(SU(2)_R\)-equivariant line selector | IMPOSSIBLE |
| Exact rational projector audit | EXACT_CERTIFICATE |
| Fano/Singer-to-\(SU(2)_R\) intertwiner | OPEN |
| Physical identification with ocular channels / Wigner spin | OPEN |
| Coupling to BBGN torsion | OPEN |

## 8. Literature

The representation-theoretic inputs are standard: the Schur lemma and irreducibility of the fundamental \(SU(2)\) representation; the double cover \(SU(2)\to SO(3)\); and the principal axis-angle/logarithm chart for rotations. See B. C. Hall, *Lie Groups, Lie Algebras, and Representations* (Spin groups and representation theory), and S. Weinberg, *The Quantum Theory of Fields*, Vol. I, Chapter 2 (Wigner little group and spin). The binocular invariant \(R_L^{-1}R_R\) and the Fano orientation obstruction are inherited from GEOM-BB-13G and 13A, respectively.

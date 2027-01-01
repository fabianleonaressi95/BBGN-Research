# GEOM-BB-13K — Wigner rotation, SL(2,C) spin lift, and Hermitian quadrimomentum

**Parent:** GEOM-BB-13G/H/I/J and GEOM-BB-13 quaternionic–Hermitian momentum bridge.  
**Convention:** \(\eta=\operatorname{diag}(1,-1,-1,-1)\), \(P_H=p^0I+\mathbf p\cdot\boldsymbol\sigma\), and canonical rotation-free boosts.  
**Scope:** massive future-timelike momentum first; the massless little group is treated separately.  
**Epistemic status:** Wigner construction and spin lift PROVED; rational Lorentz example EXACT_CERTIFICATE; physical identification with the two ocular Majorana triplets OPEN.

## 1. Relative tetrad and momentum

Let the two tetrads be compared in the same tangent space (or after a specified parallel transport), and let
\[
\Lambda=E_L^{-1}E_R\in SO^+(1,3).
\]
For a future-timelike momentum \(p\) with mass \(m>0\), write \(u=p/m\), so \(u^2=1\) and \(u^0>0\). Let \(B(u)\) be the unique rotation-free boost taking \(e_0\) to \(u\).

The transformed unit momentum is \(u'=\Lambda u\). The canonical Wigner rotation is
\[
\boxed{W(\Lambda,u)=B(u')^{-1}\Lambda B(u).}
\]
It fixes the rest vector:
\[
W(\Lambda,u)e_0=e_0.
\]
Because it is proper Lorentz and fixes \(e_0\), it has the form
\[
W(\Lambda,u)=\operatorname{diag}(1,R_W),\qquad R_W\in SO(3).
\]
This is momentum-dependent. It is not, in general, the same as the boost–rotation residual \(B(\Lambda e_0)^{-1}\Lambda\) of GEOM-BB-13J. They coincide for a particle initially at rest (\(u=e_0\)).

## 2. Why Wigner rotation appears

The canonical boost identifies each massive momentum fibre with a rest-frame spin space. The sequence
\[
e_0\xrightarrow{B(u)}u
\xrightarrow{\Lambda}u'
\xrightarrow{B(u')^{-1}}e_0
\]
returns to the rest frame, so the resulting Lorentz transformation belongs to the stabilizer of \(e_0\), namely \(SO(3)\). Its spin action is the Wigner rotation.

For a massive one-particle state of spin \(j\), the induced representation acts on the rest spin labels by the Wigner matrix \(D^{(j)}(W)\). The Wigner rotation is therefore not a new independent physical force; it records the mismatch between canonical rest-frame identifications under Lorentz transformations.

## 3. Explicit spinorial lift in SL(2,C)

Represent a unit future timelike vector by the positive Hermitian determinant-one matrix
\[
U(u)=u^0I+\mathbf u\cdot\boldsymbol\sigma,
\qquad \det U=1.
\]
Its canonical positive Hermitian square root is
\[
\boxed{
b(u)=\frac{U(u)+I}{\sqrt{2(u^0+1)}}
=\sqrt{\frac{u^0+1}{2}}I+
\frac{\mathbf u\cdot\boldsymbol\sigma}{\sqrt{2(u^0+1)}}.
}
\]
Direct use of \(U^2-2u^0U+I=0\) gives \(b(u)^2=U(u)\) and \(\det b(u)=1\).

Let \(A_\Lambda\in SL(2,\mathbb C)\) be either lift of \(\Lambda\), with
\[
U(\Lambda u)=A_\Lambda U(u)A_\Lambda^\dagger.
\]
The spinorial Wigner element is
\[
\boxed{
w(\Lambda,u)=b(\Lambda u)^{-1}A_\Lambda b(u).
}
\]
It obeys
\[
w w^\dagger=I,\qquad\det w=1,
\]
hence \(w\in SU(2)\), and it covers \(R_W\). Replacing \(A_\Lambda\) by \(-A_\Lambda\) changes \(w\) to \(-w\), the usual double-cover ambiguity. In spin-\(j\), the sign acts as \((-1)^{2j}\).

For the special rest input \(u=e_0\), \(b(u)=I\), so \(w=b(\Lambda e_0)^{-1}A_\Lambda\): this is the spin lift of the residual spatial rotation in GEOM-BB-13J.

## 4. Quadrimomentum covariance

With the Hermitian momentum matrix already used in GEOM-BB-13,
\[
P_H=\frac{E}{c}I+\mathbf p\cdot\boldsymbol\sigma,
\qquad \det P_H=\frac{E^2}{c^2}-|\mathbf p|^2=m^2c^2,
\]
the Lorentz spin lift acts by
\[
\boxed{P_H' = A_\Lambda P_H A_\Lambda^\dagger.}
\]
The determinant is invariant because \(\det A_\Lambda=1\). If \(p\) is the four-momentum, its normalized vector is \(u=p/(mc)\) in units where the time component is \(E/c\); this convention keeps \(u^2=1\).

The Wigner rotation acts on the rest-frame spin degree of freedom, while \(A_\Lambda P_HA_\Lambda^\dagger\) transports the momentum. These are related by the canonical-boost factorisation, but they are not the same operation.

## 5. Relation to the two Majorana triplets

In the ordered Q6 carrier
\[
V_6=V_L\oplus V_R,
\qquad V_L=\langle\gamma_1,\gamma_2,\gamma_3\rangle,
\quad V_R=\langle\gamma_4,\gamma_5,\gamma_6\rangle,
\]
a spatial rotation \(R_W\) can act on the two vector triplets by a specified block representation, for example the diagonal action \(\operatorname{diag}(R_W,R_W)\) when the two frames undergo the same Wigner rotation. The corresponding Clifford automorphism is implemented by a Spin(6) lift of this *Euclidean spatial* action.

Separately, the induced particle spin space transforms by \(D^{(j)}(w)\). In particular, the Fock spinor built from six Majorana generators is not automatically a physical spin-\(1/2\) particle representation: the chosen SU(2) action on the Fock space and the physical one-particle subspace must be specified. Nor does the existence of two vector triplets prove that they are two eyes in a physical observer model.

For distinct momenta or distinct tetrad transport paths, the Wigner rotations can differ. The common diagonal action is a special case, not a universal identity.

## 6. Massless momentum: do not reuse the massive formula blindly

A null momentum has no rest frame and cannot be normalized to \(u^2=1\). Its little group is isomorphic (up to cover) to the Euclidean group \(ISO(2)\), not \(SO(3)\). For finite-helicity massless representations, the translational part acts trivially and the physical label is helicity; the induced transformation is a phase. Thus the massive canonical-boost Wigner rotation formula must be replaced by a null-standard-momentum construction for photons. This matters for the Maxwell/helicity part of the wider programme.

## 7. Exact rational audit

The accompanying audit uses rational 4×4 Lorentz matrices and a rational future-timelike momentum. It verifies:
- \(\Lambda\) and the canonical boosts preserve \(\eta\);
- \(W=B(\Lambda u)^{-1}\Lambda B(u)\) fixes \(e_0\);
- the residual 3×3 block is orthogonal with determinant +1;
- the Wigner rotation is nontrivial for the selected non-collinear configuration;
- for \(u=e_0\), it reduces to the residual rotation of GEOM-BB-13J;
- the Hermitian momentum determinant is invariant under the induced Lorentz map (equivalently, the Lorentz mass shell is preserved).

This exact rational audit certifies the real Lorentz geometry. The displayed \(SL(2,\mathbb C)\) and \(SU(2)\) formulas are proved algebraically in the text; the audit does not claim to be a machine-checked proof of every complex spinor identity.

### Explicit SU(2) matrix in the rational example

For the audited rotation, \(\cos\theta=12/13\) and \(\sin\theta=5/13\). Its two SU(2) lifts are
\[
w_\pm=\pm\begin{pmatrix}
(5-i)/\sqrt{26}&0\\
0&(5+i)/\sqrt{26}
\end{pmatrix}.
\]
They are unitary, have determinant one, and induce the same SO(3) rotation. The sign is the nontrivial kernel of \(SU(2)\to SO(3)\). This closed form is an algebraic consequence of the exact rational rotation matrix; the Python certificate checks the underlying SO(3) matrix over \(\mathbb Q\), not a floating-point approximation of this radical-valued spinor.

## 8. Claim ledger

| Claim | Status |
|---|---|
| Canonical Wigner element fixes rest momentum | PROVED |
| Wigner element lies in SO(3) | PROVED |
| Wigner angle depends on momentum and canonical-boost convention | PROVED |
| SL(2,C) lift formula gives an SU(2) element | PROVED |
| Hermitian quadrimomentum covariance and determinant invariance | PROVED |
| Rational non-collinear Lorentz example | EXACT_CERTIFICATE |
| Equality with GEOM-BB-13J residual for rest input | PROVED |
| Physical spin representation on a selected Q6 Fock subspace | OPEN |
| Identification with two ocular Majorana triplets | OPEN |
| Massless helicity lift within the same Q6 binocular construction | OPEN |

## 9. Literature

1. S. Weinberg, *The Quantum Theory of Fields*, Vol. I, Chapter 2: Poincaré-group representations, standard boosts, and Wigner rotations.
2. W. Polyzou, *Representations of relativistic particles of arbitrary spin in Poincaré, Lorentz, and Euclidean frames*, discussion of canonical and helicity boosts and their Wigner rotations: https://homepage.physics.uiowa.edu/~wpolyzou/papers/reps/representations_6.pdf
3. N. Menotti, *Lectures on Gravitation*, §§1.4–1.5: Hermitian matrices, SL(2,C), rotations and boosts: https://osiris.df.unipi.it/~menotti/lecturesgravbook.pdf
4. *Relativistic effect of entanglement in fermion-fermion scattering*, Phys. Rev. D 97, 016011 (2018), DOI: 10.1103/PhysRevD.97.016011: explicit induced-representation Wigner rotation formula.
5. *Bundle Structure of Massless Unitary Representations of the Poincaré Group*, Int. J. Theor. Phys. (2024), DOI: 10.1007/s10773-024-05612-z: massive Wigner rotation and massless little-group distinctions.

These sources support the standard representation-theoretic constructions. The Q6 comparison and its open proof obligations are the specific synthesis proposed in this dossier.

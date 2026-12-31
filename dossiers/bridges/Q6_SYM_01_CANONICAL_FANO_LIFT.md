# Q6-SYM-01 / Q6-LIFT-02 — Exact symmetry groups and the canonical Fano evaluation lift

**Framework:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN)  
**Repository:** \`fabianleonaressi95/BBGN-Research\`  
**Branch:** \`research/q6-symmetry-canonical-fano-lift\`  
**Scope:** exact finite-field symmetry and the canonical embedding of the three-axis/two-channel seed into paired Fano coordinates.

## Executive result

This dossier separates three objects that must not be conflated:

1. the six-bit Q6 state space, with three axes in each of two channels;
2. the seven-coordinate Fano evaluation representation of each channel;
3. Kim's fourteen-coordinate diagonal-coherent code constructions.

The canonical axis-to-Fano map is the evaluation map
\[
\sigma:E=\mathbb F_2^3\longrightarrow\mathbb F_2^7,\qquad
\sigma(u)_\phi=\phi(u),\quad
\phi\in E^*\setminus\{0\}.
\]
It is injective and has image the binary simplex code
\[
S_7=[7,3,4]_2.
\]
The two-channel lift is
\[
J:E_L\oplus E_R\longrightarrow\mathbb F_2^{14},\qquad
J(u_L,u_R)=(\sigma(u_L),\sigma(u_R)).
\]
It is injective, has dimension six, and its image is
\[
S_7\oplus S_7=[14,6,4]_2.
\]

**Important correction in interpretation:** the canonical six-dimensional Q6 lift is not itself Kim's optimal \([14,6,5]_2\) extension. It is the paired simplex subcode \([14,6,4]_2\) inside \(H_7\oplus H_7\). Its diagonal three-dimensional subspace is the doubled simplex code \([14,3,8]_2\), which lies inside the doubled Hamming core
\[
D=\{(u,u):u\in H_7\}.
\]
The full four-dimensional doubled Hamming core is a larger object than the diagonal image of the original six-bit Q6 seed. This dimension distinction is essential.

## 1. Q6 state space and coordinate conventions

Let
\[
E=\langle e_X,e_Y,e_Z\rangle_{\mathbb F_2}\cong\mathbb F_2^3,
\qquad Q_6=E_L\oplus E_R.
\]
A channel-ordered state is
\[
q=(x_L,y_L,z_L\mid x_R,y_R,z_R).
\]
The code module uses seven Fano labels in each channel. The existing graph module stores bits interleaved as
\[
(x_L,x_R,y_L,y_R,z_L,z_R).
\]
The new implementation provides explicit conversion functions; it never silently identifies these two orders.

The diagonal agreement subspace is
\[
\Delta=\{(u,u):u\in E\},
\]
of dimension three. Channel exchange \(\tau(u_L,u_R)=(u_R,u_L)\) fixes \(\Delta\) pointwise.

## 2. Three different symmetry groups

### 2.1 Independent channel basis changes and the diagonal stabilizer

Before imposing a coupling condition, the two channels admit independent basis changes:
\[
(g_L,g_R)\in GL(E_L)\times GL(E_R).
\]
Adding channel exchange gives the wreath-product action
\[
G_Q=(GL(3,2)\times GL(3,2))\rtimes C_2,
\qquad |G_Q|=168^2\cdot2=56,448.
\]
The exchange interchanges the two GL factors.

The agreement diagonal
\[
\Delta=\{(u,u):u\in E\}
\]
is preserved by \((g_L,g_R)\) exactly when \(g_L=g_R\). Its stabilizer in \(G_Q\) is therefore
\[
G_\Delta=\operatorname{diag}(GL(3,2))\times C_2,
\qquad |G_\Delta|=168\cdot2=336.
\]
This is the group relevant to the doubled Hamming diagonal core: independent changes of basis in the two blocks preserve \(H_7\oplus H_7\), but generally do not preserve the equality condition defining \(D\).

The canonical evaluation lift is in fact equivariant under the **full** product group, because each Fano block can transform under its own contragredient permutation. The doubled Hamming core is preserved only by the diagonal stabilizer above.

A general \(GL(3,2)\) element changes the named Cartesian basis; it does not preserve each named X, Y, Z axis separately.

### 2.2 Symmetries preserving the paired Cartesian slots

On the six interleaved slots
\[
(X_L,X_R,Y_L,Y_R,Z_L,Z_R),
\]
the permutations preserving the three unordered axis pairs form the wreath product
\[
C_2\wr S_3,\qquad |C_2\wr S_3|=2^3\,3!=48.
\]
Only the six simultaneous axis permutations together with the global L/R exchange preserve the global channel split. That subgroup has order
\[
|S_3\times C_2|=12.
\]
The remaining 36 elements (six nonuniform within-pair swap patterns, each combined with an axis permutation) preserve the unordered pair partition but mix the global left/right channel assignment. They are not automatically symmetries of the two-block Fano code.

The frame-permutation subgroup \(S_3\) is embedded in \(GL(3,2)\) by permutation matrices and has order six.

### 2.3 Antipodality is affine, not a coordinate permutation

The six-cube antipode is
\[
A(q)=q+\mathbf a,\qquad
\mathbf a=(1,1,1\mid1,1,1).
\]
It is a translation of the binary state space, not a linear basis change and not the channel exchange. Since \(J\) is linear,
\[
J(A(q))=J(q)+J(\mathbf a).
\]
Thus the canonical lift transports antipodality to a definite translation of the fourteen Fano coordinates.

However, \(\mathbf a\) is not fixed by every \(g\in GL(3,2)\). Consequently the single antipodal translation is not central under the full \(GL(3,2)\) action:
\[
gA_{\mathbf a}g^{-1}=A_{g\mathbf a}.
\]
The family of diagonal translations is stable under \(GL(3,2)\), but one selected translation should not be claimed to commute with the entire group.

## 3. The canonical Fano evaluation map

Index the seven nonzero covectors by their binary labels
\[
P=E^*\setminus\{0\}=\{1,2,\ldots,7\}.
\]
For \(u\in E\), define
\[
\sigma(u)=\bigl(\phi(u)\bigr)_{\phi\in P}.
\]
The seven covectors span \(E^*\), so \(\sigma\) is injective. Its image is the simplex code
\[
S_7=\operatorname{row}(P_0)\cong[7,3,4]_2,
\]
where \(P_0\) is the \(3\times7\) matrix with the seven nonzero covectors as columns.

The Hamming code is the dual:
\[
H_7=S_7^\perp=\ker(P_0)\cong[7,4,3]_2.
\]
Moreover \(S_7\subseteq H_7\), because
\[
P_0P_0^T=0
\]
over \(\mathbb F_2\): every coordinate occurs in four nonzero covectors and every pair of coordinates occurs together twice.

Hence the diagonal Q6 image
\[
\{(\sigma(u),\sigma(u)):u\in E\}
\]
is a three-dimensional subcode of the four-dimensional doubled Hamming core \(D\). It is not the whole core.

## 4. Exact equivariance

Let \(g\in GL(E)\) act on axis vectors by \(u\mapsto gu\). The induced action on covector labels is contragredient:
\[
\phi\longmapsto\phi\circ g^{-1}.
\]
Then
\[
(\phi\circ g^{-1})(gu)=\phi(u).
\]
Therefore the coordinate permutation induced on the seven Fano positions intertwines the evaluation map:
\[
\sigma(gu)=\rho_F(g)\sigma(u).
\]
Applying the same permutation to both channels and allowing channel exchange gives
\[
\boxed{J\bigl((g\oplus g)\tau^\epsilon q\bigr)
=\bigl(\rho_F(g)\oplus\rho_F(g)\bigr)\tau^\epsilon J(q)}
\]
for every \(g\in GL(3,2)\) and \(\epsilon\in\{0,1\}\), with \(\tau\) the channel swap.

The audit checks the diagonal-stabilizer identity for all 168 group elements, all 64 Q6 states, and both channel-swap choices: 21,504 exact intertwining checks. It also checks each independent GL factor against all states and both swap choices (with the other factor fixed to the identity): 43,008 further checks. Since the representation is blockwise, these two factor checks establish the product-group identity for every pair \((g_L,g_R)\).

## 5. What this says — and does not say — about Kim's \([14,6,5]\) code

The canonical map proves that Q6 supplies a six-dimensional, fully Fano-equivariant representation on fourteen paired evaluation positions. Its image is \([14,6,4]_2\), not \([14,6,5]_2\).

Kim's \([14,6,5]_2\) extension contains the full doubled Hamming core and is dimension-optimal for its diagonal-coherence specification. The full \(GL(3,2)\)-invariant extension of dimension six is ruled out by the no-go theorem already recorded in PR #68. Therefore the particular optimal extension cannot be identified with the canonical equivariant image without an additional proof; the current dossier makes no such claim.

The compact Plotkin code
\[
[14,5,6]_2
\]
is fully \(GL(3,2)\)-invariant and contains the full doubled Hamming core, but it has dimension five. The canonical Q6 image has dimension six and distance four. These are different subspaces serving different purposes. In particular, do not claim that the canonical six-dimensional lift is contained in the compact \([14,5,6]\) code.

The correct bridge is representation-theoretic: Q6 maps canonically into the paired Fano coordinate space, while Kim's optimal extension is a further code-selection problem constrained by diagonal coherence and distance. The no-go theorem identifies the obstruction to making that selected dimension-six code fully invariant.

## 6. Consequence for the Q6 anisotropic geometric neural network

The map \(J\) gives a fixed, exact feature lift:
\[
\mathbb F_2^6\overset{J}{\longrightarrow}S_7\oplus S_7
\subset\mathbb F_2^{14}.
\]
A neural model can therefore receive Fano-evaluation features without learning an arbitrary 6-to-14 projection. The group action is explicit and testable.

A principled architecture can keep separate:
- the three axis components in the left channel;
- the three axis components in the right channel;
- the seven Fano evaluations in each channel;
- the diagonal agreement features;
- the channel-exchange action;
- the affine antipodal translation.

For real-valued neural features, the same coordinate permutations can be used as exact permutation representations. An equivariant layer must satisfy
\[
F(\rho_Q(g)x)=\rho_F(g)F(x).
\]
The present certificate proves the finite linear lift and its symmetry. It does not yet establish predictive benefit. The next neural step is to implement this fixed lift and an exactly equivariant permutation layer, then compare it against the previous anisotropic/isotropic baselines and the constant predictor on the held-out patch benchmark.

## 7. Exact certificate and reproduction

The standard-library audit verifies:
- all 168 elements of \(GL(3,2)\);
- the 48 pair-partition slot permutations;
- the 12 global-channel-preserving slot permutations;
- the six frame-axis permutations;
- injectivity and the \([7,3,4]_2\) simplex weight spectrum;
- containment of the simplex code in the Hamming code;
- the 56,448-element abstract product group order and its 336-element diagonal stabilizer;
- all 21,504 diagonal-stabilizer intertwining identities;
- 43,008 factorwise intertwining identities establishing independent-channel covariance;
- the distinction between channel exchange and antipodality.

Run:
\`\`\`bash
python scripts/audits/q6_fano_equivariant_lift.py
python -m pytest -q tests/test_q6_fano_equivariant_lift.py
\`\`\`

**Evidence status**
- **PROVED:** injectivity of the evaluation map, its simplex parameters, and the intertwining identity.
- **EXACT_CERTIFICATE:** exhaustive finite group/state checks and the enumerated symmetry orders.
- **OPEN:** a canonical identification of the particular \([14,6,5]\) optimal code with a Q6-equivariant subrepresentation; the no-go theorem rules out full \(GL(3,2)\) invariance for that code specification.
- **OPEN:** predictive improvement of the neural architecture.

## Conclusion

The canonical Q6-to-Fano map is now explicit and exact. It sends the six binary coordinates—three axes in each of two channels—to fourteen Fano evaluation coordinates, with full covariance under the diagonal \(GL(3,2)\) action and channel exchange. It preserves the diagonal simplex subcode inside the doubled Hamming core and transports the cube antipode as an affine translation.

This is the mathematically correct Q6 contribution: not a claim that the optimal Kim code is automatically Q6-equivariant, but an explicit, canonical, symmetry-compatible representation from which the coding and neural constructions can be developed without arbitrary matrices.

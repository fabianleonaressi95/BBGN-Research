# PART XVII-B — Explicit Fano incidence inside Q6 = V ⊕ V*

**Companion issue:** [#24 — B7 → Q6, Fano fibration and transport](https://github.com/fabianleonaressi95/BBGN-Research/issues/24)  
**Master PR:** [#57](https://github.com/fabianleonaressi95/BBGN-Research/pull/57)

## 1. Main construction

Write
\[
Q_6=V\oplus V^*,\qquad V=\mathbb F_2^3,
\]
using the standard coordinate pairing to identify the second three-bit channel with the dual space. A state is \(q=(v,\varphi)\), with \(v\in V\) and \(\varphi\in V^*\).

This is a more geometric interpretation of the fixed two-channel state space. It does **not** change the 64 states or the standard cube graph. It equips the mixed sector with the canonical point–hyperplane pairing.

Interpret:
- \(v\ne0,\ \varphi=0\): a Fano point (7 states);
- \(v=0,\ \varphi\ne0\): a Fano line \(\ker\varphi\) (7 states);
- \(v\ne0,\ \varphi\ne0,\ \varphi(v)=0\): an incident point–line flag (21 states);
- \(v\ne0,\ \varphi\ne0,\ \varphi(v)=1\): a nonincident point–line pair (28 states);
- \((0,0)\): the zero state (1 state).

Thus the exact partition is
\[
64=1+7+7+21+28.
\]
The 21 flags are the incidences of the Fano plane. This gives a precise meaning to the mixed 49-state sector without pretending it is itself a Fano incidence set.

## 2. Singer coordinates and the difference set D={0,1,3}

Let
\[
S=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}
\]
over \(\mathbb F_2\), multiplication by \(\alpha\) with \(\alpha^3=\alpha+1\). Set \(p_i=S^i e_1\), indices modulo 7. The seven nonzero vectors are exactly \(p_0,\ldots,p_6\).

Choose the base line
\[
L_0=\operatorname{span}(p_0,p_1)
=\{p_0,p_1,p_3\},
\]
because \(p_3=p_0+p_1\). Its Singer translates are
\[
L_j=S^jL_0=\{p_{j},p_{j+1},p_{j+3}\}.
\]
Therefore
\[
p_i\in L_j\iff i-j\pmod 7\in D,\qquad D=\{0,1,3\}.
\]

The right channel is interpreted as the dual space: choose \(\varphi_0=(0,0,1)^T\), which annihilates \(L_0\), and set
\[
\varphi_j=(S^{-T})^j\varphi_0.
\]
Then \(\ker\varphi_j=L_j\), and the \(7\times7\) incidence matrix is
\[
N_{ij}=\mathbf1[\varphi_j(p_i)=0]
=\mathbf1[i-j\pmod7\in D].
\]
This is an explicit, reproducible definition of the Fano incidence matrix, not an arbitrary 0–1 matrix.

## 3. Exact incidence identities

Every row and every column of N has exactly three ones. Two distinct points lie on exactly one common Fano line, so
\[
NN^T=N^TN=2I_7+J_7,
\]
where J7 is the all-ones matrix. In particular
\[
\det N=24,\qquad \operatorname{rank}_{\mathbb Q}N=7.
\]
These identities are checked exactly by the accompanying standard-library Python certificate.

The Singer action on the two channels is the natural point/dual action
\[
(v,\varphi)\longmapsto(Sv,S^{-T}\varphi).
\]
It preserves the pairing:
\[
(S^{-T}\varphi)^T(Sv)=\varphi^Tv.
\]
More generally, the incidence predicate \(\varphi(v)=0\) is invariant under the full contragredient action
\[
(v,\varphi)\mapsto(gv,g^{-T}\varphi),\quad g\in GL(3,2).
\]
This is the correct group action on \(V\oplus V^*\). It is not the same as applying \(S\) to both three-bit channels.

## 4. Seven Singer orbitals in the mixed sector

The simultaneous Singer action on point–line pairs has seven orbits of size seven, indexed by the relative difference \(i-j\pmod7\). Exactly three relative classes, D={0,1,3}, are incident; the other four are nonincident:
\[
21=3\cdot7,\qquad28=4\cdot7.
\]
The incidence relation is therefore the union of three Singer orbitals, and its complement in the mixed sector is the union of four.

This recovers the 1+7+7+49 state partition and refines the 49 mixed states into a canonical incidence/nonincidence split. The construction is Singer-normalized by the selected primitive polynomial and base line; the predicate \(\varphi(v)=0\), however, is independent of those labels and is GL(3,2)-equivariant.

## 5. What this does and does not solve

**Solved exactly in this dossier**
- An explicit Fano point/line interpretation of the two Q6 channels.
- An explicit formula for N_ij from D={0,1,3}.
- The exact 1+7+7+21+28 partition.
- Singer and full GL(3,2) equivariance of point–line incidence under the contragredient action.
- Exact row/column degrees, Gram identities and determinant.

**Not solved**
- This is not a chain map from the simplicial/cubical B7 complex to the Q6 cubical complex.
- It does not prove that Singer preserves standard Q6 Hamming adjacency. It does not.
- It does not derive a six-axis anisotropic metric.
- It does not explain the proposed 64→60 reduction; no four states are removed here.
- It does not identify a physical gauge connection or prove a transport intertwiner.

## 6. B7 comparison: a useful obstruction to the naive dual-face identification

The dual graph of the heptagonal bipyramid B7 is the 7-prism \(C_7\square K_2\): its 14 vertices are the 14 triangular faces, and its 21 edges record shared edges of B7 faces. It contains 4-cycles and is not bipartite.

The Fano incidence graph (Heawood graph) has 14 vertices (7 points and 7 lines), 21 edges (incidences), is bipartite, and has no 4-cycles. Therefore the B7 dual graph is **not** the Fano incidence graph. The matching counts 14 and 21 do not give an incidence-preserving isomorphism.

This rules out one tempting identification: “B7 triangular faces = Fano points/lines, B7 shared edges = Fano incidences” as a graph isomorphism. It does not rule out more general maps of chain complexes, correspondences, covers, or sheaf morphisms; those require explicit definitions and separate tests.

## 7. Remaining B7 → Q6 obligations

1. Define the B7 chain complex with fixed vertex/edge/face orientations.
2. Define a candidate map on each chain degree, not only a bijection of cells.
3. Test \(\partial_Q F_k=F_{k-1}\partial_{B7}\) over \(\mathbb Z\) or \(\mathbb Q\).
4. Specify whether the map is an embedding, quotient, covering, chain map, or sheaf morphism; compute kernel and image.
5. Check compatibility with antipodal and Singer/GL actions.
6. Treat 64→60 independently; do not infer it from the Fano incidence split.

## 8. Epistemic status

- **PROVED (finite algebra):** point–line pairing, Fano incidence criterion, Singer difference-set formula, orbit counts, Gram identity and determinant.
- **EXACT_CERTIFICATE:** all identities and the B7-dual/Heawood non-isomorphism are tested in the attached audit.
- **OPEN:** B7-to-Q6 chain map, transport intertwining, 64→60, Singer-derived metric, and geometric/physical interpretation.

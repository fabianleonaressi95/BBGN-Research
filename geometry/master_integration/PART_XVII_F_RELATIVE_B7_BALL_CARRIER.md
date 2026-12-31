# PART XVII-F — The canonical relative 3-ball carrier of the B7 fundamental class

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Branch:** `research/master-q6-majorana-psu-mobius-integration`  
**Status:** `EXACT_CERTIFICATE` for the combinatorial join description and integral boundary identity; `RELATIVE_HOMOLOGY` for the standard relative fundamental class.

## 1. The key observation

The seven tetrahedra in Part XVII-E are not an arbitrary filling. They form the simplicial join

\[
B=[0,48]*C_7,
\]

where ([0,48]) is the edge joining the two B7 apices and the 7-cycle has cyclic order

\[
C_7=(17,18,34,36,40,24,20,17).
\]

Each edge of this cycle contributes exactly one tetrahedron ([0,48,E_i,E_{i+1}]). The coefficients in Part XVII-E are the orientation signs obtained after writing each tetrahedron in increasing vertex order.

Since an interval is a 1-ball and (C_7) is a simplicial 1-sphere, their join is a simplicial 3-ball. Its boundary is

\[
\partial B=\partial[0,48]*C_7
=\{0,48\}*C_7,
\]

which is precisely the heptagonal bipyramid: the two apices joined to the seven-cycle, with its fourteen triangular faces. Thus the Part XVII-E filling is the fundamental relative 3-chain of a canonical 3-ball carrier, not merely a formal null-homology witness.

## 2. Relative homology restores the correct invariant

The absolute class of the boundary vanishes in the ambient clique complex:
\[
[z]=0\quad\text{in }H_2(X;\mathbb Z),
\]
where (X=\mathrm{Cl}(H(Q_6^{\mathrm{even}}))).

But in the pair ((B,\partial B)), the oriented 3-chain (T) defines the relative fundamental class
\[
[T]\in H_3(B,\partial B;\mathbb Z)\cong\mathbb Z.
\]
The connecting homomorphism in the long exact sequence of the pair is an isomorphism
\[
\delta:H_3(B,\partial B;\mathbb Z)
\xrightarrow{\cong}H_2(\partial B;\mathbb Z)\cong\mathbb Z,
\qquad \delta[T]=[z].
\]

This is the precise sense in which the B7 fundamental class survives: it survives as the boundary class of the relative fundamental class of its 3-ball carrier. It does **not** survive as an absolute class in (H_2(X)).

## 3. Exact carrier data

- Vertices: 9 (the two apices and seven equatorial vertices).
- Edges: 22 (the 21 boundary edges plus the central apex edge).
- Triangles: 21 (14 boundary triangles and 7 internal triangles containing the central edge).
- Tetrahedra: 7.
- Euler characteristic: (9-22+21-7=1), as expected for a 3-ball.
- Boundary: exactly 14 B7 triangles; internal triangular faces are paired between adjacent tetrahedra.
- The seven tetrahedra are 4-cliques of the halved Q6 graph (even parity; pairwise Hamming distance two).

The carrier is a subcomplex of the halved-Q6 clique complex. The Fano labels from XVII-B/D remain annotations on vertices; this dossier does not claim that the join construction is Singer-equivariant or that it is a Fano-incidence graph morphism.

## 4. Reproducible audit

`certificates/PART_XVII_F_RELATIVE_B7_BALL_AUDIT.py` uses only the Python standard library. It checks:
1. the seven equatorial edges form one connected 7-cycle;
2. the seven tetrahedra are exactly the join of the central apex edge with those cycle edges;
3. every tetrahedron is a 4-clique in the halved Q6 graph;
4. the tetrahedral chain has the B7 boundary with integral coefficients;
5. the boundary consists of 14 triangles, while the seven central-edge triangles are internal and cancel;
6. the carrier cell counts and Euler characteristic (\chi(B)=1).

The topological conclusion then follows from the join identity (B=[0,48]*C_7\cong D^1*S^1\cong D^3), with boundary (S^0*S^1\cong S^2). The connecting map statement is the standard long exact sequence of the pair.

## 5. Epistemic registry

- **EXACT_CERTIFICATE:** the explicit seven-tetrahedron carrier is the join of the central edge and the equatorial 7-cycle; its boundary chain is the mapped B7 fundamental cycle.
- **PROVED (standard topology):** (B\cong D^3), (partial B\cong S^2), and (H_3(B,\partial B;\mathbb Z)\cong\mathbb Z), with (delta[T]=[z]).
- **EXACT NEGATIVE RESULT:** the B7 class is zero in absolute (H_2(X;\mathbb Z)).
- **OPEN:** Singer-equivariance of the carrier, compatibility as a morphism with the Part XVII-B Fano incidence structure, and any physical/geometric transport interpretation.

## 6. Consequence for the master programme

The earlier question “find a carrier, possibly relative, in which the B7 fundamental class survives” is answered for this explicit carrier. The correct object is the pair ((B,\partial B)), not the absolute ambient homology group. This resolves the relative-carrier subproblem without claiming a global B7-to-Q6 equivalence.

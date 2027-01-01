# Fano–Heawood in Q6 and the toroidal vesica model

**Purpose.** Two complementary exact constructions replace an impossible planar drawing of all 21 Fano flags: an incidence representation in 14 selected Q6 states preserving the full Fano automorphism group, and a genus-one cellular embedding of Heawood as the dual of a seven-vertex torus triangulation.

## 1. Fano incidence inside Q6

Write
\[
Q_6=\mathbb F_2^3\oplus\mathbb F_2^3.
\]
For each nonzero binary vector define
\[
P_x=(x,0),\qquad L_y=(0,y),\qquad
x,y\in\mathbb F_2^3\setminus\{0\}.
\]
Declare incidence by
\[
P_x\sim L_y\quad\Longleftrightarrow\quad
x^Ty=0\pmod 2.
\]

There are seven selected point states and seven selected line states. For fixed nonzero x, the kernel of y -> x^T y has four elements, one of which is zero. Thus exactly three nonzero y are incident with x. The same holds with the roles reversed:
\[
|P|=|L|=7,\qquad |E|=7\cdot3=21.
\]
This is the Levi/Heawood incidence graph of the Fano plane.

The action
\[
x\mapsto Ax,\qquad y\mapsto A^{-T}y,
\qquad A\in GL(3,2)
\]
preserves incidence because
\[
(Ax)^T(A^{-T}y)=x^Ty.
\]
Since |GL(3,2)|=(2^3-1)(2^3-2)(2^3-2^2)=168, this representation retains the full automorphism group of the Fano plane.

**Important distinction:** this is an incidence representation on 14 selected vertices of Q6. It is not an embedding of the 21 Heawood edges among the ordinary Hamming-distance-one edges of the 6-cube.

## 2. Explicit torus triangulation

Let indices lie in Z/7Z. Define fourteen oriented triangles:
\[
A_i=(i,i+1,i+3),\qquad
B_i=(i,i+3,i+2),\qquad i=0,\ldots,6.
\]
Every one of the 21 unordered pairs of vertices occurs as an edge, and every edge occurs in exactly two triangles with opposite induced orientations. Each vertex link is a single 6-cycle. Therefore this is a closed orientable triangulated surface, with
\[
V=7,\quad E=21,\quad F=14,\quad
\chi=V-E+F=0.
\]
It is a genus-one surface, hence a torus.

This is the classical seven-vertex torus triangulation associated with the Császár polyhedron. Its dual cell decomposition has
\[
V^*=14,\quad E^*=21,\quad F^*=7.
\]
Each dual vertex has degree three, and each dual face has boundary length six. The dual graph is the Heawood graph. This gives a concrete toroidal realization of the Fano incidence graph, not a planar realization.

## 3. Relation to Vesica and Trifase

The two bipartite classes of the Heawood graph can be used as the two channels/lobes of a vesica model:
\[
P\sqcup L,\qquad |P|=|L|=7.
\]
The degree-three incidence at each vertex supplies a local triple. A cyclic ordering of that triple is a local C3 structure, but a global choice of cyclic orientation on all Fano lines is not invariant under the full GL(3,2) action: the stabilizer of a line induces S3, including orientation reversal.

Consequently:
- binary two-channel structure: exact;
- three incidences at each vertex: exact;
- local cyclic order after choosing a rotation system: exact for that chosen map;
- globally GL(3,2)-equivariant cyclic orientation: impossible;
- identification with physical Cartesian axes or BBGN torsion: open.

The torus is the correct topological support for a crossing-free Heawood embedding. The planar Vesica remains a projection or a schematic two-lobe organization; it cannot contain all 21 edges as noncrossing planar arcs.

## 4. Certified and open claims

| Claim | Status |
|---|---|
| 7+7 selected Q6 states and 21 incidences | EXACT_CERTIFICATE |
| Fano incidence preserved by GL(3,2), order 168 | EXACT_CERTIFICATE |
| 7-vertex / 21-edge / 14-triangle torus map | EXACT_CERTIFICATE |
| Dual map has 14 vertices and 21 edges, Heawood graph | EXACT_CERTIFICATE |
| Full GL(3,2) symmetry extends to this chosen toroidal embedding | NOT CLAIMED |
| Canonical 3D embedding in a Vesica volume | OPEN |
| Equivariance of local transport under all Fano automorphisms | OPEN / obstructed for a chosen cyclic orientation |
| Intertwining with BBGN torsion or Cartan connection | OPEN |

## 5. Reproduction

Run the audit script at scripts/audits/q6_fano_q6_torus_map.py. It uses only the Python standard library and checks the incidence data, all 168 invertible binary linear maps with their dual action, the torus face-edge incidence, opposite edge orientations, vertex links, Euler characteristic, and the cubic bipartite dual graph.

## 6. Literature pointers

- A. T. White, *Graphs, Groups and Surfaces*, North-Holland, 1973: rotation systems and graph embeddings on surfaces.
- J. L. Gross and T. W. Tucker, *Topological Graph Theory*, Wiley, 1987: combinatorial embeddings and dual maps.
- G. Ringel, *Map Color Theorem*, Springer, 1974: orientable embeddings and genus.
- The Császár polyhedron is the classical seven-vertex triangulation of the torus; its dual is the Heawood map.

The mathematical contribution of this dossier is not the rediscovery of the torus embedding, but its explicit compatibility with the binary Fano incidence representation inside Q6 and a reproducible exact audit.

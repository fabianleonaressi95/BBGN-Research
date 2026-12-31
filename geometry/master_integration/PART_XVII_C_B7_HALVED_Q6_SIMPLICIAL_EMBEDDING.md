# PART XVII-C — Exact B7 embedding in the halved-Q6 clique complex

**Companion issue:** [#24 — B7 → Q6, Fano fibration and transport](https://github.com/fabianleonaressi95/BBGN-Research/issues/24)  
**Master PR:** [#57](https://github.com/fabianleonaressi95/BBGN-Research/pull/57)

## 1. Why the target must be stated carefully

The standard Q6 cube graph has edges between binary strings at Hamming distance 1. It is bipartite, so it contains no triangle. The B7 graph contains triangular faces and its 1-skeleton contains triangles. Therefore there is no injective simplicial embedding of B7's 1-skeleton into the standard Q6 graph.

A useful derived target is the **halved-Q6 graph**: its vertices are the 32 even-parity states of F2^6, and two vertices are adjacent exactly when their Hamming distance is 2. Let K(Q6) be its clique complex: every complete subgraph is filled by a simplex. Every edge of the halved graph is a diagonal of a unique square face of the original Q6 cube.

The following construction is an exact simplicial embedding into K(Q6), not into the original cube graph or its unmodified cubical cell complex.

## 2. Explicit vertex map

Use the B7 vertices
\[
\{A,B,E_0,\ldots,E_6\},
\]
where A and B are the two apices and E_i are the equatorial vertices in cyclic order.

Define the images as six-bit vectors:
\[
\begin{aligned}
A&\mapsto 000000, & B&\mapsto 110000,\\
E_0&\mapsto 101000, & E_1&\mapsto 100100,\\
E_2&\mapsto 100010, & E_3&\mapsto 010010,\\
E_4&\mapsto 010001, & E_5&\mapsto 010100,\\
E_6&\mapsto 011000.
\end{aligned}
\]
All nine images are distinct and have even parity.

Every B7 edge is mapped to a pair at Hamming distance exactly 2:
- each apex is at distance 2 from all seven equatorial images;
- consecutive equatorial images in the listed cyclic order are at distance 2.

Thus every B7 edge is an edge of the halved-Q6 graph.

## 3. Faces and chain map

The 14 triangular faces of B7 are
\[
(A,E_i,E_{i+1}),\qquad (B,E_{i+1},E_i),\quad i\in\mathbb Z/7.
\]
For each face, all three pairs of image vertices have Hamming distance 2. Hence every face maps to a 2-simplex of the clique complex K(Q6).

The vertex map is injective and maps every simplex to a simplex, so it induces injective maps on the B7 simplicial chain groups into the selected subcomplex of K(Q6). The induced maps satisfy
\[
\partial_k^{K}\,F_k=F_{k-1}\,\partial_k^{B7}
\]
for k=1,2 by the simplicial-map boundary formula. The audit checks distinct vertices, all 21 edges, all 14 faces, and the oriented fundamental-cycle cancellation exactly.

This supplies a concrete **EXACT_CERTIFICATE** for a B7-to-derived-Q6 simplicial embedding. It does not identify K(Q6) with the standard cubical complex.

## 4. Equivariance obstruction

The natural Singer action on the point/dual-line state space is
\[
(v,\varphi)\mapsto(Sv,S^{-T}\varphi).
\]
Since S has order 7 and no nonzero fixed vector, this action has exactly one fixed Q6 state, (0,0).

The natural C7 rotation of B7 fixes both apices A and B and cycles the seven equatorial vertices. An injective C7-equivariant vertex map would have to send two distinct fixed vertices to two distinct fixed target states. The target action has only one fixed state. Therefore:

**No injective C7-equivariant embedding of B7 exists into Q6 under this natural Singer point/dual-line action.**

This is a fixed-point obstruction for the specified action, not a no-go theorem for arbitrary group actions, noninjective maps, correspondences, or maps after changing the carrier.

## 5. Relation to the Fano incidence construction

Part XVII-B equips Q6=V⊕V* with the incidence predicate φ(v)=0 and the split 1+7+7+21+28. Part XVII-C gives a different, explicit simplicial carrier for B7 inside the even-parity halved cube. These two constructions share the ambient 64-state set but are not yet intertwined.

The current B7 embedding is not Singer-equivariant and is not claimed to preserve the point-line incidence relation N_ij. The next meaningful test is whether a chain map can be built between the B7 image subcomplex and the Fano incidence carrier, or whether the fixed-point obstruction forces a quotient/non-equivariant correspondence.

## 6. Epistemic status

- **EXACT_CERTIFICATE:** injective simplicial embedding B7 → clique complex of the halved Q6 graph.
- **EXACT_OBSTRUCTION:** no injective C7-equivariant vertex embedding for the specified natural Singer action, by fixed-point count.
- **OPEN:** embedding into the standard cubical Q6 complex without diagonal completion; Fano-incidence compatibility; transport intertwiner; 64→60 reduction; Singer-derived metric.


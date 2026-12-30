# D10 — B7 combinatorics, orientations, and cellular chain complex

## Source basis

The B7 carrier in Example 5.3 of arXiv:2610.28455 is the suspension of a 7-cycle.

- Primary source: https://arxiv.org/html/2610.28455, §5.2, Example 5.3.
- BBGN reconstruction record: the archived B7 dossier bundle in the prior research archive.

## Combinatorial data

- Vertices: (A,B,v_0,\ldots,v_6), total 9.
- Equatorial edges: (e_i=[v_i,v_{i+1}]), total 7.
- Upper spokes: (a_i=[A,v_i]), total 7.
- Lower spokes: (b_i=[B,v_i]), total 7.
- Upper triangles: (U_i=[A,v_i,v_{i+1}]), total 7.
- Lower triangles: (L_i=[B,v_{i+1},v_i]), total 7.

Thus (V=9), (E=21), (F=14), and

[
\chi(B_7)=9-21+14=2.
]

With the displayed orientation convention,

[
\partial U_i=e_i+a_i-a_{i+1},qquad
\partial L_i=-e_i-b_i+b_{i+1}.
]

The carrier is a triangulated 2-sphere.

## Separation of layers

The combinatorial carrier and its orientations are independent of:
- the vertex weights (q);
- the scalar cellular-sheaf restriction maps;
- any affine rational embedding used for computation;
- any later rank-two connection, Cartan coframe, or torsion model.

Do not infer the original weights from a later coordinate embedding.

## Audit tasks

1. Verify every face boundary and (partial_1partial_2=0) over the integers.
2. Verify each edge belongs to exactly two triangles.
3. Record the cyclic indexing convention and orientation signs.
4. Confirm the Euler characteristic and identify the carrier as (S^2).
5. Preserve source orientation and any later computational orientation as separate named conventions.

## Status

**COMBINATORIAL COUNTS SOURCE-VERIFIED; ORIENTED MATRIX AUDIT TO LINK TO EXACT CERTIFICATE.**

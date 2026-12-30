# D09 — Example 5.3: vertex weights and cellular sheaf restrictions on B7

## Primary source

Guadagnuolo, Borgi, Thanou, and Liò, arXiv:2610.28455, §5.2, Example 5.3, equation (5.1).

- https://arxiv.org/html/2610.28455

## Source construction

Fix a positive function (q) on the vertices of B7. For an edge (e=[u,v]), the restriction map from one endpoint is the weight of the other endpoint:

[
\mathcal F_{u\trianglelefteq e}=q_v,qquad
\mathcal F_{v\trianglelefteq e}=q_u.
]

For an edge (e) contained in a triangle (t), with opposite vertex (z), the edge-to-triangle restriction is

[
\mathcal F_{e\trianglelefteq t}=q_z.
]

All these maps are invertible because the vertex weights are positive.

For (e=[w,x]), with triangle apexes (z_1,z_2), the paper obtains

[
\operatorname{Ric}_{\mathcal F}(e)
=q_w^2+q_x^2+q_{z_1}^2+q_{z_2}^2
-\sum_{\widetilde e\parallel e}q_aq_b,
]

where each parallel neighbour is (widetilde e=[w,y]) in the corresponding local configuration. The paper's §2.3 convention for parallel cells must be used; do not replace it with an informal adjacency rule without proving equivalence.

The displayed choice is

[
(q_{v_0},\ldots,q_{v_6})=(1,6,11,8,11,6,1),qquad q_A=q_B=3.
]

The source states that this makes the sheaf Forman curvature strictly positive on all 21 edges.

## Audit tasks

- Reconstruct the 42 vertex–face incidence squares and check sheaf functoriality.
- Generate all parallel-neighbour lists from the paper's definition.
- Recompute every term in equation (5.1), including multiplicities.
- Transcribe the paper's full curvature table exactly.
- Verify positivity with exact integer arithmetic, not floating point.
- Keep this original scalar sheaf separate from the later rank-two BGTD construction.

## Status

**DEFINITION AND WEIGHTS SOURCE-VERIFIED; EXACT TABLE REPRODUCTION OPEN.**

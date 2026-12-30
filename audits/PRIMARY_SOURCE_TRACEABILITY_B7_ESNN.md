# Primary-source traceability: B7 Example 5.3 and equivariant sheaf transport

Date: 2026-12-30  
Status: **PARTIAL PRIMARY-SOURCE AUDIT**. This document audits the claims for which the cited source text and repository implementation can currently be compared. It does not close D01–D20.

## 1. Primary sources and scope

1. F. M. Guadagnuolo, A. Borgi, D. Thanou, P. Liò, *A Bochner Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*, arXiv:2610.28455 (2026): https://arxiv.org/abs/2610.28455  
   Relevant source locations: Definition 2.1; Definitions 3.1–3.2; Section 5.1, Theorems 5.1–5.3 and Proposition 5.1; Section 5.2, Example 5.3 and equation (21).
2. A. Borgi, M. Severino, F. Silvestri, P. Liò, *Equivariant Sheaf Neural Networks: Learning Geometric Transport on Graphs*, arXiv:2608.28853 (2026): https://arxiv.org/abs/2608.28853  
   Relevant source locations: Proposition 3.2; Theorem 4.3; Theorem 5.1; Appendix C.
3. The detailed author explanation of ESNN is available at https://alessioborgi.github.io/blog/sheaf/equivariant-sheaf-neural-networks/ . It is a useful explanatory companion, not a substitute for the arXiv paper.

## 2. B7 / Example 5.3: claim-by-claim comparison

### 2.1 Geometry and combinatorics — EXACT_CERTIFICATE

The paper's Example 5.3 uses the bipyramid over a heptagon: 9 vertices, 21 edges, 14 triangular 2-cells. The repository's independent rational construction is in `scripts/audits/b7_intrinsic_sheaf_exact_verify.py`, function `build_b7_geometry()`.

That routine:
- constructs the two apices and seven rational points on the equatorial unit circle;
- verifies cyclic order by exact rational cross products;
- constructs all 14 oriented triangular faces;
- checks each face is a strict supporting plane against all six non-face vertices;
- constructs the simplicial coboundaries and verifies (d_1d_0=0) over ℚ.

This is stronger than merely checking Euler characteristic. It certifies the stated convex bipyramid realization for the implemented rational coordinates. It does not, by itself, certify the sheaf curvature claim.

### 2.2 Sheaf restriction maps — EXACT_CERTIFICATE, subject to source convention

In Example 5.3, for a positive vertex function (q), the paper defines:
- (F_{v\trianglelefteq e}=q_w), where (w) is the other endpoint of (e);
- (F_{e\trianglelefteq t}=q_z), where (z) is the vertex of (t) opposite (e).

The implementation in `build_and_verify_sheaf(geom, q_dict)` follows these rules. It checks all 42 vertex–face commuting squares and verifies (D_1D_0=0) using `fractions.Fraction`.

For (q_v>0), the diagonal gauge recorded in the existing D05–D20 review conjugates this sheaf cochain complex to the ordinary simplicial cochain complex. Consequently, on the B7 triangulation of (S^2), the cohomology dimensions are ((1,0,1)). This means **(H^1=0)**, not that all cohomology groups vanish. The phrase “trivial cohomology” must not be used without explicitly restricting it to the first cohomology group.

### 2.3 The Example 5.3 weights — source match and symmetry correction

The source weight vector, in the order ((A,B,v_0,\ldots,v_6)), is:
[
q=(3,3,1,6,11,8,11,6,1).
]
The implementation stores exactly these values in `q_ex53` in `parallel_edges_and_ricci_check` and `main`.

The weights have apex-swap symmetry and reflection symmetry (v_i\mapsto v_{6-i}). They are **not (C_7)-invariant**: the source example does not have a constant equatorial weight. The code variable `equator_C7_rotation_invariant` correctly evaluates to false. Any previous description of Example 5.3 as a C7-invariant choice is incorrect and must be withdrawn.

### 2.4 Curvature formula — source theorem vs local code audit

Equation (21) in Example 5.3 gives, for an edge (e=[u,v]) with opposite vertices (z_1,z_2):
[
\operatorname{Ric}_{\mathcal F}(e)
=q_u^2+q_v^2+q_{z_1}^2+q_{z_2}^2
-\sum_{\widetilde e\parallel e}q_xq_y.
]
The paper's parallel-edge convention is combinatorial: the implementation identifies edges sharing an endpoint with (e) but not lying with it in a common triangular face. This is implemented in `parallel_edges_and_ricci_check`.

The source Example 5.3 asserts strict positivity on every edge for its displayed sheaf. The repository routine computes all 21 exact integer values, but the current test workflow does **not** call this B7 script or assert the 21-value table. Therefore:
- source claim: **PRIMARY_SOURCE_CLAIM**;
- code formula implementation: **IMPLEMENTED**;
- exact 21-edge output reproducibility in the current focused CI: **NOT YET TESTED**;
- do not mark the 21 curvature values as CI-certified until a dedicated test checks the complete edge-indexed table against the source convention.

The paper's Proposition 5.1 states that if (\operatorname{Ric}_{\mathcal F}\succeq0) and it is strictly positive on every edge incident to one fixed vertex, then (H^1(M;\mathcal F)=0). Example 5.3 has positive curvature on every edge, so it satisfies this sufficient condition. This is a statement about **first sheaf cohomology**, not all degrees.

### 2.5 General theorem hypotheses — important restriction

The paper's Theorem 5.2 assumes a compact connected combinatorial (n)-manifold with (n\leq3), nonnegative sheaf Forman curvature, and gives
[
\dim H^1(M;\mathcal F)\leq nd.
]
Theorem 5.3 gives the more general bound (d\,D(M)). Neither theorem says that nonnegative curvature alone forces (H^1=0). Vanishing in Proposition 5.1 requires strict positivity at all edges incident to one fixed vertex, plus the stated connectivity and invertibility assumptions used in the unique-continuation argument.

For B7, the explicit Example 5.3 has the stronger positive-curvature hypothesis. The vanishing of (H^1) also follows independently from the exact diagonal-gauge computation above. These are two distinct routes and should be recorded separately.

## 3. ESNN paper: what is and is not established for BBGN/Q6

### 3.1 Proven scope in the source

The ESNN paper concerns directed, matrix-valued node-to-node transport on vector stalks with a global ambient (O(n)) action. Proposition 3.2 establishes equivariance when spatial operators transform covariantly and channel operators are invariant. Theorem 4.3 classifies linear transport conditioned only on a nonzero displacement (plus invariant scalars): it has radial/tangential projector form. Theorem 5.1 assembles the layer-level (E(n))-equivariance guarantee under its graph-construction and nonzero-displacement hypotheses.

### 3.2 Explicit non-claims for this repository

The paper distinguishes global ambient equivariance from independent local gauge changes at each vertex. Its Appendix C recovers a classical connection-sheaf/Laplacian only under additional adjoint-consistency and orthogonality conditions. Thus the ESNN results do **not** by themselves prove:
- local gauge equivariance of the BBGN/Q6 sheaf;
- flatness or nontrivial holonomy of a Q6 transport;
- (D_1^\nabla D_0^\nabla=0);
- an intertwiner between B7 and Q6;
- equivalence of sheaf cohomology, transport, or cobordism between B7 and Q6.

The repository's Q6 transport and Cartan scripts must be audited against their own definitions and exact identities. ESNN is a relevant architectural comparison, not a certificate for those claims.

## 4. Traceability table

| Claim | Primary source location | Repository evidence | Status |
|---|---|---|---|
| B7 is a heptagonal bipyramid with 9/21/14 cells | arXiv:2610.28455, Example 5.3 | `b7_intrinsic_sheaf_exact_verify.py::build_b7_geometry` | EXACT_CERTIFICATE |
| Example 5.3 restriction maps use opposite-vertex weights | arXiv:2610.28455, Example 5.3 | `build_and_verify_sheaf` | IMPLEMENTED; 42 squares and (D_1D_0=0) asserted |
| Example 5.3 weight order and values | arXiv:2610.28455, Example 5.3 | `q_ex53` | SOURCE-MATCHED |
| Curvature formula | arXiv:2610.28455, equation (21) | `parallel_edges_and_ricci_check` | IMPLEMENTED; dedicated CI assertion pending |
| Strict positivity for all 21 B7 edges | arXiv:2610.28455, Example 5.3 | exact integer routine exists | SOURCE CLAIM; CI reproduction pending |
| (H^1(B7;\mathcal F)=0) | arXiv:2610.28455, Proposition 5.1 and Example 5.3 | exact diagonal gauge in B7 verifier | EXACT mathematical consequence of the stated construction |
| General nonnegative-curvature cohomology bound | arXiv:2610.28455, Theorems 5.2–5.3 | no general theorem prover artifact | SOURCE THEOREM; do not overstate as vanishing |
| ESNN ambient (O(n)/E(n))-equivariance | arXiv:2608.28853, Proposition 3.2 and Theorem 5.1 | no direct BBGN implementation equivalence | SOURCE THEOREM |
| Displacement-only radial/tangential classification | arXiv:2608.28853, Theorem 4.3 | conceptual comparison only | SOURCE THEOREM; scope-limited |
| Local gauge covariance / B7–Q6 equivalence | not established by the above ESNN results | separate Q6 audits required | OPEN |

## 5. Required next actions

1. Add a dedicated exact test for the full 21-edge curvature vector from Example 5.3, with stable edge ordering and an independently transcribed expected vector.
2. Run that test in the focused BBGN workflow and retain its stdout/JSON output.
3. Add a source citation and explicit distinction between (H^1=0) and total cohomology ((1,0,1)) to the B7 dossier index.
4. Continue source-by-source for D01–D20. The ESNN source must not be used as evidence for local gauge or B7–Q6 equivalence.
5. Keep the inertia workstream out of this audit phase.

## 6. Audit status

**PARTIAL PRIMARY-SOURCE AUDIT — B7 Example 5.3 and ESNN scope.**  
The mathematical statements above are separated into source claims, exact consequences, implemented checks, and pending CI tests. D01–D20 remain **AUDIT IN CORSO**.

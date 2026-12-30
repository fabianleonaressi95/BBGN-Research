# D11 — Sheaf Forman curvature and the discrete Bochner theorem

## Primary source

Guadagnuolo, Borgi, Thanou, and Liò, “A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion,” arXiv:2610.28455.

- §5.1: discrete Bochner theorem.
- §5.2: comparison with combinatorial curvature and B7 Example 5.3.
- https://arxiv.org/html/2610.28455

## General theorem (source statement)

For a compact connected combinatorial manifold (M) with nonnegative sheaf Forman curvature, the paper proves

[
\dim\mathcal H^1(M;\mathcal F)\leq d\,D(M),
]

where (d) is the common stalk dimension and (D(M)) is the local homological dimension defined from the equivalence classes of incident edges at a vertex.

For dimensions (n\leq3), the paper gives the sharper bound (\dim\mathcal H^1(M;\mathcal F)\leq nd).

## Interpretation for B7

B7 is a compact connected combinatorial 2-manifold, so the (n\leq3) bound applies when all the theorem's assumptions hold. The scalar Example 5.3 has (d=1) and strictly positive sheaf Forman curvature on all edges. The theorem supplies an upper bound; it does not, by itself, assert that (H^1=0).

A separate exact cochain calculation may establish vanishing for the particular B7 sheaf. That calculation must be labelled as a separate certificate, with its own coboundary matrices, ranks, and gauge transformation.

## Audit tasks

- Transcribe the full hypotheses and proof of Theorem 5.1 (unique continuation), Corollary 5.1, and the dimension bounds.
- Compute the local homological dimension (D(B_7)) from the source definition.
- Check whether the theorem's upper bound is sharp for this specific sheaf.
- Keep positivity of the sheaf curvature distinct from positivity of the Hodge Laplacian and from vanishing of cohomology.
- Record any exact vanishing result as a separate claim.

## Status

**THEOREM SOURCE-VERIFIED; B7-SPECIFIC LOCAL DIMENSION AND COHOMOLOGY BOUND TO COMPUTE.**

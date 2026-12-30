# D07 — Guadagnuolo et al.: cellular sheaves and Bochner–Weitzenböck decomposition (2026)

## Primary source

Francesco Maria Guadagnuolo, Alessio Borgi, Dorina Thanou, and Pietro Liò, “A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion,” arXiv:2610.28455 (20 October 2026).

- https://arxiv.org/abs/2610.28455
- https://arxiv.org/html/2610.28455

## Mathematical structure

The paper defines cellular sheaves on finite complexes, their coboundaries and Hodge sheaf Laplacians, then decomposes a symmetric block sheaf Laplacian into:

[
H_k^{\mathcal F}=B_k^{\mathcal F}+F_k^{\mathcal F},
]

where the Bochner term is positive semidefinite and the Forman term is block diagonal. In degree one the latter is interpreted as sheaf Forman curvature.

## Source map

- §2.1 — cellular sheaf definitions and Hodge sheaf Laplacians.
- §2.3 — Forman's decomposition and the definition of parallel cells.
- §3 — block Bochner decomposition.
- §4 — Bochner matrices, holonomy, Cheeger bounds, random walk.
- §5 — sheaf Forman curvature and discrete Bochner theorem.
- §6 — interpretation and neural sheaf diagnostics.

## Audit priorities

1. Preserve the paper's face/coface/transverse/parallel conventions.
2. Check the matrix absolute value ( |A|=(AA^\top)^{1/2} ) and block decomposition.
3. Reproduce the positivity proof for the Bochner term.
4. Verify all hypotheses in the kernel/holonomy theorem.
5. Keep the degree-one curvature theorem distinct from degree-zero Forman profiles used in the neural-network experiments.

## Status

**SOURCE VERIFIED; STRUCTURAL MAP COMPLETE; DETAILED PROOF AUDIT OPEN.**

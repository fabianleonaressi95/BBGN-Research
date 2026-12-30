# D06 — Borgi et al.: Polynomial Neural Sheaf Diffusion (2025/2026)

## Primary source

Alessio Borgi, Fabrizio Silvestri, and Pietro Liò, “Polynomial Neural Sheaf Diffusion: A Spectral Filtering Approach on Cellular Sheaves,” arXiv:2512.00242 (2025 preprint; subsequently listed as a 2026 TMLR publication).

- https://arxiv.org/abs/2512.00242
- Author's detailed exposition: https://alessioborgi.github.io/blog/sheaf/polynsd-paper/

## Core subject

PolyNSD uses a learnable polynomial in the normalised sheaf Laplacian, evaluated through a three-term recurrence. Its design targets multi-hop propagation in one layer and a trainable spectral response while avoiding repeated expensive decompositions.

## Audit plan

- State the exact normalised sheaf Laplacian and spectral bounds.
- Reproduce the polynomial/Chebyshev recurrence.
- Verify the coefficient constraints and resulting stability statement.
- Establish the support radius of a degree-K polynomial filter.
- Distinguish exact algebraic properties from numerical training results.
- Verify the final journal version and cite it separately from the arXiv version.

## BBGN relation

Potentially useful for spectral processing on a future B7/Q6 sheaf model. No B7/Q6 theorem or experimental result is attributed to the source.

## Status

**SOURCE IDENTIFIED; FORMAL AND COMPUTATIONAL AUDIT OPEN.**

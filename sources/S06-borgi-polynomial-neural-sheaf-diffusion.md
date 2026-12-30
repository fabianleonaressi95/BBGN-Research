# S06 — Borgi, Silvestri, Liò: Polynomial Neural Sheaf Diffusion

## Verified source

Alessio Borgi, Fabrizio Silvestri, and Pietro Liò, “Polynomial Neural Sheaf Diffusion: A Spectral Filtering Approach on Cellular Sheaves,” arXiv:2512.00242 (2025 preprint; author publication index also reports TMLR publication in 2026).

- arXiv: https://arxiv.org/abs/2512.00242
- Author's publication page: https://alessioborgi.github.io/publications/2025-12-02-polynomial-sheaf-diffusion/
- Detailed author exposition: https://alessioborgi.github.io/blog/sheaf/polynsd-paper/

## Contribution reported by the source

PolyNSD replaces repeated first-order sheaf diffusion with a learnable degree-K polynomial filter of the normalised sheaf Laplacian, evaluated by a three-term recurrence. The stated goals include explicit multi-hop propagation, a trainable spectral response, and improved numerical and computational stability.

## Audit targets

1. Record the precise normalisation and spectral interval assumed for the sheaf Laplacian.
2. Transcribe the polynomial basis and coefficient constraints.
3. Verify the three-term recurrence and its equivalence to the polynomial filter.
4. Prove the claimed K-hop locality under the stated sparsity assumptions.
5. Check stability claims separately from empirical performance.
6. Verify final TMLR bibliographic metadata against the journal record.

## BBGN relevance

PolyNSD provides a relevant spectral-filtering framework for cellular sheaves. Any application to B7/Q6 must first define the corresponding cellular sheaf and Laplacian; performance or spectral conclusions do not transfer automatically.

## Status

**SOURCE IDENTIFIED; ALGEBRAIC AND SPECTRAL AUDIT OPEN.**

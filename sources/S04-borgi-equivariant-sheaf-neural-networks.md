# S04 — Borgi et al.: Equivariant Sheaf Neural Networks (2026)

## Verified source

Alessio Borgi, Mario Severino, Fabrizio Silvestri, and Pietro Liò, “Equivariant Sheaf Neural Networks: Learning Geometric Transport on Graphs,” arXiv:2608.28853 (submitted 28 August 2026).

- arXiv record: https://arxiv.org/abs/2608.28853
- Author's research page: https://alessioborgi.github.io/blog/sheaf/equivariant-sheaf-neural-networks/
- Author's publication index: https://alessioborgi.github.io/publications/

The author page reports Borgi and Severino as equal contributors. Verify the current arXiv PDF version before citing theorem and section numbers.

## Abstract-level contribution

The paper introduces an equivariant sheaf neural network with directed, matrix-valued transport between neighbouring vector features and exact Euclidean equivariance. It characterises the admissible linear transport when relative displacement is the only covariant geometric input, obtaining a radial–tangential decomposition. It also introduces controlled symmetry relaxation through a preferred direction.

## Mathematical audit targets

1. State the representation spaces and group actions precisely.
2. Verify the factorisation of spatial and channel operators.
3. Reproduce the completeness theorem for displacement-only conditioning, including its full group assumptions and stabiliser argument.
4. Distinguish global Euclidean equivariance from independent node-wise gauge equivariance; these are not the same symmetry.
5. Check the directed transport convention and conditions under which a self-adjoint or connection-sheaf specialisation is recovered.
6. Reproduce the symmetry-relaxation theorem and identify exactly which subgroup remains when the preferred direction is active.
7. Audit experiments separately from mathematical theorems.

## Relevance to BBGN

This is a strong source for the neural-sheaf and geometric-transport research strand. It is not evidence that the paper uses the BBGN B7 or Q6 constructions. Any proposed transfer of its transport formalism to B7/Q6 is a new application that requires its own definitions and proof.

## Status

**SOURCE VERIFIED; ABSTRACT AND AUTHOR-PAGE SUMMARY RECORDED; THEOREM-BY-THEOREM AUDIT OPEN.**

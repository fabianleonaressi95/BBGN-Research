# D04 — Borgi et al.: Equivariant Sheaf Neural Networks (2026)

## Primary source

Alessio Borgi, Mario Severino, Fabrizio Silvestri, and Pietro Liò, “Equivariant Sheaf Neural Networks: Learning Geometric Transport on Graphs,” arXiv:2608.28853 (28 August 2026).

- https://arxiv.org/abs/2608.28853
- Author's detailed exposition: https://alessioborgi.github.io/blog/sheaf/equivariant-sheaf-neural-networks/

The author's page reports Borgi and Severino as equal contributors.

## Core subject

The work studies directed matrix-valued transport of vector features across graph edges under Euclidean symmetry. Its central mathematical topics include:

- exact Euclidean equivariance of learned edge transport;
- separation of spatial transformations and invariant channel mixing;
- radial–tangential transport under displacement-only geometric conditioning;
- directed transport and its relation to classical sheaf diffusion;
- controlled relaxation of full Euclidean symmetry through a preferred direction.

## Required distinctions

- Global (E(n))-equivariance is not the same as independent node-wise gauge equivariance.
- A directed transport operator need not be self-adjoint.
- A connection-sheaf interpretation requires additional consistency/orthogonality assumptions; it must not be inferred for arbitrary directed transport.
- The displacement-only completeness result has specific group and input assumptions; do not generalise it beyond those assumptions.

## Audit plan

Extract the exact theorem statements, hypotheses, proof locations, and notation from the arXiv PDF. Then independently formalise the stabiliser argument and check the claimed specialisations. Experimental results belong in a separate computational record.

## BBGN connection

Potential application to Q6/B7 anisotropic transport is a research direction, not a result of the paper. Keep the original ESNN theorem and any BBGN adaptation in separate files.

## Status

**SOURCE IDENTIFIED; HIGH-LEVEL MATHEMATICAL MAP RECORDED; FORMAL AUDIT OPEN.**

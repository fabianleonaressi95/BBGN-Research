# D05 — Borgi et al.: Heterogeneous Sheaf Neural Networks (2024)

## Primary source

Luke Braithwaite, Alessio Borgi, Gabriele Onorato, Kristjan Tarantelli, Francesco Restuccia, Fabrizio Silvestri, and Pietro Liò, “Heterogeneous Sheaf Neural Networks,” arXiv:2409.08036 (2024).

- https://arxiv.org/abs/2409.08036
- Author's exposition: https://alessioborgi.github.io/blog/sheaf/hetsheaf-paper/

## Core subject

The paper models heterogeneous graph structure using cellular sheaves with type-aware local feature spaces and learned restriction maps. It also proposes SheafPool, a graph-level readout with invariance under local changes of basis.

## Audit plan

1. Fix the typed graph and cellular-sheaf definitions.
2. Extract the exact restriction-map families and type-conditioning rules.
3. Prove the claimed basis-change invariance of the readout from the source's definitions.
4. Separate invariance theorems from empirical benchmark results.
5. Record the arXiv version and exact theorem/page references.

## BBGN relation

This is relevant background for the neural-sheaf strand. It is not a source for the B7 or Q6 constructions. A proposed B7/Q6 application must be separately formulated and verified.

## Status

**SOURCE IDENTIFIED; PROOF AND EXPERIMENT AUDIT OPEN.**

# S05 — Braithwaite et al.: Heterogeneous Sheaf Neural Networks

## Verified source

Luke Braithwaite, Alessio Borgi, Gabriele Onorato, Kristjan Tarantelli, Francesco Restuccia, Fabrizio Silvestri, and Pietro Liò, “Heterogeneous Sheaf Neural Networks,” arXiv:2409.08036 (first submitted 12 September 2024; later versions available).

- arXiv: https://arxiv.org/abs/2409.08036
- Author's publication page: https://alessioborgi.github.io/publications/2024-09-12-heterogeneous-sheaf-neural-networks/
- Detailed author exposition: https://alessioborgi.github.io/blog/sheaf/hetsheaf-paper/

## Contribution reported by the source

HetSheaf encodes graph heterogeneity through type-aware local feature spaces and learned restriction maps in a cellular-sheaf structure, rather than relying only on specialised architecture modules. The work also introduces SheafPool, a graph-level readout designed to be invariant under local basis changes.

## Audit targets

- Define the heterogeneous graph and associated cellular sheaf.
- Record stalk dimensions and restriction-map parameterisation by node/edge type.
- State the exact invariance property of SheafPool and its assumptions.
- Separate theoretical invariance claims from benchmark comparisons.
- Check version history and cite the exact version used.

## BBGN relevance

Useful background for the sheaf-neural-network strand and possible heterogeneous extensions. It does not establish B7, Q6, Fano, or Cartan claims.

## Status

**SOURCE IDENTIFIED; MATHEMATICAL AUDIT OPEN.**

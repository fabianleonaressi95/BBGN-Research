# BBGN geometric neural-network prototype

## Canonical representation
\[
q=(x_L,x_R;\ y_L,y_R;\ z_L,z_R)\in(\mathbb Z_2)^6,
\]
where X = East–West, Y = North–South, Z = Zenith–Nadir. L/R are two views of each shared axis, not six independent spatial axes.

The finite Q6 graph has 64 states, 192 labelled edges and 240 square faces. The paired golden physical/internal transform is a candidate embedding, **not** a canonical icosahedral cut-and-project construction. No acceptance window is defined; the 64-to-60 reduction remains unspecified and is not applied.

## Reproduction
From repository root:
\`\`\`sh
python -m unittest discover -s tests -p 'test_q6_geometry.py' -v
python -m neural_network.q6_geometry
pip install torch
python -m neural_network.train_q6 --model both --epochs 300 --seeds 5
\`\`\`

## Leakage control
The 64 states are partitioned into 20/6/6 antipodal orbits (40/12/12 vertices). Each partition is evaluated on its own **induced subgraph**: edges are retained only when both endpoints belong to that partition. No message can cross train/validation/test boundaries. Antipodal partners stay together. Within each training/evaluation pass, the **same target coordinate is hidden at every vertex**; training cycles that shared mask coordinate across the six bits by epoch. This prevents a neighbouring vertex from exposing the target bit through its own unmasked input. Features and projected coordinates are recomputed independently inside each partition after masking.

This removes cross-partition message-passing leakage. It remains a tiny transductive experiment on one fixed graph, not generalisation to unseen graphs or lattice patches.

## Comparison and epistemic limits
- Anisotropic: six edge-label-specific message maps.
- Isotropic: one shared edge message map.
- Parameter budgets are approximately matched: anisotropic width 64 (59,078 parameters) versus isotropic width 118 (58,888 parameters), a relative gap below 0.4%. Widths differ to achieve this match; exact counts are reported.
- Five-seed mean and standard deviation are numerical observations, not proofs.
- L/R-equivariant and sheaf/connection layers remain future work pending fixed representations and transport maps.
- Acceptance window, canonical icosahedral projection, 64-to-60 quotient and projective/celestial target maps remain OPEN/CONDITIONAL.

No physical law or Maxwell/gravity unification is asserted.


## Recorded benchmark
See [NN-BB-02 results](RESULTS_NN-BB-02.md) for the five-seed leakage-controlled comparison and its interpretation limits.

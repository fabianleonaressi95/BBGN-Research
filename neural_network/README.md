# BBGN geometric neural-network prototype

This is an executable first step toward using the paired-axis Q6 geometry as the BBGN network's inductive bias.

## Canonical representation

\[
q=(x_L,x_R;\ y_L,y_R;\ z_L,z_R)\in(\mathbb Z_2)^6,
\]
with X = East–West, Y = North–South, Z = Zenith–Nadir. L/R are two views of each shared axis, not six unrelated spatial axes.

The code keeps separate the Q6 parity state (64 vertices), labelled edges (192), square faces (240), candidate pairwise golden physical/internal coordinates, hemisphere exchange, individual channel flip and global antipode.

The golden transform is a candidate paired-axis feature embedding, **not** a canonical icosahedral cut-and-project construction. No acceptance window is defined. The 64-to-60 reduction is not applied because the four removed states and quotient map remain unspecified.

## Files and reproduction

- \`q6_geometry.py\`: deterministic finite graph and geometry.
- \`train_q6.py\`: optional PyTorch anisotropic/isotropic message passing.
- \`../tests/test_q6_geometry.py\`: standard-library tests.

From repository root:

    python -m unittest discover -s tests -p 'test_q6_geometry.py' -v
    python -m neural_network.q6_geometry
    python -m unittest discover -s tests -p 'test_q6_fano_transport.py' -v
    python -m neural_network.q6_fano_transport
    python -m scripts.benchmarks.q6_fano_transport_synthetic
    pip install torch
    python -m neural_network.train_q6 --model anisotropic --epochs 300 --seed 17
    python -m neural_network.train_q6 --model isotropic --epochs 300 --seed 17

The trainer masks one parity bit per vertex and reconstructs it. Projected coordinates are computed from visible bits only. The task is transductive on a fixed finite graph, not evidence of physical interpretation or out-of-distribution generalisation.

The split groups antipodal pairs to avoid putting a state and its antipode in different partitions. This is only a first leakage safeguard: message passing on the full fixed graph can propagate information across partitions. Inductive tests must hold out lattice patches/graphs.

## Comparison and limitations

- anisotropic: six edge-label-specific message maps.
- isotropic: one shared edge message map.
- Parameter counts are not matched yet; no architectural advantage should be claimed.
- L/R-equivariant and sheaf/connection layers are future work once their representations and transport maps are fixed.
- Acceptance window, canonical icosahedral projection, 64-to-60 quotient and projective/celestial target maps remain OPEN/CONDITIONAL.

Exact finite combinatorics, floating-point embedding checks and empirical training metrics are reported separately. No physical law or Maxwell/gravity unification is asserted.

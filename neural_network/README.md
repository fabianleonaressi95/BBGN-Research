# BBGN geometric neural-network prototype

This directory turns the paired-axis Q6 geometry into executable input data and a first message-passing benchmark.

## Canonical representation

The bit order is fixed as

\[
q=(x_L,x_R;\ y_L,y_R;\ z_L,z_R)\in(\mathbb Z_2)^6,
\]

where X = East–West, Y = North–South, and Z = Zenith–Nadir. L/R are two views of each of the same three axes.

The code keeps separate:
- Q6 parity state (64 vertices);
- labelled six-axis edges (192);
- square faces (240);
- numerical pairwise golden physical/internal coordinates;
- L/R exchange and global antipodal maps.

The pairwise golden transform is a **candidate feature embedding**, not a canonical icosahedral cut-and-project construction. No acceptance window is defined. The 64-to-60 reduction is deliberately not applied because its four removed states and quotient map remain unspecified.

## Files

- neural_network/q6_geometry.py: deterministic finite Q6 graph, feature coordinates and symmetry operations.
- neural_network/train_q6.py: optional PyTorch anisotropic-vs-isotropic message-passing benchmark.
- tests/test_q6_geometry.py: standard-library unit tests.

## Run

From repository root:

    python -m unittest discover -s tests -v
    python -m neural_network.q6_geometry
    pip install torch
    python -m neural_network.train_q6 --model anisotropic --epochs 300 --seed 17
    python -m neural_network.train_q6 --model isotropic --epochs 300 --seed 17

Repeat across multiple seeds before comparing models. The trainer masks one parity bit per vertex and reconstructs it. It uses only projected coordinates computed from the **visible** bits, so the hidden target bit is not directly included in the projection features. The graph is transductive and finite; this is a prototype task, not evidence of physical interpretation or out-of-distribution generalisation.

The split is by global antipodal pairs to avoid putting a state and its antipode in different partitions. This is a first leakage safeguard, not a complete benchmark protocol. In particular, message passing on the full fixed graph can propagate information across partitions; future inductive tests must hold out lattice patches/graphs rather than only vertices.

## Model comparison

- anisotropic: six edge-label-specific message maps, one per paired channel bit.
- isotropic: one shared edge message map for all six edge labels.

The current comparison is intentionally small. Parameter counts are not yet matched; report this limitation and add a parameter-matched baseline before claiming an architectural advantage. The next extension should add a genuinely L/R-equivariant layer and a sheaf/connection layer only after their fibre and transport maps are fixed.

## Exact vs empirical status

- Q6 state/edge/square counts and finite bit operations: exact finite combinatorics.
- Golden-coordinate values and exchange-matrix checks: floating-point numerical checks of an explicitly defined transform.
- Training accuracy: NUMERIC, seed- and configuration-dependent.
- Acceptance-window model set, icosahedral projection, 64-to-60 quotient, projective/celestial target maps and physical interpretation: OPEN or CONDITIONAL; not implemented here.

No Maxwell/gravity unification or learned physical law is asserted.

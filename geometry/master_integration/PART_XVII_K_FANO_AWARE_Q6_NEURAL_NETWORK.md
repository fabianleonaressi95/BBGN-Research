# PART XVII-K — Fano-aware Q6 message passing and controlled ablation

**Status:** implementation added; finite tests and benchmark are wired into CI. Empirical CI result must be read from the matching run before calling this dossier PASS.

## 1. Geometry and state convention

Use the channel-major state
\[
q=v+8\varphi,\qquad v,\varphi\in\mathbb F_2^3.
\]
The six Q6 metric directions are the three vector-coordinate flips and three covector-coordinate flips. The Fano relation is
\[
N_{v\varphi}=1\iff v\ne0,\ \varphi\ne0,\ \varphi(v)=0.
\]
The 7-by-7 incidence matrix is 3-regular and satisfies
\[
NN^T=N^TN=2I+J.
\]

## 2. Implemented architecture

Implementation: `src/q6_fano_mpnn.py`.

The fixed geometry encoder returns four statewise feature blocks:

1. raw input feature;
2. metric message, averaged over the six typed Hamming directions (the six direction-specific messages remain available in `metric_by_direction`);
3. Fano incident message, obtained by averaging over the incident point and covector fibres;
4. Fano nonincident message, obtained analogously over the complementary mixed relation.

The trainable `Q6FanoMPNN` layer applies shared channel mixing, bias and ReLU to the concatenated geometric blocks. `include_fano=False` gives the matched metric-only ablation. Spatial aggregation is geometry-defined; channel weights are trainable.

## 3. Symmetry contract

The implementation and tests claim equivariance under simultaneous coordinate permutations (S_3) acting on (v) and (arphi). These preserve both the standard Hamming metric and the pairing. They do **not** claim full (GL(3,2))-equivariance of the combined architecture: the Singer action does not preserve the standard Q6 Hamming graph.

## 4. Controlled synthetic benchmark

Runner: `scripts/benchmark_q6_fano_mpnn.py`.

- Generate independent Gaussian Q6 state-feature samples from a fixed seed.
- Split train/test examples before fitting any readout.
- Define the synthetic target as the exact Fano incident-neighbour message.
- Fit the same pooled ridge readout on metric-only and metric-plus-Fano features.
- Report held-out MSE and relative reduction.

This is a deliberately controlled structural sanity check: the target is defined by the Fano operator itself. It checks that the incidence branch exposes information unavailable as an explicit feature in the metric-only baseline. It is **not** a natural-image, perception, or scientific-data benchmark and must not be presented as evidence of real-world performance.

## 5. Tests

`tests/test_q6_fano_mpnn.py` checks:

- 7-by-7 Fano incidence, row/column degree 3, and (NN^T=2I+J);
- feature tensor shapes and six-direction message layout;
- equivariance under all six simultaneous axis permutations;
- trainable layer shape and metric-only ablation;
- exact held-out recovery of the synthetic incidence target;
- rejection of malformed inputs.

The master Q6 workflow runs these tests and the synthetic ablation after the finite Parts XVII-A–J audits.

## 6. Open work

- Connect this encoder to the spherical D6 observation pipeline without discarding continuous angular data.
- Train on a real, documented dataset with subject/scene leakage controls.
- Compare isotropic GNN, six-direction anisotropic Q6, sheaf-MPNN, and Fano-aware Q6 under identical splits and parameter budgets.
- Test robustness to channel exchange, antipodal action, and calibrated gauge transport.
- Determine whether the Fano relation improves held-out performance on tasks not synthetically generated from Fano incidence.

**Epistemic classification:** implementation = present; finite structural identities = exact; synthetic benchmark = controlled numerical experiment; real-data advantage = OPEN.

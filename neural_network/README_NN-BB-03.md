# NN-BB-03 — Held-out Q6 patch-size generalization

This experiment asks a different question from NN-BB-02: does message passing learned on small six-axis lattice patches transfer to a larger patch whose graph was not used for training or validation?

## Canonical axes and embedding

The six labelled lattice directions remain paired as
\[
q=(x_L,x_R;\ y_L,y_R;\ z_L,z_R),
\]
with X = East–West, Y = North–South, Z = Zenith–Nadir. They are six coordinate channels organized as two views of three shared axes, not six unrelated physical axes.

For each paired coordinate, candidate features use the orthogonal golden transform
\[
p_i=(q_{i,L}+\tau q_{i,R})/\sqrt{1+\tau^2},\qquad
w_i=(-\tau q_{i,L}+q_{i,R})/\sqrt{1+\tau^2}.
\]
This is a candidate paired-axis feature map, not a proven canonical icosahedral cut-and-project scheme. No acceptance window is defined.

## Protocol

- Each sample is a complete rectangular 6D grid patch with side lengths independently selected from 2 or 3 during training and validation.
- Test patches have shape \(4^6\), contain 4,096 vertices, and are absent from both training and validation.
- Each sample masks one coordinate at one target vertex. The other vertices provide local graph context; no node partition is used.
- Edges are bidirectional and labelled by one of the six paired coordinate directions.
- Anisotropic message passing uses six edge-specific maps; isotropic message passing shares one map.
- Widths 33 and 60 give approximately matched parameter budgets (exact counts are emitted by the run).
- Three seeds, 25 epochs, four independently sampled patches per epoch by default. Test uses 24 deterministic target examples, balanced over all six axes and all four coordinate levels, so the constant-0.5 baseline is stable. Report RMSE and compare against that baseline.

## Reproduction

From repository root:
\`\`\`sh
python -m unittest discover -s tests -p 'test_patch_generalization.py' -v
pip install torch
python -m neural_network.patch_generalization --seeds 3 --epochs 25 --graphs-per-epoch 4
\`\`\`

The benchmark writes JSON to \`q6_patch_generalization_results.json\` and prints the same report. GitHub Actions uploads the JSON as an artifact.

## Interpretation

This tests **size extrapolation within one synthetic six-axis grid family**. It does not test transfer to unrelated graph topologies, canonical cut-and-project model sets, physical observables, or unseen real-world data. A lower RMSE than the baseline is only a numerical observation; an anisotropic/isotropic difference is not a theorem.


## Recorded results
See [NN-BB-03 benchmark results](RESULTS_NN-BB-03.md) for the three-seed held-out-size evaluation and its negative result.

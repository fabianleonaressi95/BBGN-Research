# Geometric AI Lab — developer-tools prototype

**A reproducible geometry-to-graph workbench for geometric machine-learning experiments.**

This prototype is the first runnable software deliverable for a future OpenAI Developer Tools submission. It turns the BBGN/Q6 paired-channel description into a transparent finite graph, exposes the three shared Cartesian axes and two L/R channels, and provides exact structural checks before any neural model is trained.

## Why this tool

Researchers building graph and geometric neural networks often need to move between:
1. a geometric/combinatorial specification;
2. a machine-readable graph and feature representation;
3. reproducible structural checks;
4. controlled model comparisons.

Geometric AI Lab starts with steps 1–3. The next milestone is a small, benchmarked anisotropic-vs-isotropic message-passing task.

## Current prototype

Run with Python 3.10+ and no third-party dependencies:

```bash
python -m developer_tool.demo
python -m unittest discover -s developer_tool/tests -v
```

The demo constructs the six-dimensional binary cube Q6:
- 64 vertices, represented by integers 0–63;
- 192 undirected edges, each labelled by one of six bits;
- 240 square 2-faces;
- two ordered three-bit channels L and R over X, Y, Z;
- global antipode q ↦ q XOR 63;
- signed six-coordinate lift in {−1,+1}⁶.

The axis convention is X = East–West, Y = North–South, Z = Zenith–Nadir. Each axis has an L and an R channel. L/R are two views/channels over the same three axes, not six unrelated spatial axes.

## Evidence and limits

- **EXACT_CERTIFICATE**: counts and identities checked by the standard-library tests directly from the finite Q6 definition.
- **NUMERIC**: none is claimed by this combinatorial prototype.
- **OPEN**: a canonical cut-and-project acceptance window; a geometrically justified 64→60 quotient; a projective/celestial target map; a proved equivariant neural architecture; empirical superiority over baselines.
- The prototype does not claim a new physical law, a proof of generalization, or a completed neural-network benchmark.

A successful unit test certifies only the finite software property tested. It is not a proof of a broader geometric or physical interpretation.

## Roadmap

### M0 — finite geometry (this PR)
- [x] Deterministic Q6 graph generator.
- [x] XYZ × L/R feature convention.
- [x] Antipodal map and signed lift.
- [x] Exact combinatorial tests.

### M1 — model baseline
- [ ] Add isotropic and axis/channel-labelled message passing.
- [ ] Match parameter counts and training budgets.
- [ ] Use grouped antipodal splits and leakage audits.
- [ ] Compare against MLP and standard GNN baselines.

### M2 — geometric research layers
- [ ] Specify and prove the cut-and-project map and acceptance window.
- [ ] Define any quotient only after its kernel and equivariance are explicit.
- [ ] Add connection/sheaf transport only from canonical, documented matrices.
- [ ] Separate exact certificates from floating-point experiments.

### M3 — OpenAI developer experience
- [ ] Add an optional OpenAI API assistant for explaining runs and generating experiment reports.
- [ ] Keep all mathematical computations deterministic and independently executable.
- [ ] Add a guided UI, sample dataset, one-click demo and reproducibility export.
- [ ] Publish a short public demo video and complete setup instructions.

OpenAI API integration is **not yet implemented** in this prototype. It is a planned interface, not a claimed feature.

## Suggested evaluation protocol

For every model comparison, record:
- dataset and graph-generation version;
- train/validation/test split and leakage policy;
- random seeds and hardware;
- parameter count, optimizer, epochs and compute budget;
- accuracy and uncertainty across multiple seeds;
- exact structural checks separately from learned metrics.

A model should not be described as geometrically superior unless the comparison controls parameter count, compute, data splits and leakage.

## Repository relation

This is a developer-tool prototype housed separately from the research dossiers in `developer_tool/`. It consumes the documented Q6 convention but does not rewrite or reinterpret the mathematical dossiers.

## License and status

Research prototype; no license is asserted by this document. The project is experimental and not yet a competition-ready submission.

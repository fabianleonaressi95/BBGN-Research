# NN-BB-03 — Held-out Q6 patch-size benchmark results

**GitHub Actions run:** [53025009342](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53025009342)  
**Code commit:** \`cec9b77c17c454e5d9b75ceb09187df2d746b35f\`  
**Runtime:** Python 3.11, CPU PyTorch  
**Protocol:** 3 seeds (31–33), 25 epochs, 4 training patch instances per epoch; train/validation side lengths independently selected from {2,3}; test shape \(4^6\), 4,096 vertices; 24 balanced test targets (six axes × four coordinate levels).

## Results

| Seed | Anisotropic test RMSE | Isotropic test RMSE | Constant-0.5 baseline |
|---:|---:|---:|---:|
| 31 | 0.4676 | 0.4784 | 0.3727 |
| 32 | 0.4302 | 0.4836 | 0.3727 |
| 33 | 0.5992 | 0.5279 | 0.3727 |
| **Mean** | **0.4990** | **0.4967** | **0.3727** |
| **Sample SD** | **0.0888** | **0.0272** | **0.0000** |

Lower RMSE is better. Both learned models perform worse than the constant baseline on all three seeds. The isotropic mean is marginally lower than the anisotropic mean, but the difference is too small and the experiment too limited to support a model ranking.

## Parameter budget

| Model | Hidden width | Parameters |
|---|---:|---:|
| Anisotropic (six edge-label maps) | 33 | 16,143 |
| Isotropic (shared edge map) | 60 | 16,026 |

Relative parameter-count gap: **0.7248%**.

## Interpretation

- **NUMERIC / negative transfer result:** neither model currently demonstrates size extrapolation from small training patches to a held-out \(4^6\) patch.
- The constant baseline RMSE is exactly the same across seeds because the test targets are balanced over the four coordinate levels on each of the six axes.
- The task is one-node/one-coordinate masked reconstruction; other nodes in the same patch provide local context. Whole patches are the train/validation/test samples; no node-wise split is used.
- This is size extrapolation within one synthetic six-axis Cartesian grid family, not transfer to unrelated graph topologies, canonical icosahedral model sets, physical observables, or real-world data.
- The paired golden physical/internal features remain a candidate feature transform. No acceptance window, canonical cut-and-project construction, or 64-to-60 quotient is established.

**Conclusion:** the current message-passing models do not beat a constant predictor on this held-out-size task. The next iteration should first improve the inductive bias (e.g. explicit axis-relative finite-difference/transport features or a residual coordinate predictor) and expand the held-out patch families. Do not claim anisotropic superiority from these numbers.

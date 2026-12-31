# NN-BB-02 — Leakage-controlled benchmark result

**Run:** GitHub Actions run [53024049484](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53024049484)  
**Code commit:** \`849e1e521321185a89fb8392cfcab01d5f7d9bf9\`  
**Runtime:** Python 3.11, PyTorch 2.16.0+cpu  
**Protocol:** 300 epochs; seeds 17–21; antipodal-orbit split; separate induced train/validation/test subgraphs; same target bit hidden at every vertex per pass; training cycles the hidden coordinate across six bits.

## Results

| Seed | Anisotropic test accuracy | Isotropic test accuracy |
|---:|---:|---:|
| 17 | 0.0833 | 0.5000 |
| 18 | 0.5000 | 0.5000 |
| 19 | 0.3333 | 0.6667 |
| 20 | 0.5000 | 0.5000 |
| 21 | 0.5000 | 0.5000 |
| **Mean** | **0.3833** | **0.5333** |
| **Sample SD** | **0.1826** | **0.0745** |

## Parameter budget

| Model | Hidden width | Parameters |
|---|---:|---:|
| Anisotropic (six edge-label maps) | 64 | 59,078 |
| Isotropic (shared edge map) | 118 | 58,888 |

Relative parameter-count gap: **0.3216%**. The total budgets are close, but hidden widths differ; this is not a perfectly controlled architectural ablation.

## Interpretation

- The isotropic baseline scored 15 percentage points higher in this five-seed run.
- The result is **NUMERIC**, not a theorem and not evidence that isotropy is generally superior.
- Each test partition contains only 12 vertices. The benchmark is transductive on one fixed 64-state graph; it does not test transfer to unseen graphs or lattice patches.
- No physical interpretation, canonical icosahedral cut-and-project construction, acceptance window, or 64-to-60 quotient is established.
- The key leakage safeguards are now explicit: no inter-partition edges, and no neighbouring vertex can reveal a target coordinate that is left visible in its own features.

**Conclusion:** the current Q6 prototype does not demonstrate an advantage for anisotropic message passing. The next meaningful experiment should enlarge the graph/patch family and use repeated held-out graphs, while preserving the no-cross-partition and shared-mask rules.

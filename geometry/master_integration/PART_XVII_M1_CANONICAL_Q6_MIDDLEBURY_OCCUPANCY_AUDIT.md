# Part XVII-M1 — Canonical Q6 state indexing and Middlebury occupancy audit

**Branch:** `research/q6-continuous-binocular-lift`  
**Status:** canonical posterior/state-index alignment **PASS**; official data download, scene-family split and GT-correspondence occupancy audit **PASS** as **NUMERIC_DATASET_AUDIT**.

## 1. Canonical bit order

The repository's Q6 graph fixes the vertex bit order as

\[
(X_L,X_R,Y_L,Y_R,Z_L,Z_R).
\]

The continuous binocular adapter naturally computes three primal coordinates \(v=(v_X,v_Y,v_Z)\) and three dual coordinates \(\phi=(\phi_X,\phi_Y,\phi_Z)\). Its conceptual blocked pair \((v,\phi)\) must therefore be interleaved before indexing the graph:
\[
(v_X,\phi_X,v_Y,\phi_Y,v_Z,\phi_Z).
\]
The posterior array is now indexed directly by the canonical 0–63 Q6 state integer. This prevents a silent permutation mismatch between the continuous lift and every downstream Q6 edge/Fano operator. A deterministic test checks the nontrivial sign pattern \(L=(+,-,+),R=(-,+,-)\), whose canonical state is 25.

## 2. Dataset occupancy audit

`scripts/audit_q6_middlebury_occupancy.py` downloads no data itself; it consumes the official quarter-resolution training set prepared by `scripts/prepare_middlebury_eval3.py`. It:
- requires all 15 labelled training scenes;
- uses deterministic scene-family-disjoint 9/3/3 scene splits (7/2/3 families); suffix variants E/L/P stay with their base scene whenever that base is present;
- uses per-scene `calib.txt`, left disparity GT, and `disp0GTy.pfm` where present;
- forms calibrated left/right rays at GT correspondences, with the adapter's explicit metric-dependent lowering in the shared rectified camera frame;
- reports both all-valid-GT and non-occluded masks;
- samples at most 4096 valid correspondences per scene and mask, with deterministic seeds;
- reports soft state mass, hard argmax occupancy, mean posterior entropy, effective state count, and six bit marginals in canonical interleaved order.

This is a geometry/data-coverage audit, not a stereo accuracy benchmark: it uses GT correspondences to inspect the occupancy of the observation lift. It must not be interpreted as a prediction result or used to tune parameters on held-out scenes.

## 3. Reproduction

```bash
python scripts/prepare_middlebury_eval3.py --root data/middlebury_eval3
python scripts/audit_q6_middlebury_occupancy.py --root data/middlebury_eval3 --output reports/q6_middlebury_occupancy.json
python -m pytest -q tests/test_q6_stereo_adapter.py tests/test_q6_middlebury_occupancy.py
```

The dedicated GitHub Actions workflow downloads the official quarter-resolution input, left-GT, and vertical-GT archives, runs unit tests and the 15-scene audit, then uploads the JSON report as an artifact. Dataset-origin claims and metrics should cite Middlebury Eval3 documentation; the data audit is not a substitute for the benchmark SDK.


## 4. Observed Middlebury run — 2026-12-31

**GitHub Actions:** [run #53048968463](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53048968463) — unit tests, official archive download, calibrated GT-correspondence occupancy audit and JSON artifact all completed successfully. Artifact: `q6-middlebury-occupancy`. The latest run uses the corrected canonical interleaved posterior index and the leakage-safe scene-family split.

The audit sampled 4096 correspondences per scene and mask (61,440 samples for each mask across 15 scenes). Scene counts were 9/3/3; independent family counts were 7/2/3. Vertical-disparity GT was present in 12/15 scenes. For the other three scenes (`ArtL`, `Teddy`, `PlaytableP`) the audit used `dy = 0` and recorded that limitation.

| Split | Scenes / families | Mean effective states `exp(mean entropy)`, all GT | Mean effective states, non-occ. | Hard MAP states |
|---|---:|---:|---:|---:|
| Train | 9 / 7 | 31.89 | 31.93 | 6 |
| Validation | 3 / 2 | 32.41 | 32.41 | 6 |
| Internal test | 3 / 3 | 32.31 | 32.34 | 6 |
| All | 15 / 12 | 32.08 | 32.10 | 6 |

Across all 15 scenes:
- Pooled soft posterior mass above `1e-3` occupies 56/64 states on all-valid GT and 55/64 on non-occluded GT.
- Hard maximum-posterior assignment occupies only **6/64** states: `{48,49,51,60,61,63}`, in canonical bit order `(X_L,X_R,Y_L,Y_R,Z_L,Z_R)`.
- The six hard-MAP states all have `Z_L=Z_R=1`. The two optical-axis sign marginals are approximately 0.873; the X and Y marginals are near 0.5.
- Effective soft support is approximately 32 states per correspondence, and the all-valid/non-occluded results are close.

**Interpretation:** hard MAP quantization collapses to six vertices, while the full posterior retains broad soft support across most of Q6. The neural input must therefore retain the full posterior and continuous ray coordinates. This is a dataset geometry finding, not a stereo accuracy result. No oblique frame or temperature was tuned against validation/test labels.

The updated machine-readable certificate is `certificates/Q6_MIDDLEBURY_SOFT_STATE_OCCUPANCY.json`.

## 5. Next experimental gate

Before training, freeze this posterior/state-index convention and the scene split. Then run the four model families on identical candidate sets and report per-scene EPE and bad-pixel rates. The present audit is a necessary input-coverage check, not that four-way benchmark.

# Part XVII-M1 — Canonical Q6 state indexing and Middlebury occupancy audit

**Branch:** `research/q6-continuous-binocular-lift`  
**Status:** posterior/state-index alignment is an exact implementation correction; dataset occupancy is a **NUMERIC_DATASET_AUDIT** to be executed against the official archives.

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
- preserves the pre-existing scene-level 9/3/3 split;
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

**GitHub Actions:** [run #53048401242](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53048401242) — tests, official archive download, all-15-scene calibrated correspondence audit and JSON artifact completed successfully. Artifact: `q6-middlebury-occupancy`.

The audit sampled 4096 correspondences per scene and mask (61,440 samples for each mask across 15 scenes). The scene-level split was 9/3/3. Vertical-disparity GT was present in 12/15 scenes; for the remaining three scenes the audit explicitly used \(d_y=0\) and recorded that limitation.

| Split | Scenes | Mean effective states \(e^{H}\), all GT | Mean effective states, non-occ. | Hard MAP states, both masks |
|---|---:|---:|---:|---:|
| Train | 9 | 32.12 | 32.15 | 6 |
| Validation | 3 | 32.27 | 32.29 | 6 |
| Test | 3 | 31.78 | 31.79 | 6 |
| All | 15 | 32.08 | 32.11 | 6 |

Across all 15 scenes:
- Mean soft posterior mass above \(10^{-3}\): 56/64 states on all-valid GT and 54/64 on non-occluded GT.
- Hard maximum-posterior assignment occupies only **6/64** states: \(\{48,49,51,60,61,63\}\), in canonical bit order \((X_L,X_R,Y_L,Y_R,Z_L,Z_R)\).
- The two optical-axis sign bits are positive in about 87.3% of posterior mass each. The two Y marginals are approximately 0.5, and the X marginals are approximately 0.52 and 0.50.
- The six hard-MAP states all have \(Z_L=Z_R=1\); they also show coupled Y signs and an asymmetric set of X sign pairs.

**Interpretation:** the calibrated soft lift does not collapse to six states; its per-correspondence effective support is about 32 and its pooled soft mass spans 54–56 states at the stated threshold. But hard argmax quantization collapses to six states. Therefore the neural input must retain the full posterior and continuous ray coordinates. Replacing the posterior by a 6-bit MAP state would destroy most of the intended Q6 state coverage. This is a dataset geometry finding, not a stereo accuracy result.

The all-valid and non-occluded summaries are close, so the occupancy bias is not explained only by occlusions. The identity camera-axis frame was used; no oblique frame or temperature was tuned against validation/test labels.

## 5. Next experimental gate

Before training, freeze this posterior/state-index convention and the scene split. Then run the four model families on identical candidate sets and report per-scene EPE and bad-pixel rates. The present audit is a necessary input-coverage check, not that four-way benchmark.

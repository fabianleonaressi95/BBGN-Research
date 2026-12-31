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

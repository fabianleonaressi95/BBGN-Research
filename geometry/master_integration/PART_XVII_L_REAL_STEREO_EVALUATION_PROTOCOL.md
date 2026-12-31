# Part XVII-L — Calibrated continuous binocular lift to Q6 and real stereo evaluation

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Status:** calibrated Q6 adapter implemented; unit tests and official quarter-resolution data audit **PASS**; scene-family leakage control **PASS**; model training and predictive evaluation **OPEN**.

## 1. Dataset and calibration source

Use Middlebury Stereo Evaluation v3 at quarter resolution for the first controlled real-image experiment. The official Eval3 page provides 15 labelled training pairs, 15 test pairs without public GT, input `im0.png`, `im1.png`, and `calib.txt`, left disparity `disp0GT.pfm`, non-occluded masks, and a separate vertical-disparity GT archive. Quarter-resolution inputs are up to 750x500 and the official page lists 30 MB input, 13 MB left GT, and 15 MB y-disparity GT archives.

- Official Eval3 downloads: https://vision.middlebury.edu/stereo/submit3/
- Eval3 feature notes, including imperfect rectification and floating-point disparity GT: https://vision.middlebury.edu/stereo/eval3/MiddEval3-newFeatures.html
- 2014 scene documentation: https://vision.middlebury.edu/stereo/data/scenes2014/

Preparation:

```bash
python scripts/prepare_middlebury_eval3.py --root data/middlebury_eval3
python scripts/audit_middlebury_eval3.py --root data/middlebury_eval3
```

The preparation script downloads input, left-view GT, and vertical-disparity GT. No images or labels are committed to Git. `calib.txt` is read per scene; camera matrices are never guessed from image dimensions.

## 2. Three axes and two views: exact interface

For a candidate correspondence, let (p_L=(x_L,y_L)) and (p_R=(x_R,y_R)) be pixel coordinates. Parse the calibrated pinhole matrices (K_L,K_R) from each scene's `calib.txt` and compute unit bearing vectors

\[
r_L = \frac{K_L^{-1}(x_L,y_L,1)^T}{\|K_L^{-1}(x_L,y_L,1)^T\|},\qquad
r_R = \frac{K_R^{-1}(x_R,y_R,1)^T}{\|K_R^{-1}(x_R,y_R,1)^T\|}.
\]

The first three continuous coordinates describe the left-view vector and the second three the right-view covector. The right ray is lowered using the Euclidean metric of Middlebury's shared rectified camera frame. Given an oriented primal basis matrix (E) (basis vectors as columns),

\[
v=E^{-1}r_L,\qquad \varphi=E^T r_R,\qquad
\varphi^T v=r_R^T r_L.
\]

The pairing is preserved exactly, including for an oblique frame. The default (E=I) uses the calibrated camera axes. Any nonidentity frame must be fixed without inspecting validation or test labels. This is an explicit metric-dependent lowering, **not** a coordinate-free identification (V=V^*) for arbitrary unrectified rigs.

### Canonical Q6 vertex order and soft lift

The repository's canonical neural-network vertex order is interleaved:
`(X_L,X_R,Y_L,Y_R,Z_L,Z_R)). For axis index `i = 0,1,2`, the left sign bit is `b[2*i]` and the right sign bit is `b[2*i+1]`. The equivalent blocked channel-major packing is `q_cm = v_bits + 8*phi_bits`, where `v_bits = sum_i b[2*i]*2^i` and `phi_bits = sum_i b[2*i+1]*2^i`. The actual returned interleaved state index is

\[
s_{\rm int}=\sum_{i=0}^{2}\left(b_{2i}2^{2i}+b_{2i+1}2^{2i+1}\right).
\]

For each continuous coordinate, set `p_L[i] = sigmoid(v[i]/T)` and `p_R[i] = sigmoid(phi[i]/T)`. The posterior at interleaved vertex `s` is the product Bernoulli law

\[
P(s\mid r_L,r_R)=
\prod_{i=0}^{2}
p_{L,i}^{b_{2i}}(1-p_{L,i})^{1-b_{2i}}
p_{R,i}^{b_{2i+1}}(1-p_{R,i})^{1-b_{2i+1}},
\qquad \sum_{s=0}^{63}P(s)=1.
\]

The implementation uses temperature `T=0.5` by default and returns probabilities in the interleaved order. This is a soft partition of unity, not hard binarization. The forward optical-axis component is usually positive, so hard MAP occupancy is expected to be concentrated; the full posterior must be retained. The Fano relation acts on the canonical discrete state index and does not replace the continuous camera observations.

## 3. Implemented code

- `src/q6_stereo_adapter.py`
  - parse Middlebury `cam0`, `cam1`, `doffs`, baseline and image metadata;
  - calibrated pinhole rays;
  - normalized soft 64-state Q6 probabilities;
  - 18-channel state features (weighted RGB left/right, RGB residual, both continuous rays, candidate (d_x,d_y), posterior);
  - bilinear candidate-correspondence sampling, including nonzero vertical displacement;
  - candidate match targets and posterior decoding of a scalar Q6 model head.
- `src/middlebury_eval3.py`
  - discover `calib.txt` and optional `disp0GTy.pfm`;
  - preserve all-valid-GT and non-occluded masks separately;
  - load calibration and vertical GT without guessing missing values.
- `scripts/prepare_middlebury_eval3.py`: official Q-resolution input, left-GT and y-GT archives.
- `scripts/audit_middlebury_eval3.py`: report scene splits, calibration availability, vertical-GT availability, all-GT and non-occluded pixel counts.
- `tests/test_q6_stereo_adapter.py`: calibration parser, ray normalization, soft posterior, continuous feature retention, decoder, bilinear sampling, nonzero (d_y), and candidate-label tests.
- `tests/test_middlebury_eval3.py`: PFM, split isolation, image/mask semantics, and calibration/vertical-GT discovery.
- `.github/workflows/q6-real-stereo-data-audit.yml`: dedicated unit-test CI.

## 4. Leakage-safe evaluation

The 15 labelled scenes are split by **scene family**, not pixel, crop, or individual variant; default seed `20261231` gives 9/3/3 train/validation/internal-test scenes (7/2/3 families). Variants with suffix E/L/P remain with their base scene whenever that base is present. The official hidden-GT test set is not used for model selection. All crops/candidates from a scene inherit its split. The all-valid-GT mask and non-occluded mask are reported separately; do not score only the non-occluded mask and call it the full benchmark metric.

Required matched comparison:

1. isotropic graph baseline;
2. six-direction anisotropic Q6 metric;
3. rank-two binocular cellular-sheaf diffusion / Sheaf-MPNN;
4. Q6 metric + Fano incidence.

Use identical scene splits, candidate sets, feature channels where meaningful, disparity ranges, train-only normalization, optimization budget, stopping rule, and seeds. Report per-scene EPE, bad-1px and bad-3px, and all-pixel/non-occluded results separately. Pixels are not independent experimental replicates; uncertainty must be summarized at scene level.

## 5. Evidence boundary

- **IMPLEMENTED:** calibrated continuous image-to-Q6 adapter and sampler; no forced (d_y=0); soft partition of unity; separate all-GT/non-occluded masks.
- **EXACT/UNIT TESTS:** calibration parsing, pinhole ray normalization, posterior normalization, feature reconstruction across 64 states, bilinear sampling, candidate labels and model-head decoding (pending latest CI result).
- **NUMERIC_DATASET_AUDIT:** official quarter-resolution archives downloaded in GitHub Actions; 15 labelled scenes audited, all 15 calibrated, vertical-disparity GT present in 12/15; all-GT and non-occluded masks retained separately. The scene-family split is disjoint and deterministic.
- **OPEN:** training loop, matched-budget four-way ablation, per-scene EPE/bad-pixel measurements, confidence intervals, official hidden-test submission.
- No empirical claim of improved stereo accuracy is made by this adapter or its unit tests.

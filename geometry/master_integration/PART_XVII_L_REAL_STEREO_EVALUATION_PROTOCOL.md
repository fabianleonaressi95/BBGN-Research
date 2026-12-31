# Part XVII-L — Calibrated continuous binocular lift to Q6 and real stereo evaluation

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Status:** continuous Q6 observation adapter implemented; unit/CI verification pending for latest head; real-data training and evaluation **OPEN**.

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

For a candidate correspondence, let (p_L=(x_L,y_L)) and (p_R=(x_R,y_R)) be pixel coordinates. Parse the two calibrated pinhole matrices (K_L,K_R) from `calib.txt) and compute unit bearing vectors

[
r_L = \fracrac{K_L^{-1}(x_L,y_L,1)^T}{|K_L^{-1}(x_L,y_L,1)^T|},qquad
r_R = \fracrac{K_R^{-1}(x_R,y_R,1)^T}{|K_R^{-1}(x_R,y_R,1)^T|}.
]

The first three coordinates are the (X,Y,Z) axes of the left view; the second three are dual coordinates for the right view. The right ray is first lowered by the Euclidean metric in Middlebury's shared rectified frame. Given an oriented primal basis matrix (E) (basis vectors as columns), the exact coordinate transforms are
[
v=E^{-1}r_L,qquad \varphi=E^T r_R,qquad
\varphi^T v=r_R^T r_L.
]
Thus the pairing is preserved exactly, even for an oblique frame. The default (E=I) uses the calibrated camera axes. A fixed oblique (E) may be specified to orient the three axes differently; it must be selected without looking at validation/test labels. This remains an explicit metric-dependent lowering, **not** a coordinate-free identification (V=V^*) for arbitrary unrectified rigs.

A camera ray in the forward field has positive optical-axis coordinate. With (E=I), the corresponding sign bit is therefore biased toward (+1); a hard sign partition would underuse half the states. The adapter deliberately uses a soft distribution (default temperature 0.5), and exposes (E) so an oriented projective/oblique frame can be audited. State occupancy must be reported before claiming that all 64 states are effectively used.

For each of the six continuous ray components, use a soft sign probability (p_i=sigma(r_i/T)). The 64 Q6 state probabilities are the product Bernoulli distribution

[
P(v,\varphimid r_L,r_R)=
prod_{i=1}^{3}p_{L,i}^{v_i}(1-p_{L,i})^{1-v_i}
prod_{i=1}^{3}p_{R,i}^{\varphi_i}(1-p_{R,i})^{1-\varphi_i},
quad q=v+8\varphi.
]

Thus (sum_{q=0}^{63}P(q)=1). This is a soft partition of unity over sign sectors, not hard quantization. Every state feature retains weighted continuous left/right rays, RGB values, absolute photometric residual, candidate ((d_x,d_y)), and its posterior. The Fano relation (\varphi(v)=0) acts on the discrete state index; it does not replace the continuous camera observations.

Candidate displacement convention in the sampler is explicitly ((d_x,d_y)=p_L-p_R). Both components are retained, so imperfect rectification is not silently forced to (d_y=0). Ground-truth candidate labels compare both components when vertical GT is present.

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

The 15 labelled scenes are split by scene, not pixel or crop; default seed `20261231), 9/3/3 train/validation/internal-test. The official hidden-GT test set is not used for model selection. All crops/candidates from a scene inherit its split. The all-valid-GT mask and non-occluded mask are reported separately; do not score only the non-occluded mask and call it the full benchmark metric.

Required matched comparison:

1. isotropic graph baseline;
2. six-direction anisotropic Q6 metric;
3. rank-two binocular cellular-sheaf diffusion / Sheaf-MPNN;
4. Q6 metric + Fano incidence.

Use identical scene splits, candidate sets, feature channels where meaningful, disparity ranges, train-only normalization, optimization budget, stopping rule, and seeds. Report per-scene EPE, bad-1px and bad-3px, and all-pixel/non-occluded results separately. Pixels are not independent experimental replicates; uncertainty must be summarized at scene level.

## 5. Evidence boundary

- **IMPLEMENTED:** calibrated continuous image-to-Q6 adapter and sampler; no forced (d_y=0); soft partition of unity; separate all-GT/non-occluded masks.
- **EXACT/UNIT TESTS:** calibration parsing, pinhole ray normalization, posterior normalization, feature reconstruction across 64 states, bilinear sampling, candidate labels and model-head decoding (pending latest CI result).
- **PENDING DATA RUN:** downloading and auditing the official archives on a machine with the dataset present.
- **OPEN:** training loop, matched-budget four-way ablation, per-scene EPE/bad-pixel measurements, confidence intervals, official hidden-test submission.
- No empirical claim of improved stereo accuracy is made by this adapter or its unit tests.

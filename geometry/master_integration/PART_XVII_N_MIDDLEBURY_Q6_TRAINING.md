# Part XVII-N — Q6/Middlebury five-way training and diagnostics

**Status:** first five-way CI run PASS; first pilot NUMERIC but NON-DISCRIMINATING; expanded diagnostic run pending.

## 1. Experimental question

Does adding Q6 directional structure, a rank-two sheaf feature, Fano incidence, or the BBGN local Majorana torsion operator improve binocular candidate reranking over the common continuous descriptor?

The benchmark is a candidate-reranking experiment, not an end-to-end stereo network. It uses Middlebury Eval3 quarter-resolution scenes, a calibration-bounded uniform horizontal disparity grid, and scene-family-disjoint train/validation/test partitions. Candidate proposals are generated independently of ground truth; GT labels candidates and evaluates predictions.

## 2. Five matched feature families

All variants share the same sampled pixels, candidate set, scene split, StandardScaler and SGDClassifier(log_loss) training budget.

1. **Isotropic:** 17 continuous binocular descriptor channels.
2. **Anisotropic Q6:** descriptor plus six typed one-bit-neighbour posterior-difference summaries.
3. **Sheaf:** descriptor plus six direction-resolved edge-energy summaries of the rank-two state cochain. This is a fixed flat feature ablation, not a learned Sheaf-MPNN.
4. **Fano:** descriptor plus 14 soft Fano expected-incidence coordinates.
5. **Majorana:** descriptor plus the local exterior-fibre torsion response
   \\(K_T=\\varepsilon(e_{012}-e_{345})+\\varepsilon(e_{012}-e_{345})^*\\).
   The implementation explicitly permutes interleaved stereo bits \\((X_L,X_R,Y_L,Y_R,Z_L,Z_R)\\) into the blocked exterior basis \\((X_L,Y_L,Z_L\\mid X_R,Y_R,Z_R)\\). Runtime checks include self-adjointness, rank 28, \\(\\operatorname{Tr}(K_T^2)=32\\), exchange involution and exchange-oddness. This is a local Majorana/torsion feature ablation, not the complete global BBGN Majorana dynamics.

## 3. First successful pilot

Run [53051212053](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53051212053), artifact `q6-middlebury-five-way-training`.

| Variant | Validation EPE | Test EPE | Test bad-1 | Test bad-3 |
|---|---:|---:|---:|---:|
| Isotropic | 0.1335023 | 0.1735838 | 0 | 0 |
| Anisotropic | 0.1335023 | 0.1735838 | 0 | 0 |
| Sheaf | 0.1335023 | 0.1735838 | 0 | 0 |
| Fano | 0.1335023 | 0.1735838 | 0 | 0 |
| Majorana | 0.1335023 | 0.1735838 | 0 | 0 |

The test scenes were Adirondack, Shelves and Vintage (96 sampled pixels per scene); validation scenes were Teddy, Motorcycle and MotorcycleE (96 each). Nine scenes were used for training. Candidate step was 2 px and vertical disparity was fixed to zero.

**Interpretation:** CI execution and artifact upload passed. The reported aggregate metrics are identical, so this pilot does not establish a performance advantage for any geometric feature. It also does not establish that the models make identical per-pixel predictions, because the first report did not save prediction fingerprints or score diagnostics.

## 4. Diagnostic expansion (XVII-N2)

The follow-up benchmark increases the sample cap to 512 pixels per scene and adds:

- selected and ground-truth disparity for each held-out sampled pixel;
- training log loss for each feature family;
- feature matrix dimensions, numerical rank, and zero-variance columns;
- pairwise selected-disparity agreement;
- pairwise Pearson correlation of candidate scores, overall and by held-out scene.

This determines whether identical coarse metrics arise from identical predictions, different candidate rankings, or collapsed/redundant feature channels.

## 5. Evidence labels and limitations

- **PASS:** first five-way pipeline run, data preparation, training, JSON report and artifact upload.
- **NUMERIC:** first-pilot EPE and bad-pixel measurements listed above.
- **OPEN:** whether the added geometric/Majorana features improve generalization.
- **LIMITATIONS:** horizontal-only candidate search; three held-out scenes; linear candidate scorer; the follow-up diagnostics are not yet a multi-seed confidence study or a learned global Majorana network.

Next stages after diagnostic review: multiple fixed seeds and broader held-out sampling; add nonzero vertical disparity using Middlebury vertical GT and report 2D EPE on all-valid and non-occluded masks; then train a nonlinear architecture with explicit three-axis/two-view and Majorana structure.

No merge is requested.


## XVII-N3 — 512-pixel diagnostic result: candidate/GT scale failure

**CI PASS:** run [53051726731](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53051726731), artifact `q6-middlebury-five-way-diagnostics` (139,035 bytes).

The report records 512 test pixels in each of Adirondack, Shelves and Vintage. However, the selected disparity is exactly **0 for every test pixel in every one of the five variants**. The ground-truth values in those sampled test pixels range only from 0.0414 to 0.5149 (mean 0.1717). Since the candidate grid advances in 2-pixel steps and labels candidates within 1 pixel of GT, zero is the sole positive candidate for all reported test pixels. Consequently the reported EPE is simply the mean GT disparity for each scene, not evidence of successful stereo matching.

| Test scene | EPE (all five variants) | bad-1 | bad-3 |
|---|---:|---:|---:|
| Adirondack | 0.1148927 | 0 | 0 |
| Shelves | 0.1219431 | 0 | 0 |
| Vintage | 0.2783398 | 0 | 0 |

All five variants have exactly 100% selected-disparity agreement. Mean pairwise candidate-score Pearson correlations range from 0.99699 (isotropic/Majorana) to 0.99999 (anisotropic/sheaf). Training log loss differs (isotropic 0.06462; anisotropic 0.05952; sheaf 0.05934; Fano 0.05581; Majorana 0.05468), but this does not rescue the evaluation: winner-takes-all predictions are degenerate at zero.

Feature diagnostics show nonzero structural differences, but also constant columns: isotropic rank 16/17; anisotropic 22/23; sheaf 22/23; Fano 30/31; Majorana 47/84. The Majorana response has 38 zero-variance columns in this sampled training matrix, in addition to the shared constant base column. This is a material feature-utilization warning, not evidence that the underlying exact operator is wrong.

**Corrected verdict:** pipeline and artifact **PASS**; predictive stereo result **INVALID / NOT ESTABLISHED** because GT/candidate disparity scale is inconsistent with the 2-pixel candidate step (or the selected GT source/units need correction). Earlier EPE/bad-pixel numbers must not be presented as a meaningful stereo score.

**Required next action before any performance claim:** audit the exact Eval3 archive file selected for each scene, PFM units/scale, calibration `ndisp`, image resolution and any quarter-resolution disparity conversion. Add assertions and report GT quantiles, candidate-grid min/max/count, positive-candidate counts, and nonzero-GT coverage per scene. Then rebuild the candidate grid in the same pixel units as GT and rerun. Keep the current report as a failed/diagnostic pilot; do not overwrite its evidence history.


## XVII-N4 — source-data units audit

Added `scripts/audit_middlebury_disparity_units.py` and inserted it before training in the Actions workflow. It records, per scene, the exact selected GT PFM path and header (magic, dimensions, signed scale/endian), raw loaded GT quantiles, image/GT shapes, calibration width/height/ndisp, focal lengths and principal-point offset, plus diagnostic scale hypotheses (0.25, 1, 4, 256 and 1/256). These hypotheses are diagnostic only; the training labels are not rescaled automatically.

The audit is required because the prior run's GT quantiles (0.041–0.515) are incompatible with a 2-pixel candidate step if interpreted as ordinary quarter-resolution pixel disparities. Official Eval3 documentation specifies Q-resolution GT and calibration ranges (up to 750×500 and ndisp up to 200), and describes PFM disparities in pixel units; the SDK also scales quarter-resolution output by four when evaluating at full resolution. The exact downloaded files and calibration values must decide whether the mismatch is a loader/selection problem or a convention mismatch; no scale factor is assumed.

**Status:** audit code and workflow step committed; inspect the new Actions artifact before changing candidate generation. Do not treat any rescaled diagnostic hypothesis as ground truth without agreement with the official SDK/file convention.


## XVII-N5 — root-cause correction: Middlebury PFM convention and doffs

The units audit exposed two coupled coordinate errors. The earlier N3 diagnosis that the GT/candidate scale was unresolved is superseded by this source-level finding.

1. The official Q archive uses PFM headers such as `scale=-0.003922`. The repository's generic PFM reader multiplied the stored disparity samples by `abs(scale)`, reducing pixel disparities by about 255. Established RAFT-family Middlebury readers use the sign to determine byte order and preserve the stored disparity samples; the Middlebury loader now calls `read_pfm(..., apply_scale=False)`. Generic PFM reads retain standards-style scaling by default. A regression test locks both behaviours.
2. Initial implementation mistake (superseded by XVII-N13): it added doffs to the image shift. Middlebury PFM disparity is the pixel-coordinate difference d=u_L-u_R, so the right-image coordinate is u_R=u_L-d. The offset doffs=cx1-cx0 enters only the depth conversion Z=baseline*fx/(d+doffs).
3. The candidate search is now subpixel: (d=0,0.5,1.0,\ldots,ndisp-1), with a 0.25-pixel matching tolerance. Right-image candidates are bilinearly sampled. Calibration dimensions must match Q image dimensions; otherwise the run stops rather than silently rescaling.
4. The per-scene pixel cap is reduced from 512 to 128 to keep the candidate-row budget approximately comparable after the fourfold denser disparity grid.

The training workflow now runs the PFM convention regression test, downloads the official Q-resolution images/GT, emits the PFM/calibration audit, then trains the five candidate scorers. The audit reports raw stored GT quantiles, PFM header/endianness, doffs, calibration dimensions, the actual correspondence-shift range from d, and the separate depth denominator d+doffs.

**Evidence boundary:** the earlier five-way pilot and its degenerate zero-disparity predictions are invalid for stereo conclusions because both the GT decoding and image correspondence shift were wrong. The corrected run is pending; no new accuracy or Majorana advantage is claimed until its artifact is inspected.


## XVII-N6 — corrected five-way run after PFM/doffs repair

**CI PASS:** run [53052443354](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53052443354), artifact [q6-middlebury-five-way-diagnostics](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53052443354/artifacts/18366211586). The run includes the PFM convention regression test, official Q data download, 15-scene calibration audit and corrected five-way training.

Audit examples:
- Adirondack: Q image 718×496, `ndisp=73`, `doffs=53.271`, GT median (29.5963), max (63.0448).
- Shelves: 738×497, `ndisp=60`, `doffs=47.561`, GT median (28.9937), max (50.4530).
- Vintage: 722×480, `ndisp=190`, `doffs=36.633`, GT median (60.6523), max (161.0311).
All calibration dimensions match the corresponding Q images. The former apparent subpixel GT range was caused by the erroneous 1/255 multiplication.

Historical protocol (superseded by XVII-N13): 9 train / 3 validation / 3 test scenes; 128 sampled pixels per scene; (d)-grid step 0.5 Q pixels; positive-label tolerance 0.25; incorrectly shifted image by (d+doffs); bilinear right sampling; horizontal-only (dy=0). The three test scenes are Adirondack, Shelves and Vintage.

| Variant | Validation EPE | Test EPE | Test bad-1 | Test bad-3 |
|---|---:|---:|---:|---:|
| Isotropic | 27.1143 | 36.4531 | 99.48% | 96.35% |
| Anisotropic | 26.5258 | 35.5403 | 99.22% | 95.57% |
| Sheaf | 26.8157 | 37.7995 | 99.48% | 96.61% |
| Fano | 24.0654 | 29.6047 | 99.22% | 95.05% |
| Majorana local torsion | **20.5361** | **23.6167** | **98.18%** | **93.49%** |

Majorana has the lowest EPE on all three test scenes (Adirondack 16.8705, Shelves 21.8596, Vintage 32.1202). Its selected disparities are genuinely different from the other models: agreement with isotropic is 20.31%; mean candidate-score Pearson correlation with isotropic is 0.0791, and with anisotropic is -0.2597.

**Interpretation:** this is a real numeric separation in this one pilot, not a validated performance gain. Every model remains extremely inaccurate: over 98% of sampled test pixels exceed 1 Q-resolution pixel error. The test has only 384 sampled pixels across three scenes, one seed, and no vertical disparity. Therefore Majorana is **NUMERIC / PROMISING PILOT, NOT PROVED**; a statistically meaningful or practical stereo advantage remains OPEN.

The feature matrices still contain constant/redundant channels (Majorana rank 47/84, with 38 zero-variance columns on the training sample). This is an implementation/representation issue to investigate separately from the exact algebraic properties of (K_T).

## XVII-N7 — next diagnostic refinement

The next run changes the training/evaluation protocol in two ways:
1. Train only on non-occluded GT pixels, while reporting both all-valid and non-occluded test metrics.
2. Add a non-learned RGB sum-of-absolute-differences (SAD) candidate selector as a classical photometric baseline.

It also reports positive-candidate counts per pixel, so candidate coverage can be distinguished from candidate ranking quality. These are diagnostics, not a replacement for a learned stereo architecture. The workflow adds direct tests of both Middlebury PFM loading and subpixel stereo sampling. The new run is pending.


### XVII-N7 result — non-occluded training and RGB-SAD control

**CI PASS:** run [53052661574](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53052661574), artifact [q6-middlebury-five-way-diagnostics](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53052661574/artifacts/18366740011). The run passed both `test_middlebury_eval3.py` and `test_q6_stereo_adapter.py`.

Training used non-occluded GT pixels only; evaluation reports all-valid and non-occluded metrics.

| Variant | Test EPE, all-valid | Test bad-1 | Test EPE, non-occluded | Test bad-1, non-occluded |
|---|---:|---:|---:|---:|
| Isotropic | 42.4704 | 99.48% | 42.7123 | 99.44% |
| Anisotropic | 38.1295 | 98.96% | 38.5259 | 99.16% |
| Sheaf | 37.6550 | 98.96% | 38.0208 | 99.16% |
| Fano | 35.1964 | 99.74% | 35.4309 | 100.00% |
| Majorana local torsion | **27.6795** | 99.48% | **27.6933** | 99.72% |
| Classical RGB-SAD | 29.9229 | **98.96%** | 29.8602 | **98.88%** |

The test candidate grid covers every sampled GT pixel: each group has exactly one positive candidate; candidate counts per pixel are 145 (Adirondack), 119 (Shelves) and 379 (Vintage).

**Interpretation:** Majorana retains the lowest EPE among the five learned feature variants and beats RGB-SAD on EPE, but RGB-SAD has a slightly better bad-1 rate. Every method still has approximately 99% bad-1 pixels. Training only on non-occluded samples did not improve the previous all-valid-training pilot (Majorana test EPE moved from 23.6167 to 27.6795). Therefore the earlier lower EPE is not yet a robust or practical stereo advantage. EPE and bad-pixel ranking disagree; this is a warning against selecting a winner from one scalar metric.

The next required scientific step is to use Middlebury's supplied vertical-disparity GT and calibrated vertical search range, then report 2D EPE on all-valid and non-occluded masks. The current model remains a linear candidate scorer; a nonlinear Q6/sheaf/Fano/Majorana stereo head is still required for a meaningful neural-network claim.


## XVII-N8 — vertical-disparity source audit

Extended `MiddleburyCalibration` to parse optional `dyavg` and `dymax`. The source-data audit now reads each supplied `disp0GTy.pfm`, reports its PFM header and finite-GT quantiles, and records the calibration's vertical rectification statistics. The stereo adapter test now checks the optional calibration fields.

This is a source audit only: no 2D candidate model is claimed yet. The next implementation must use a calibration-bounded vertical candidate set independent of GT, use (d_y) only for candidate labels/evaluation, bilinearly sample at (y_R=y_L-d_y), and assert per-pixel GT coverage before training. If `dymax` is absent, the code must not infer a search range from validation/test GT; it must use a documented fixed bound or stop.


### XVII-N8 audit observations

The successful source audit (run [53052842072](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53052842072), artifact [18366051718](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53052842072/artifacts/18366051718)) found vertical GT in 12 of 15 scenes. The other three (ArtL, PlaytableP, Teddy) have no y-GT file and calibration `dyavg=dymax=0), i.e. the perfectly rectified case.

All three held-out test scenes have y-GT:
- Adirondack: `dymax=0.423`, observed GT range ([-0.423,0.111]).
- Shelves: `dymax=0.319`, observed range ([-0.319,0.215]).
- Vintage: `dymax=0.346`, observed range ([-0.277,0.343]).

The largest calibration bound in the 15-scene set is Pipes, `dymax=1.298` Q pixels. A vertical grid with 0.5-pixel spacing and a calibration-rounded bound of ±1.5 pixels would cover all supplied calibration ranges with at most seven vertical candidates. The sign of `disp0GTy` is being checked independently against non-occluded RGB correspondences before 2D training.


## XVII-N9 — 2D candidate experiment with sign controlled by validation

The RGB sign check is inconclusive: its preferred vertical sign varies across scenes and the SAD differences are small. It is not used to select the sign.

The next benchmark now builds a Cartesian candidate grid ((d,d_y)):
- horizontal (d) step 0.5 Q pixels, with right-image (x_R=x_L-d);
- vertical (d_y) step 0.5 Q pixels, with right-image (y_R=y_L-d_y);
- vertical search bounds rounded outward from each scene's calibration `dymax`;
- candidate labels require each coordinate to lie within half a grid step of GT;
- 32 sampled pixels per scene to bound memory while the candidate product is expanded.

Because the sign convention of the distributed `disp0GTy.pfm` is not reliably resolved by the RGB diagnostic, the workflow trains two complete five-way runs: (d_y^{GT}=+disp0GTy) and (d_y^{GT}=-disp0GTy). Choose the sign using validation only; test results are reported for the selected validation convention and the alternate remains a sensitivity check. No test-set choice of sign is permitted.

The official benchmark provides y-disparity GT for the training set and documents imperfect rectification; see [Middlebury Eval3](https://vision.middlebury.edu/stereo/submit3/) and [Scharstein et al., GCPR 2014](https://www.cs.middlebury.edu/~schar/papers/datasets-gcpr2014.pdf). The 2D run is pending CI.


## XVII-N10 — first 2D (horizontal + vertical) Q6 pilot

**CI PASS:** run [53053320393](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53053320393), artifact [q6-middlebury-2d-five-way-sign-hypotheses](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53053320393/artifacts/18366860172). Both vertical-GT sign hypotheses trained and evaluated; all sampled pixels have at least one positive 2D candidate.

The validation mean EPE averaged over the five feature families is:
- (d_y^{GT}=+disp0GTy): 24.3851
- (d_y^{GT}=-disp0GTy): 24.1978

The difference is only 0.1872 Q pixels, and individual feature families prefer different signs. The sign is therefore **not resolved**; this tiny validation difference is not a reliable convention proof.

| Vertical GT sign | Variant | Validation 2D EPE | Test 2D EPE | Test bad-1 | Test bad-3 |
|---|---|---:|---:|---:|---:|
| + | Isotropic | 26.0230 | 36.3339 | 100.00% | 96.88% |
| + | Anisotropic | 24.4462 | 35.3536 | 98.96% | 95.83% |
| + | Sheaf | 26.2934 | 36.2960 | 96.88% | 92.71% |
| + | Fano | 25.5954 | 34.2946 | 98.96% | 95.83% |
| + | Majorana | **19.5674** | **25.1122** | 98.96% | 95.83% |
| − | Isotropic | 28.2568 | 40.4234 | 100.00% | 100.00% |
| − | Anisotropic | 26.4715 | 37.7368 | 100.00% | 100.00% |
| − | Sheaf | 25.9271 | 32.7758 | 98.96% | 93.75% |
| − | Fano | 22.3225 | 31.2128 | 97.92% | 91.67% |
| − | Majorana | **18.0113** | **26.6184** | 97.92% | 94.79% |

For sign (+), classical RGB-SAD test EPE is 27.3436 (bad-1 97.92%, bad-3 93.75%). For sign (−), RGB-SAD is effectively identical at EPE 27.3436. The vertical component of EPE is below 0.6 px on average; horizontal error still dominates. Majorana has the lowest EPE among the learned variants for both signs, but its bad-pixel rates remain extremely high and do not consistently beat SAD.

Protocol: 9/3/3 scene-family split; 32 sampled pixels per scene; (d) and (d_y) candidate steps 0.5 Q pixels; calibration-bounded vertical range rounded outward from `dymax); right-image sampling uses bilinear interpolation at ((x-d,y-d_y)); training uses non-occluded pixels; test reports all-valid and non-occluded metrics.

**Verdict:** **NUMERIC 2D pilot, no useful stereo performance established.** Only 96 test pixels across three scenes, one seed, and a linear scorer. Both sign hypotheses remain sensitivity analyses; do not select a sign using test metrics. Next: stronger patch-based vertical-sign audit, larger sample and multi-seed study, then a nonlinear three-axis/two-view network.


### XVII-N11 — sign selection guard

Added `scripts/select_middlebury_vertical_sign.py`. It reads only `validation_scene_mean.epe` for the five model families from the two sign-hypothesis reports. It does not read or inspect test metrics. It selects a sign only if the validation mean-EPE margin is at least 0.5 Q pixels; otherwise it emits `INCONCLUSIVE`. The current pilot's 0.1872 margin would therefore remain inconclusive. The workflow uploads this selection record beside both 2D reports and the calibration audit.

## XVII-N13 — correction of the principal-point offset convention

A geometric audit of the rectified camera equations found that the previous N5/N6/N10/N12 implementations had incorrectly added doffs to the right-image sampling coordinate. For Adirondack this introduced an extra 53.271 Q-pixels of horizontal shift.

Middlebury defines doffs = cx1 - cx0 and converts PFM disparity to depth by
\[ Z=\frac{baseline\,f_x}{d+doffs}. \]
For rectified pinhole cameras,
\[ u_L=f_xX/Z+c_{x,0},\qquad u_R=f_x(X-B)/Z+c_{x,1}. \]
Subtracting gives
\[ d:=u_L-u_R=f_xB/Z-(c_{x,1}-c_{x,0})=f_xB/Z-doffs. \]
Therefore the PFM disparity itself is the image-coordinate difference:
\[ \boxed{u_R=u_L-d},\qquad \boxed{v_R=v_L-d_y}. \]
The offset doffs belongs only in the depth denominator d+doffs; it must not be added again to the correspondence shift.

### Code correction
- Added middlebury_right_coordinates, which maps (x_L,y_L,d,d_y) to (x_L-d,y_L-d_y) and deliberately has no doffs parameter.
- Added middlebury_depth_from_disparity, which uses baseline*fx/(d+doffs) and validates a positive denominator.
- Updated the 2D candidate grid, full 5x5 patch sampling margins, and right-image bilinear sampling to use d rather than d+doffs.
- Corrected the source-data audit and vertical-sign photometric audit; it now reports correspondence disparity d separately from depth disparity d+doffs.
- Added regression tests proving that changing doffs changes computed depth but never changes the right-image correspondence coordinate.

### Evidence boundary
All earlier training scores produced with the d+doffs image shift are invalid for stereo-accuracy claims. The patch-aware run with matched pixel counts also used the incorrect shift and is superseded. The corrected pipeline must be rerun from official Eval3 data; no Majorana advantage is currently established. The vertical-sign selector remains validation-only and must compare identical sample counts and candidate grids.

No merge requested.
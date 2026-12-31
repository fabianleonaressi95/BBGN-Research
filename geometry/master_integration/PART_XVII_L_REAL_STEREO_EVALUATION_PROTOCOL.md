# Part XVII-L — Real binocular stereo evaluation: dataset and protocol

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Status:** dataset pipeline implemented; real-data model comparison **PENDING DATA RUN**.

## Dataset

Use the public **Middlebury Stereo Evaluation v3** training bundle at quarter resolution as the first controlled real-image test. The official page provides 15 labelled training stereo pairs and 15 test pairs without publicly provided ground truth. Quarter-resolution input and GT archives are much smaller than full resolution.

- Official Eval3 downloads and evaluation: https://vision.middlebury.edu/stereo/submit3/
- Dataset description and permission to use/publish images and disparity maps: https://vision.middlebury.edu/stereo/data/
- 2014 scene acquisition and file layout: https://vision.middlebury.edu/stereo/data/scenes2014/

The dataset page requests citation of the appropriate source paper(s). Add the exact bibliographic entry for the selected 2014 subset before publication.

## Preparation and audit

```bash
python scripts/prepare_middlebury_eval3.py --root data/middlebury_eval3
python scripts/audit_middlebury_eval3.py --root data/middlebury_eval3
```

The loader expects scene folders containing `im0.png`, `im1.png`, and `disp0GT.pfm` (it also accepts `disp0.pfm`). It optionally uses `mask0nocc.png`, `mask0.png`, or `disp0-n.png`. PFM parsing handles endian sign, scale magnitude, and bottom-to-top row order.

No dataset images or labels are committed to Git. The preparation script downloads only the official quarter-resolution data and left-view ground-truth archives.

## Leakage-safe split

The 15 labelled training scenes are split **by scene**, not by pixel, crop, patch, or disparity candidate. The default seed is `20261231`; fractions are 60% train, 20% validation, 20% held-out test (9/3/3 for 15 scenes). All crops from a scene inherit that scene's split. The official hidden-GT test set is not used for model selection.

The 3-scene held-out subset is an internal evaluation, not an official benchmark submission. Because the labelled set is small, report per-scene metrics and uncertainty; pixels are not independent experimental replicates.

## Required model comparison

1. isotropic graph baseline on identical Q6 state features;
2. six-direction anisotropic Q6 metric message passing;
3. rank-two binocular cellular-sheaf diffusion / sheaf-MPNN;
4. Q6 metric + Fano incidence message passing.

All methods must share scene-level splits and valid-pixel masks; image resolution, disparity range, patch/crop policy; train-only fitting of restrictions, normalization, thresholds and readouts; identical optimization budgets, early-stopping rule and random seeds. Report per-scene EPE, bad-1px and bad-3px rates, plus the benchmark bad-pixel criterion where applicable. Separate occluded/non-occluded regions when masks are available.

## Geometry-to-image interface still open

The Q6 convention is (q=v+8\varphi), with (v,\varphi\in\mathbb F_2^3), three axes per view, and Fano incidence (\varphi(v)=0). The image adapter must state exactly how continuous left/right observations and local tangent-frame directions populate the three coordinates in each view. It must not silently binarize away angular/disparity information or assume the two image views are automatically the algebraic dual (V,V^*).

Before model comparison, implement and test this adapter and define the target/prediction head. A dataset loader is not evidence that the Q6 architecture improves stereo matching.

## Evidence labels

- **EXACT/IMPLEMENTED:** PFM parser, scene discovery, deterministic scene-level split, disjointness checks.
- **PENDING DATA RUN:** downloading and auditing the Middlebury bundle.
- **OPEN:** image-to-Q6 feature adapter; matched-parameter model training; real-data EPE/bad-pixel results; confidence intervals; external test submission.
- No performance claim is made in this dossier.

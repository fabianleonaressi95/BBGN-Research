# Part XVII-N — First matched Q6/Middlebury training experiment

**Status:** implementation committed; GitHub Actions training run pending completion. No accuracy result is asserted in this dossier.

## Scope

The first executable benchmark is a controlled candidate-reranking experiment on the labelled Middlebury Eval3 quarter-resolution scenes. It is intentionally horizontal-only in this stage: candidate vertical displacement is fixed to zero. The optional vertical ground-truth archive is not imputed or silently treated as zero-valued truth.

The candidate disparity grid is derived from each scene's calibration (ndisp, bounded by image width), with a fixed two-pixel step. It is created independently of ground truth. Ground truth is used only to label candidate matches and score the selected disparity. A deterministic seed and scene-family split are shared by all four models.

## Four matched feature families

All models use the same 17 continuous binocular descriptor channels, the same sampled pixels and candidate disparities, the same training/validation/internal-test scenes, and the same StandardScaler + SGDClassifier(log_loss) budget (alpha=1e-4, max_iter=1200, fixed seed).

1. **Isotropic:** continuous descriptor only.
2. **Six-direction anisotropic Q6:** descriptor plus six typed one-bit-neighbour posterior-difference summaries.
3. **Rank-two flat Q6 sheaf feature ablation:** descriptor plus six direction-resolved edge-energy summaries of the two-channel state cochain (P(q), d_x P(q)/d_max). This is a fixed flat-connection edge-energy feature, not yet a learned-connection Sheaf-MPNN.
4. **Soft Fano:** descriptor plus the 14 expected Fano evaluation coordinates computed from the full 64-state posterior. The posterior is not hardened.

The candidate scorer is deliberately the same linear logistic model for each family. This controls optimizer capacity in the first experiment; it is not the final nonlinear/deep-network comparison.

## Metrics

For each held-out scene, winner-takes-all candidate selection reports:
- EPE (horizontal pixels);
- bad-1px fraction;
- bad-3px fraction.

The JSON artifact includes per-scene validation and internal-test values plus unweighted scene means. Scenes, not pixels, are the units for aggregate comparison.

## Reproduction

```bash
python scripts/prepare_middlebury_eval3.py --root data/middlebury_eval3
python scripts/train_q6_middlebury_candidate_benchmark.py \
  --root data/middlebury_eval3 --seed 20261231 \
  --pixels-per-scene 96 --candidate-step 2 \
  --output reports/q6_middlebury_training.json
```

GitHub Actions workflow: .github/workflows/q6-middlebury-training.yml.

## Evidence boundary and next steps

- **IMPLEMENTED:** matched candidate-generation/training/evaluation harness; GT-independent candidate grid; family-disjoint split; four feature ablations; per-scene metrics.
- **PENDING CI:** official-data download, completed training, uploaded JSON artifact and code/runtime validation.
- **NOT CLAIMED:** any model wins or improves stereo accuracy before the artifact is inspected.
- **NEXT:** add vertical disparity using the available disp0GTy.pfm scenes and score 2D EPE; replace the fixed flat sheaf energy with train-only learned rank-two restrictions; then run a nonlinear neural model comparison under the same split and candidate protocol.

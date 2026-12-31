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


## Majorana/T386.9 matched ablation (added 2026-12-31)

The benchmark now includes a fifth **Majorana-local-torsion** candidate scorer. It constructs the exact local exterior-fibre operator
\[
K_T=\varepsilon(e_{012}-e_{345})+\varepsilon(e_{012}-e_{345})^*
\]
on \(\Lambda^*(\mathbb R^6)\), with the same signed exterior block exchange used by the repository certificate. The exact numerical invariants are checked at runtime: self-adjointness, rank 28, \(\mathrm{Tr}(K_T^2)=32\), exchange involution and exchange-oddness.

**Basis convention is explicit:** the stereo posterior uses interleaved Q6 bits \((X_L,X_R,Y_L,Y_R,Z_L,Z_R)\); the exterior certificate uses blocked \((X_L,Y_L,Z_L\mid X_R,Y_R,Z_R)\). The implementation performs the exact 64-state permutation before applying \(K_T\). The Majorana feature vector contains all 64 components of \(K_Tp\) and norms of the exchange-even, exchange-odd and torsion-response components.

This is an **ablation of the certified local Majorana/torsion fibre operator**, not a claim that the full global BBGN Dirac/Majorana dynamics or a learned Majorana network has been trained. The antipodal Q6 intertwiner and the local exterior exchange are kept conceptually distinct. All five models share the same candidate set, scene-family split, sampled pixels and linear logistic training budget.

The initial CI failure was a real unresolved key mismatch: the isotropic feature is stored under `base`, not `isotropic`. The training loop now maps that label explicitly to `base`.

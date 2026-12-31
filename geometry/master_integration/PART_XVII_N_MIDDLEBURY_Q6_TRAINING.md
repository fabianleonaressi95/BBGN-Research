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

# Q6-NN-FANO-03 — Controlled synthetic finite-graph benchmark

**Status:** empirical **NUMERIC_SYNTHETIC_ONLY**. This is a discrete Q6 sanity benchmark, not the continuous NN-BB-03 task and not a real-image or binocular-stereo result.

## Protocol

- Base graph: all 64 Q6 states and six labelled coordinate edges.
- Each target is a random degree-at-most-two Walsh field on Q6 multiplied by an independent Gaussian vector in the fourteen-dimensional paired Fano fibre.
- Observations receive independent Gaussian noise with standard deviation 0.30.
- Per seed: 384 training sections and 128 independently generated test sections.
- All learned models use the same training/test sections, full-batch Adam, 120 epochs, learning rate 0.03, and weight decay 0.0001.
- Seeds: 11, 23, 37, 41, 59.
- Baselines: training-set constant predictor; identity/no-denoising; one-parameter isotropic six-direction smoother; six-parameter anisotropic direction smoother; six-parameter Fano transport block.

The isotropic model has one trainable parameter. The anisotropic model has six. The Fano transport block has six (four Fano orbit weights, one shared bias, one transport-strength scalar).

## Observed result

Five-seed reference run:

| Model | Mean test RMSE | Sample SD | Parameters |
|---|---:|---:|---:|
| Training-mean constant | 0.2638 | 0.0026 | 0 |
| Identity | 0.3001 | 0.0006 | 0 |
| Isotropic smoother | 0.1637 | 0.0010 | 1 |
| Anisotropic smoother | 0.1637 | 0.0010 | 6 |
| Fano transport | 0.1637 | 0.0010 | 6 |

The Fano transport block performs essentially at parity with the simpler isotropic smoother on this deliberately isotropic synthetic task. It does **not** demonstrate a predictive advantage; the extra Fano parameters do not improve the measured RMSE here. The anisotropic model also does not improve over isotropic smoothing.

## Interpretation and next valid experiment

- The result is a useful negative/neutral control: the finite-difference transport implementation learns a stable denoising map and does not beat the scalar isotropic smoother.
- The exact (S_3\times C_2) intertwining certificate is a structural property, not an accuracy claim.
- This synthetic benchmark must not be presented as evidence of improvement on continuous patch generalization or stereo correspondence.
- The next empirical target is the separately prepared Middlebury scene-level protocol. It requires a principled continuous image-to-Q6 adapter and matched model training; that bridge remains OPEN.

## Reproduction

```bash
pip install torch
python -m scripts.benchmarks.q6_fano_transport_synthetic
```

# DQI Kaggle build kit

This directory contains a reproducible port of the public DQI v4 decoder generator from
[MaricelPS/verifiable-quantum-compilation](https://github.com/MaricelPS/verifiable-quantum-compilation),
pinned at commit `23cbf3b0ce340474866a2cd66faa0ca5ec6c8639`.

It is a real circuit generator, not the parity-liveness toy model:
- `decoder.py` builds the full 70-syndrome / 4095-position Reed–Solomon DQI decoder as a kickmix `.kmb` circuit.
- `tower.py` supplies the field arithmetic, basis maps and measurement-based uncomputation emitters.
- `gf4_mul.py` supplies the 42-AND GF(2^12) multiplier.
- `bounds_k20.json` supplies the published packed-register schedule.
- `kaggle_notebook_v4.ipynb` builds, verifies and packages the DQI circuit inside Kaggle.

## What must be supplied by Kaggle

The competition data are intentionally not copied into this repository. The notebook expects the official competition input mounted under `/kaggle/input`, containing:
- `kickmix/`
- `verifiers/dqi/verify_submission_dqi.py`
- a prior `submission.zip` to preserve the other benchmark artifacts.

This is not a request for the user to build these dependencies. Kaggle supplies them when the competition dataset is attached to the notebook. The notebook discovers their mounted paths automatically.

## Run

1. Open `kaggle_notebook_v4.ipynb` as a Kaggle notebook.
2. Attach the competition dataset and the previous complete submission output (the latter contains the current `submission.zip`).
3. Select CPU / no accelerator.
4. Run all cells. The notebook writes the sources, builds `dqi.kmb`, runs the official DQI verifier, requires `status == PASS`, then creates a replacement `submission.zip` preserving the other benchmark files.
5. Submit that output zip to the competition.

The notebook checks the circuit hash against the public upstream v4 reference hash. A mismatch is surfaced, not silently treated as success.

## Evidence and limits

The upstream author's public README reports v4 at 1,811 qubits, 966,684 Toffolis per shot, 5 failures in 102,400 shots on its default verification seed, and score (3.846\times10^{12}) (6.35x over the DQI reference). These are **upstream-reported** results, not a fresh verification by this repository.

The Kaggle DQI loss is (R(\epsilon_+)Q^2T); CNOT count is not directly present in the score. The parity scheduler in the parent dossier is not substituted into this decoder: it has not been integrated into the full circuit and cannot be called a score improvement.

The public competition frontier has since moved substantially beyond the v4 baseline. This kit is a reproducible working baseline and the starting point for the next optimization loop, not a claim of leaderboard competitiveness.

## License and attribution

The copied DQI source files and notebook are from the upstream repository at the pinned commit above. Preserve the upstream license and attribution when redistributing or modifying them. This repository's additions do not claim authorship of the upstream v4 decoder.

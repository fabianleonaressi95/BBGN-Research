# Experimental 892-qubit candidate with exact pole carry tests

## Motivation

The existing 892-qubit candidate reduces the qubit count relative to the robust 893-qubit baseline, but its documented implementation uses partial marker tests (`POLE_BITS`) and has a reported two-shot failure on a Kaggle draw. This experiment isolates that approximation as a risk factor.

## Single controlled change

This variant retains the existing 892-qubit transformation, P6 measured-bit handling, carry start at group 9, skipped group-7/8 pole branches, and zero-flag folds 18–20. It changes only the carry predicate from partial marker bits to the full 24-bit marker:

- Existing approximate setting: `POLE_BITS = {10: 12, 11: 12, 12: 16, 13: 20, 14: 22}`
- Experimental exact setting: `POLE_BITS = {}`, so `pole_bits()` uses its default of all 24 marker bits.

The aim is to remove false positives caused by partial marker inspection while retaining the 892-qubit schedule. This is a hypothesis, not a proven correction: the full official verifier must decide.

## Build

Supply Kaggle's mounted competition data and the pinned public `qcc-reproducible-circuit-assets` dataset, then run:

```bash
QCC_DATA=/kaggle/input/competitions/google-verifiable-quantum-circuit-compilation \
QCC_ASSETS=/kaggle/input/<qcc-assets-folder> \
bash kaggle/dqi/frontier892-exact/build.sh /kaggle/working/hybrid6-guard892-exact-build
```

The build script verifies the upstream bundle and builder SHA256 values. Unlike the published 892 build script, it does not assert the old output circuit hash because this is a distinct experimental circuit. It prints the actual output SHA256.

## Official verification

First test the empty salt, then `s1` and `s2` using the official verifier:

```bash
QCC_DATA=/kaggle/input/competitions/google-verifiable-quantum-circuit-compilation \
bash kaggle/dqi/frontier892-exact/verify.sh \
  /kaggle/working/hybrid6-guard892-exact-build/dqi.kmb \
  /kaggle/working/guard892-exact '' s1 s2
```

Each salt is saved to a separate JSON file. Do not claim PASS unless every run reports `status=PASS`, zero value errors and zero phase errors. Keep the 893-qubit multi-salt PASS as the fallback baseline.

## Status

**EXPERIMENT DEFINED — NOT BUILT OR VERIFIED YET.** No score, qubit count, Toffoli count, or correctness claim is made for this variant until Kaggle supplies the build receipt and official verifier reports.

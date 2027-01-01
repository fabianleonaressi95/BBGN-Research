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

## Kaggle build receipt

The exact-pole variant was built successfully in Kaggle.

- Circuit SHA256: `4b665d08ed9d1ec720a956652a460e4caa6dea5d5ff7cecac02c6e08149b5e60`
- Circuit bytes: `575830405`
- Actual qubits: `892`
- Static Toffoli: `482379`
- Operations: `63172710`
- Bundle SHA256: `a7f22360aa7d1f5137b8cd2c6525e7eb05f826a031fcd751ce56f388aee5fafe`
- Builder script SHA256: `321b688d9e788524f7b2458e0ebe89fabc50e6968467c9aaf56348c6a1d2bc9c`

## Official Kaggle verifier results

All three official verifier invocations returned `status=PASS`, each with 102,400 verified shots. However, the `s1` invocation reported **one value error**, so this candidate does **not** meet the project's stricter acceptance condition of zero value errors and zero phase errors on every salt.

| Salt | Status | Score | Verified shots | Value errors | Phase errors |
|---|---:|---:|---:|---:|---:|
| empty | PASS | 385813036119.28186 | 102400 | 0 | 0 |
| `s1` | PASS | 387584847351.15784 | 102400 | **1** | 0 |
| `s2` | PASS | 385813001991.3777 | 102400 | 0 | 0 |

Resource metrics were stable across the three runs: mean Toffoli approximately 407043.1, maximum Toffoli 482379, reaction depth 68556, and 892 qubits. The empty-salt and `s2` runs had zero observed errors; `s1` did not.

## Status

**EXACT BUILD CONFIRMED; ROBUST MULTI-SALT ACCEPTANCE NOT MET.** The 892-qubit variant improves resource counts against the 893-qubit baseline, but the single observed `s1` value error blocks promotion. Keep the 893-qubit candidate as the accepted fallback. Next investigation: isolate and reproduce the failing `s1` shot, inspect the verifier's per-shot failure diagnostics, and determine whether the error is deterministic or sampling-dependent. Do not describe the exact-pole predicate as a proven fix.

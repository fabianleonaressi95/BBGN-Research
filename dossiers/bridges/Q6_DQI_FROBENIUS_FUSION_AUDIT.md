# Q6–DQI: Frobenius-linear-map fusion audit

## Purpose

Test whether the 12-bit conversion from the public nested-tower coordinate system to Q6 coordinates can be fused with an adjacent Frobenius operation. The specific operation audited is (F^3:x\mapsto x^{2^3}=x^8) in (GF(2^{12})).

## Coordinate conventions

- Field polynomial: (p(x)=x^{12}+x^6+x^4+x+1), encoded as `0x1053).
- (alpha=x), and (eta=alpha^{65}), the order-63 generator of the unique (GF(64)) subfield (in this polynomial basis, `0x18c`; its six-bit relative trace coefficient below is `0x36`).
- Q6 coordinates use the ordered basis (1,\beta,\ldots,\beta^5,\alpha,\alpha\beta,\ldots,\alpha\beta^5).
- The external-tower-to-Q6 conversion matrix (M) is represented by its 12 columns in `scripts/audits/q6_dqi_frobenius_fusion_audit.py`.

The audit script now explicitly checks `beta == 0x18c`, its order 63, and its minimal polynomial `X^6+X^5+1`. The value `0x36` is **not** the packed polynomial-field element `beta`; it is the relative trace coefficient `T` in the quadratic-tower representation.\n\n## Composition

The sequential implementation applies (M), then (F^3). The fused implementation applies the single linear map (F^3M). Since both maps are linear over (GF(2)), their composition is another 12-by-12 binary matrix.

Fusion is semantically valid only when the conversion and Frobenius layers are adjacent and no nonlinear operation, measurement, control dependency, or externally observable register boundary requires the intermediate converted value.

## Preliminary synthesis comparison

Using the stated Gauss–Jordan row-operation heuristic, with each row XOR charged as one CNOT and each row swap charged as three CNOTs:

| Map | CNOT-equivalent estimate |
|---|---:|
| (M) | 52 |
| (F^3) | 46 |
| Separate (M), then (F^3) | 98 |
| Fused (F^3M) | 55 |
| Difference | **43** |

This is a heuristic synthesis count, not a minimum-CNOT proof and not a transpiled or hardware-measured circuit result.

## Reproducible exact checks

Run:

```bash
python3 scripts/audits/q6_dqi_frobenius_fusion_audit.py
```

The standard-library-only script:

1. Constructs the Q6 basis in (GF(2^{12})) and its inverse.
2. Derives the Frobenius map from field arithmetic rather than hard-coding its matrix.
3. Composes (F^3M).
4. Exhaustively checks all 4096 inputs against sequential application.
5. Checks the field-semantic identity (F^3(x)=x^8) on all 4096 Q6-coordinate inputs.
6. Checks the conversion map's inverse on all 4096 inputs.
7. Recomputes the Gauss–Jordan counts and asserts the reported 52 / 46 / 55 / 43 figures.

## Evidence status

- **EXACT_CERTIFICATE (script-defined check):** the script is designed to exhaustively verify the composition and field semantics over all 4096 inputs when run.
- **NUMERIC (heuristic):** the reported CNOT-equivalent costs use one deterministic Gauss–Jordan elimination schedule and SWAP=3 CNOT.
- **OPEN:** execution of this new script in CI or a trusted local environment; confirmation that the relevant DQI layers are adjacent; synthesis with the target quantum compiler; compiled CNOT/Toffoli/T-depth/ancilla and peak-live-qubit comparison.
- **NOT CLAIMED:** a compiled-circuit PASS, global CNOT optimality, physical-qubit reduction, QEC improvement, or end-to-end DQI/Kaggle score improvement.

The 43-count difference is a local linear-layer opportunity. It becomes an end-to-end DQI saving only if the real circuit contains these adjacent layers in the same coordinate convention and the compiler does not already perform the fusion.

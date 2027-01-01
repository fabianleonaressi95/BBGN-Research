# Q6–DQI MUL_KK_K basis-folding ablation

**Parent:** PR #77, branch `research/q6-dqi-gf64-tower-audit`  
**Pinned upstream:** `MaricelPS/verifiable-quantum-compilation`, commit `23cbf3b0ce340474866a2cd66faa0ca5ec6c8639`.

## 1. Source-level opportunity

The pinned decoder defines:
```python
MUL_TK_K = precompose(MUL_TERMS, ymap=TINV_MAT, outmap=T_MAT)
MUL_KT_K = precompose(MUL_TERMS, xmap=TINV_MAT, outmap=T_MAT)
```
In the forward recurrence it transforms scratch register `c` into tower coordinates, applies `MUL_TK_K(c, A[i], A[j])), then transforms `c` back. The reverse recurrence repeats the same basis-wrapper pattern in reverse loop order.

The candidate keeps `c` in kickmix coordinates and folds both input basis changes into the bilinear forms:
```python
MUL_KK_K = precompose(
    MUL_TERMS, xmap=TINV_MAT, ymap=TINV_MAT, outmap=T_MAT
)
```
The intended map is
[
(x_K,y_K)longmapsto Tigl(B(T^{-1}x_K,T^{-1}y_K)igr),
]
which is the same kickmix-field product as the existing mixed-basis form, but without converting `c` before and after each recurrence sweep.

## 2. What the audit reproduces

`scripts/audits/q6_dqi_mul_kk_k_ablation.py` is standard-library-only and reconstructs the pinned public GF(4^6)-CRT multiplier's 42 bilinear AND terms, using the same functional construction, GF(4) Karatsuba forms, and output-vector solve.

It constructs:
- `MUL_TK_K`: tower × kickmix → kickmix (the current decoder form);
- `MUL_KK_K`: kickmix × kickmix → kickmix (the proposed form).

The audit checks:
- all 144 pairs of binary basis vectors for both bilinear maps;
- 4096 deterministic random pairs for both maps;
- the exact CNOT count of the upstream `_prep` / `_unprep` form-preparation schedule;
- output fanout CNOTs in `emit_bilinear`;
- the explicit `_to_tower` / `_from_tower` CNOT wrappers, using the pinned `_cnot_program` algorithm.

The comparison models a forward recurrence sweep and its reverse recurrence sweep. Both call `emit_bilinear`; the measurement-uncompute routine used internally by `TowerInverse` is not substituted for the decoder's reverse recurrence.

## 3. Evidence boundary

- **EXACT_CERTIFICATE (pending corrected CI):** bilinear equality is checked on a basis-pair certificate (144 pairs) plus 4096 seeded input pairs. Because the maps are bilinear over GF(2), the basis-pair check alone certifies equality if it passes.
- **NUMERIC (emitter-level):** CNOT totals count the exact upstream source's form preparation, unpreparation, output fanout, and basis-wrapper CNOT operations.
- **NOT CLAIMED:** target-backend compiled circuit, depth, measurement schedule, phase-correction equivalence, physical qubit/ancilla peak, end-to-end decoder score, or reduction in actual Kaggle resources.

## 4. Upstream source locations

- [Decoder: basis maps and multiplication variants](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/decoder.py)
- [Decoder: forward and reverse recurrence sweeps](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/decoder.py)
- [Tower bilinear emitters and precompose](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/tower.py)
- [GF(4^6)-CRT 42-AND terms](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/gf4_mul.py)

## 5. Measured emitter-level result (CI #331 PASS)

The corrected audit passed in GitHub Actions run #331, commit `9c191d0d75b8e4dc156eb29e41db57c74982c0ac`.

| Quantity | Public mixed-basis | Folded all-kickmix |
|---|---:|---:|
| Nonlinear AND/Toffoli terms | 42 | 42 |
| Emitter CNOTs per recurrence sweep | 974 | 1086 |
| Explicit basis-wrapper CNOTs per sweep | 122 | 0 |
| Forward + reverse recurrence total | 2192 | 2172 |

Thus:
- the folded bilinear form costs **112 more** emitter CNOTs per sweep;
- it removes **122 wrapper CNOTs** per sweep;
- over forward and reverse sweeps, the net difference is **20 fewer emitter-level CNOTs** (2192 → 2172).

The script also passed all 144 binary basis-pair identities and 4096 seeded input-pair checks for both forms. The focused test suite passed: 42 tests and 72 subtests.

## 6. Evidence boundary

This is a small, source-level CNOT-count reduction under the exact upstream emitter schedule, not a compiled backend result. It does not yet establish depth reduction, ancilla or peak-qubit reduction, phase-verifier equivalence, or a DQI benchmark score improvement. The first audit attempt exposed a mixed-basis operand convention error; the corrected assertion passed in run #331.

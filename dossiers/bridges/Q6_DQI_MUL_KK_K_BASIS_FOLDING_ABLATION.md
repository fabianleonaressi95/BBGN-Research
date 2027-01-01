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

## 3. Why the first apparent saving does not survive the real schedule

The first audit compared one bilinear multiplication plus one wrapper pair in each direction and reported 20 fewer emitter-level CNOTs. That was not the actual decoder schedule: in `decoder.py`, each `_to_tower` / `_from_tower` pair surrounds an entire loop containing many multiplications, not one multiplication.

The pinned `dqi/bounds_k20.json` gives:
- Phase 1: `sum(R) = 3710` bilinear products per direction.
- Phase 2: `sum(M2) = 1260 bilinear products per direction.
- Changed products (`MUL_TK_K`): 4,970 per direction, 9,940 across forward and reverse recurrences.
- In addition, each of the 70 steps in each direction and each phase performs one unchanged `MUL_KT_K`: 280 such products total. These are present in both variants and must be included in any complete emitter subtotal.
- There are 70 forward and 70 reverse steps in each phase, hence 280 wrapper pairs total.

Using the source-emitter costs from the audit:
- public `MUL_TK_K`: 974 CNOT per bilinear product;
- folded `MUL_KK_K`: 1,086 CNOT per bilinear product;
- one `_to_tower` + `_from_tower` pair: 122 CNOT.

The corrected changed-subtotal is therefore:
[
C_{public}=9940\cdot974+280\cdot122=9,715,720,
]
[
C_{folded}=9940\cdot1086=10,794,840.
]

**The folded candidate is worse by 1,079,120 emitter-level CNOTs** under the actual pinned recurrence multiplicities. It removes wrappers, but pays the 112-CNOT penalty 9,940 times to save only 280 wrapper pairs. The candidate should not replace the public mixed-basis implementation.

This corrects and supersedes the earlier one-product-per-sweep comparison (2,192 versus 2,172). That comparison was algebraically valid but did not model the multiplicity of the loops in the submitted decoder.

## 4. Backend compilation boundary

The pinned upstream repository explicitly does not redistribute the competition data. Its `dqi/_paths.py` requires `COMP_DIR` containing the organizer-provided `kickmix/` and `verifiers/` directories; its README instructs users to obtain these from the competition page. Those assets are not present in this repository/CI environment. Consequently, the official kickmix circuit builder, phase verifier, and full DQI submission cannot be run here.

The source-level emitter count is enough to reject this candidate on the published schedule; no backend claim is needed. A true compiled ablation remains possible only in an environment supplied with the official competition assets.

## 5. Upstream source locations

- [Decoder: basis maps and multiplication variants](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/decoder.py)
- [Decoder: forward and reverse recurrence sweeps](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/decoder.py)
- [Tower bilinear emitters and precompose](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/tower.py)
- [GF(4^6)-CRT 42-AND terms](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/gf4_mul.py)

## 6. Bilinear identity verification (CI #331 PASS)

The algebraic audit passed in GitHub Actions run #331, commit `9c191d0d75b8e4dc156eb29e41db57c74982c0ac`:
- 144 binary basis-pair identities for both bilinear maps;
- 4096 deterministic seeded input-pair checks for both maps;
- 42 tests and 72 subtests in the focused suite.

The expanded recurrence-multiplicity audit is in the focused CI workflow. The follow-up script now explicitly includes the unchanged 280 `MUL_KT_K` operations in both displayed totals, rather than presenting the changed subtotal as the whole multiplication schedule. Its corrected result must be taken from a CI run after this commit, not retroactively attributed to run #331.

## 7. Evidence boundary

- **EXACT_CERTIFICATE:** both bilinear maps agree on all 144 binary basis pairs; bilinearity extends this to all inputs.
- **NUMERIC / SOURCE-LEVEL:** the corrected pinned-schedule count estimates 9,715,720 CNOT for the public form and 10,794,840 for the folded candidate, so the candidate loses by 1,079,120.
- **OPEN:** official kickmix backend compilation and phase-verifier execution, because organizer competition assets are not available in this repository/CI environment.
- No depth, physical-qubit, ancilla, QEC, or DQI score improvement is claimed.

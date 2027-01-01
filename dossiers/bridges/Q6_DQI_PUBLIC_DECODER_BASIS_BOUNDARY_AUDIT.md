# Q6–DQI: public decoder basis-boundary audit

**Parent:** PR #77, branch `research/q6-dqi-gf64-tower-audit`  
**External source pin:** `MaricelPS/verifiable-quantum-compilation`, commit `23cbf3b0ce340474866a2cd66faa0ca5ec6c8639`  
**Scope:** inspect the submitted DQI v4 source for the actual placement of basis conversions and Frobenius operations. This is a source-level audit, not a compiled-circuit benchmark.

## 1. Pinned public implementation

The pinned public tree contains:

- `dqi/decoder.py`, blob `41310da40f7afbde4ac802673edab980701f5897`
- `dqi/tower.py`, blob `024f32ceec5e227eb6623843d56a6342c200549a`
- `dqi/gf4_mul.py`, blob `dec648e2425ba42598a14fd782a2f088175be573`

The decoder defines:

- `T_MAT, TINV_MAT = tower.basis_matrices()`
- `TO_TOWER = _cnot_program(TINV_MAT)`
- `FROM_TOWER = _invert_program(TO_TOWER)`
- `MUL_TK_K = precompose(MUL_TERMS, ymap=TINV_MAT, outmap=T_MAT)`

The public tower code explicitly documents that (T) maps tower coordinates to kickmix's polynomial-field coordinates. Thus the existing exact tower-to-Q6 matrix (M) and public (T) can be composed to derive a direct Q6-to-kickmix matrix.

## 2. Frobenius-fusion applicability: negative source finding

The v4 decoder does **not** apply a standalone (F^3:x\mapsto x^8) immediately after the Q6/tower conversion (M). In the relevant phase-1 and phase-2 sweeps, the code pattern is:

1. convert the scratch register (c) to tower coordinates with `_to_tower`;
2. apply one or more bilinear multiplication terms `MUL_TK_K`;
3. convert (c) back with `_from_tower`.

The reverse passes use the corresponding reversed multiplication sweeps. Forney uses field multiplication by constants and tower inversion. The source does not expose a matching adjacent (M)-then-(F^3) layer.

**Decision:** the previously measured 43 CNOT-equivalent difference for (F^3M) remains an exact local matrix-composition result, but it is **not an identified saving in this public DQI v4 circuit**. Do not claim it as an end-to-end DQI improvement.

## 3. Exact direct Q6-to-kickmix basis map

CI run #315 passed the audit script. It reconstructs the public nested tower (GF(((2^3)^2)^2)), including its deterministic basis matrix (T), from the public `tower.py` construction and the polynomial-field convention (P=0x1053).

It then checks that the independently reconstructed tower-to-Q6 map equals the existing exact matrix (M). The direct map is
[
C_{Q6\to K}=T M^{-1}.
]
It is also exactly the ordered Q6 basis matrix in the polynomial field.

The standard-library audit exhaustively checks all 4096 coordinate inputs. CI run #315 passed; it reports these Gauss–Jordan baselines (row XOR = 1 CNOT; SWAP = 3 CNOT):

| Map | CNOT-equivalent | Row XOR | SWAP |
|---|---:|---:|---:|
| Public tower → kickmix, (T) | 70 | 52 | 6 |
| Public tower → Q6, (M) | 52 | 40 | 4 |
| Q6 → public tower, (M^{-1}) | 54 | 48 | 2 |
| Direct Q6 → kickmix, (C) | 67 | 46 | 7 |
| Q6 → tower → kickmix, sequential | 124 | — | — |

The direct composition saves 57 heuristic CNOT-equivalent operations relative to that *hypothetical two-step coordinate route*. It is not a saving against the submitted decoder, which does not currently convert its registers through Q6.

## 4. Next concrete circuit experiment

The public source offers a more relevant candidate than (F^3)-fusion. In `tower.precompose`, input maps are folded into each bilinear term's linear forms. The existing `MUL_TK_K` uses:

[
(x_{tower},y_{kickmix})\mapsto z_{kickmix}.
]

A candidate variant can keep (c) in kickmix coordinates and precompose **both** input maps with (T^{-1}):

[
mathrm{MUL}_{KK\to K}
=\mathrm{precompose}(\mathrm{MUL\_TERMS},
xmap=T^{-1},ymap=T^{-1},outmap=T).
]

This is algebraically the same multiplication map as first applying `_to_tower(c)` and then using `MUL_TK_K`; it would permit removing the surrounding `_to_tower(c)` / `_from_tower(c)` pair for that sweep. But it may increase the parity-preparation CNOT cost inside every bilinear term. Therefore the next experiment must compile both versions with the pinned kickmix toolchain and compare total CNOTs, Toffolis, depth, peak live qubits, clean ancillas, and exact phase/value semantics. **No saving is claimed until that compiled ablation passes.**

## 5. Evidence labels

- **EXACT_CERTIFICATE (CI run #315):** reconstructed public tower matrix matches the stored tower-to-Q6 map; direct and sequential coordinate maps agree on all 4096 inputs.
- **NUMERIC:** the displayed basis-change costs are one Gauss–Jordan heuristic with SWAP=3 CNOT.
- **NEGATIVE SOURCE FINDING:** no standalone (M\to F^3) adjacency was identified in the pinned v4 decoder.
- **CONDITIONAL:** folding (T^{-1}) into both bilinear input forms is algebraically equivalent, provided the same output basis and register conventions are retained.
- **OPEN:** compile the candidate with the official kickmix toolchain; verify clean ancillas/no stray phase; measure total resources in the official verifier.

## Sources

- [Pinned DQI v4 decoder](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/decoder.py)
- [Pinned tower arithmetic and basis maps](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/tower.py)
- [Pinned 42-AND GF(4^6) multiplier](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/gf4_mul.py)
- [External DQI v4 README](https://github.com/MaricelPS/verifiable-quantum-compilation/blob/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639/dqi/README.md)

# Q6–DQI 12-bit linear-map CNOT synthesis search

**Parent:** PR #77, branch `research/q6-dqi-gf64-tower-audit`  
**Status:** deterministic heuristic search; not a compiled DQI circuit.

## Experiment

The exact tower-to-Q6 matrix from `Q6_DQI_EXTERNAL_TOWER_BASIS_MAP.md` is synthesized as a reversible 12-bit linear map. The baseline uses Gauss–Jordan elimination in the natural input-wire order. A second pass tests 50,000 seeded input-wire permutations.

Accounting is deliberately conservative and uniform:

- each row XOR is one CNOT;
- each row SWAP costs three CNOTs;
- each input-wire transposition also costs three CNOTs;
- no wire permutation is treated as free;
- every candidate is checked by exact binary-matrix factorization.

The search uses Python's standard-library PRNG with seed `20270101`. It is reproducible and is not an exhaustive search over all CNOT circuits.

## Result

- Natural-order Gaussian baseline: **52 CNOT** (40 row XOR + 4 row SWAP).
- Seeded 50,000-permutation search: **52 CNOT best overall**, attained by retaining the natural input order; no sampled permutation improves it.
- The heuristic search therefore **does not improve** the natural-order baseline. (The best non-identity sampled permutation is not used as the headline result because the natural-order baseline is already included in the comparison.)
- Exact factorization check: the reconstructed 12×12 matrix equals the target matrix.

The raw elimination count for a permuted matrix is not a fair circuit cost by itself: the input permutation must be charged. Omitting those input SWAPs can create a false apparent improvement.

## Interpretation

This is a negative but useful result. A naive permutation search does not lower the CNOT count of this chosen 12-bit basis conversion. It does not show that 52 CNOT is optimal, and it says nothing yet about fusing the conversion into DQI arithmetic. The next meaningful route is synthesis across adjacent linear layers or a compiler-level reversible arithmetic implementation.

## Evidence labels

- **EXACT_CERTIFICATE:** every candidate is reduced to identity by exact GF(2) row operations; the selected best candidate's matrix factorization is checked explicitly. The target matrix is the exact map already certified in the parent dossier.
- **NUMERIC:** 52-CNOT natural-order baseline and best overall result; the best non-identity sampled permutation costs 64 CNOT under the stated SWAP accounting.
- **OPEN:** globally lower CNOT synthesis; fused conversion/arithmetic; compiled DQI resource comparison.
- **NOT CLAIMED:** optimal CNOT count, circuit compiler PASS, reduced peak qubits, QEC improvement, or DQI score improvement.

## Reproduction

```bash
python scripts/audits/q6_dqi_linear_map_cnot_search.py
```

Only the Python standard library is required.

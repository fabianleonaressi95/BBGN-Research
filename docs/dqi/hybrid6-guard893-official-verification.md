# DQI hybrid6-guard893 — official verification record

## Status

- Exact portable source build: **PASS**
- Official DQI verification: **PASS**
- Verified shots: **102,400**
- Value errors: **0**
- Phase errors: **0**
- Empirical error rate: **0.0**

This record captures the console report supplied for the Kaggle run. The build receipt and official verifier are distinct stages; both reported PASS.

## Build receipt

| Field | Value |
|---|---:|
| Candidate | `hybrid6-guard893` |
| Actual Q | 893 |
| Static Toffoli | 482,802 |
| Operations | 63,176,209 |
| Circuit bytes | 575,861,416 |
| Source files | 218 |
| Input files | 26 |
| Helper files | 4 |
| Build exit | 0 |
| Build time (receipt) | 252.652807142 s |
| Peak RSS | 2,298.9453125 MiB |
| Peak PSS | 2,290.201171875 MiB |
| Ancilla bank at end | empty |
| Reconstructed flags | 9 |
| Forward groups | 10 (groups 7–16) |

### Circuit identity

```text
SHA256  fb2da4f299c4d41e421e5e57d07915599617291ab1c41d4e0fcefa6db1f2079c
```

The same circuit SHA256 appears in the build receipt and the official verification JSON.

## Official verification report

| Field | Value |
|---|---:|
| Status | **PASS** |
| Score | 387059207747.3355 |
| m | 4095 |
| n | 70 |
| degree | 12 |
| r | 2016 |
| Verified shots | 102,400 |
| Value errors | 0 |
| Phase errors | 0 |
| Empirical error rate | 0.0 |
| Effective error rate | 0.0008660587301657926 |
| log2_delta | -128.0 |
| Repetition factor | 1.1912604648115832 |
| Mean error weight | 31.046737331746634 |
| Reported Toffoli count | 407443.8404980469 |
| Maximum Toffoli count | 482802 |
| Reaction depth | 68724 |
| Operations | 63,176,209 |
| Qubits | 893 |
| Bits | 102,635 |

## Operation-count report

The verifier reported the following aggregate shot-operation counts:

| Operation | Count |
|---|---:|
| NEG | 16,333,918 |
| BIT_INVERT | 167,341,241,995 |
| BIT_STORE0 | 25,077,425,324 |
| BIT_STORE1 | 5,269,892,003 |
| X | 25,892,998,370 |
| Z | 2,131,065,736 |
| R | 5,776,701,038 |
| HMR | 8,349,397,495 |
| CX | 5,426,757,214,453 |
| CZ | 40,504,738,845 |
| SWAP | 163,012,087,780 |
| CSWAP | 1,560,883,200 |
| CCX | 39,976,557,952 |
| CCZ | 184,808,115 |
| INFO_TAG | 1,867,366,400 |
| POP_CONDITION | 14,110,208,000 |
| PUSH_CONDITION | 14,110,208,000 |

## Interpretation and scope

1. **PASS is the verifier's reported status** for this submitted circuit and this 102,400-shot run.
2. Zero value and phase errors means no such errors were observed in these shots. It does **not** establish a mathematically zero underlying error probability.
3. The empirical error rate is zero, while the separately reported effective error rate is nonzero (approximately (8.6606\times10^{-4})). These fields are not interchangeable and are preserved exactly as reported.
4. `log2_delta = -128` is recorded as verifier output; this dossier does not reinterpret it as a proof of zero error.
5. The reported score is recorded verbatim. No claim is made here about leaderboard rank, competition optimality, or a score improvement over a baseline.
6. This record documents one official 102,400-shot verification. It does not claim independent multi-salt replication.

## Provenance

- Candidate label: `hybrid6-guard893`
- Build receipt status: `EXACT_PORTABLE_BUILD_PASS`
- Verifier report file name in the Kaggle output: `dqi_full_verification.json`
- Build receipt file name in the Kaggle output: `build-receipt.json`
- Circuit SHA256: identical in both reports, as shown above.

The source-build scope and official-verification scope remain separate, as stated by the build receipt.


## Independent multi-salt audit

The same circuit artifact was verified by the official verifier with three salt settings. The SHA256 was checked against the candidate artifact and remained identical in all runs.

| Salt | Status | Score | Verified shots | Value errors | Phase errors | Empirical error rate | Reported Toffoli count |
|---|---:|---:|---:|---:|---:|---:|---:|
| `''` (empty) | **PASS** | 387059207747.3355 | 102,400 | 0 | 0 | 0.0 | 407443.8404980469 |
| `s1` | **PASS** | 387059419542.2859 | 102,400 | 0 | 0 | 0.0 | 407444.06344726565 |
| `s2` | **PASS** | 387059281954.42303 | 102,400 | 0 | 0 | 0.0 | 407443.9186132813 |

### Aggregate result

- Official verifier runs: **3/3 PASS**
- Total verified shots: **307,200**
- Total observed value errors: **0**
- Total observed phase errors: **0**
- Empirical error rate in the observed shots: **0.0**
- Effective error rate reported in each run: **0.0008660587301657926**
- Circuit SHA256 in all runs: `fb2da4f299c4d41e421e5e57d07915599617291ab1c41d4e0fcefa6db1f2079c`

This is an empirical three-salt replication of the official verifier result on one unchanged circuit artifact. It is not a proof that the underlying error probability is exactly zero, and it does not establish leaderboard rank or global optimality.

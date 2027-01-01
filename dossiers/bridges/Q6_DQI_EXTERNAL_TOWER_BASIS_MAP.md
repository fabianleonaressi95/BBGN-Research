# Exact Q6 ↔ public DQI tower basis map

**Parent:** PR #77, branch `research/q6-dqi-gf64-tower-audit`  
**Status:** exact finite-field coordinate certificate; not a circuit benchmark.

## Conventions

The external nested tower uses the deterministic construction in its public `dqi/tower.py`:

- (z^3+z+1=0) for the GF(8) polynomial basis;
- (v^2+v+1=0) for the first quadratic extension (the trace-one choice is (lambda=1));
- (w^2+w+mu=0) for the outer extension, with (mu=8) in the implementation's six-bit GF(64) tower coordinates.

Its packed 12-bit word is (a+bw), with (a,b) six-bit GF(64) tower words.

The Q6-side field is
[
F_2[X]/(X^{12}+X^6+X^4+X+1),
quad alpha=X,
quad eta=alpha^{65}.
]
Q6 coordinates are (a+balpha), with (a,b) in the basis
((1,eta,ldots,eta^5)). Both packed representations place the first six-bit coefficient in bits 0–5 and the second in bits 6–11.

The external tower's deterministic primitive element and its selected polynomial-basis root are:
[
g=\texttt{0x042},qquad r=\texttt{0x0b4}.
]
The map is fixed by (g\mapsto r), then expressed in the Q6 coordinate basis. These choices matter: a different primitive generator or a different root gives another valid, but different, binary matrix.

## Forward matrix: tower coordinates to Q6 coordinates

Columns are the images of the tower coordinate unit vectors (e_0,ldots,e_{11}). For a tower word (t), the Q6 word is
[
q=M t
]
over GF(2), with the following columns (hexadecimal 12-bit words):

| Column | Q6 image |
|---:|---:|
| (M_0) | `0x001` |
| (M_1) | `0x024` |
| (M_2) | `0x02f` |
| (M_3) | `0x039` |
| (M_4) | `0x031` |
| (M_5) | `0x036` |
| (M_6) | `0xd08` |
| (M_7) | `0x847` |
| (M_8) | `0xe3e` |
| (M_9) | `0x2ad` |
| (M_{10}) | `0xb8c` |
| (M_{11}) | `0x074` |

## Inverse matrix: Q6 coordinates to tower coordinates

Columns are the images of the Q6 coordinate unit vectors under (M^{-1}):

| Column | Tower image |
|---:|---:|
| ((M^{-1})_0) | `0x001` |
| ((M^{-1})_1) | `0x01f` |
| ((M^{-1})_2) | `0x02e` |
| ((M^{-1})_3) | `0x018` |
| ((M^{-1})_4) | `0x03d` |
| ((M^{-1})_5) | `0x02c` |
| ((M^{-1})_6) | `0x83f` |
| ((M^{-1})_7) | `0xdd9` |
| ((M^{-1})_8) | `0xea2` |
| ((M^{-1})_9) | `0xfc2` |
| ((M^{-1})_{10}) | `0x675` |
| ((M^{-1})_{11}) | `0x88f` |

## Register-schedule follow-up

The companion dossier [Q6_DQI_REGISTER_SCHEDULE_EXPERIMENT.md](Q6_DQI_REGISTER_SCHEDULE_EXPERIMENT.md) audits the 6+6 block structure and states the controlled native-basis/Q6-basis experiment. The map preserves the GF(64) subfield filtration but has a full-rank cross-coupling block. A pure basis relabeling preserves high-level coefficient lifetimes; any register-count or circuit-resource improvement must come from arithmetic resynthesis, compiler fusion, or a changed reversible allocation policy.

## Exact checks and interpretation

The companion script `scripts/audits/q6_dqi_external_tower_basis_map.py` independently reconstructs both fields and the deterministic generator/root choice. It checks:

1. (g) is primitive in the nested tower and (r) is a root of its minimal polynomial in the polynomial-basis field;
2. (M) is invertible and the induced map has 4096 distinct images;
3. the inverse matrix recovers all 12 coordinate basis vectors;
4. multiplication is preserved on all (12\times12=144) pairs of binary basis vectors.

Because the map and both field multiplications are GF(2)-linear/bilinear, respectively, the 144 basis-pair checks establish multiplicativity for every pair of field elements. This is an **EXACT_CERTIFICATE** for the coordinate isomorphism.

The map is a reversible 12-bit linear transform and can therefore be synthesized using CNOT gates. The dossier does **not** claim a lower CNOT count, lower peak live-qubit count, fewer Toffolis, a compiled kickmix circuit, official verifier PASS, or an improved Kaggle score. A coordinate change alone is not an optimization.

## Reproduction

```bash
python scripts/audits/q6_dqi_external_tower_basis_map.py
```

Only the Python standard library is required.
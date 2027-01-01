# Q6 versus public DQI tower: register-schedule experiment

**Parent:** PR #77, branch `research/q6-dqi-gf64-tower-audit`  
**Status:** exact structural audit + experiment specification. No quantum circuit has been compiled.

## Question

Does expressing GF(2^12) in the Q6 (GF(64)^2) coordinates reduce the DQI decoder's peak live-register count or improve the packed phase-1 / phase-2 schedule?

## Exact structural result

The basis-map script now also checks the 6+6 block structure of the explicit map (M), with coordinates ordered as ((a,b)):

[
M=\begin{pmatrix}A&C\\0&D\end{pmatrix}.
]

For the fixed deterministic generator/root convention in the companion basis-map dossier:

- (operatorname{rank}(A)=6);
- (operatorname{rank}(C)=6);
- the lower-left block is exactly zero;
- (operatorname{rank}(D)=6).

Thus the map sends the public tower's GF(64) subfield into the Q6 GF(64) subfield, and induces an invertible map on the quotient. It preserves the six-bit subfield/quotient filtration, but the full-rank (C) block couples the two six-bit coefficient registers. It is not simply two independent six-bit relabelings.

The script reports a deterministic Gaussian-elimination synthesis baseline of **40 row-XOR operations plus 4 wire swaps** for this 12-bit linear map. If swaps are implemented as three CNOTs each, that particular elimination schedule uses 52 CNOTs. This is an explicit synthesis upper bound for this chosen elimination procedure, **not** a minimal CNOT count. It is not a measured cost from a quantum compiler.

## What basis change can and cannot change

A field-basis change is a bijection on each GF(4096) value. It preserves zero and nonzero, equality, addition, multiplication, division, and all field identities when the operations are conjugated by the basis map. Consequently, if the same high-level DQI algorithm and the same allocation/release policy are used, every polynomial coefficient has the same lifetime and every array has the same length in either basis.

Therefore the following are invariant under a pure coordinate relabeling:

- phase-1 divstep count and swap decisions;
- phase-1 quotient stash length;
- phase-2 replay count and quotient-recovery decisions;
- coefficient-array lengths and number of live GF(4096) values;
- abstract peak live field-element count.

This means **a basis change alone cannot reduce the decoder's abstract live-register count**. Any improvement must come from a different reversible implementation of the arithmetic, a compiler fusion of linear maps across adjacent operations, or a genuinely different allocation/reuse schedule. These are separate hypotheses.

## Controlled experiment protocol

The following paired experiment is the appropriate next circuit-level test:

1. Fix the same input shots, error positions, values, and random seeds in both bases.
2. Run the same phase-1 and phase-2 recurrence, recording at every step: live coefficient registers, stash occupancy, temporary products, ancilla allocation/release, and peak live bits.
3. Require exact equality of decoded (sigma), (omega), quotient recovery, Forney values, and cleanup invariants.
4. Compile the native-tower and Q6-coordinate arithmetic with the same compiler version, gate set, optimization flags, and ancilla policy.
5. Report separately: CNOT, Toffoli/CCZ, T-depth, total depth, peak live qubits, clean ancillas, and the official verifier result.
6. Include a third baseline in which the Q6 coordinate conversion is fused into adjacent linear maps. Do not charge or omit conversion gates selectively.

A valid win requires a strict improvement in at least one resource metric without worsening the competition's objective (R(\epsilon_+)Q^2T), while passing the official verifier.

## Evidence labels

- **EXACT_CERTIFICATE:** the 12-bit map is an invertible field isomorphism; its block structure and ranks are checked by the script.
- **EXACT_INVARIANCE:** under a pure basis relabeling, the high-level DQI coefficient lifetimes and abstract live-field-element count are unchanged.
- **NUMERIC (synthesis baseline):** 40 row-XORs + 4 swaps for one explicit Gaussian-elimination realization; not optimal and not a circuit benchmark.
- **OPEN:** whether Q6 coordinates enable compiler fusion, a better reversible multiplier, fewer ancillas, lower depth, or a better official score.
- **NOT CLAIMED:** no reduced logical/physical qubit count, QEC improvement, compiled circuit PASS, or Kaggle score.

## Reproduction

```bash
python scripts/audits/q6_dqi_external_tower_basis_map.py
```

Only the Python standard library is required.

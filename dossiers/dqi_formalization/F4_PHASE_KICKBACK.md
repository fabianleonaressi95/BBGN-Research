# F4 — Phase kickback and exact parity exponent

**Initial status: OPEN.** Prove that the circuit phase is exactly the required binary inner product, with no residual data-dependent phase.

## Required phase

For each error symbol e_j in GF(2^12), let bits(e_j) in GF(2)^12 be the exact bit vector fixed by F1, and let M_j in GF(2)^12 be its mask. Define
`⟨e,M⟩ = Σ(j=0..4094) popcount(bits(e_j) & M_j) mod 2`.
The required sign is (-1)^⟨e,M⟩.

The expression popcount(e_j & M_j) is meaningful only after fixing the field-symbol-to-12-bit encoding. It is not automatically a basis-independent field trace; any trace identity requires a separate proof.

## Proof obligations

1. Show each controlled phase contributes the intended Boolean product of the relevant error bit and mask bit.
2. Show XOR/parity accumulation equals the displayed exponent modulo two.
3. Show temporary parity, flag, and control registers are uncomputed without changing the accumulated phase.
4. Separate irrelevant global phase from the mask-dependent relative phase.
5. Prove the phase action on arbitrary superpositions of syndrome and mask inputs.
6. Prove no additional branch-dependent phase remains from measurement-based uncomputation or conditional corrections.

## Theorem target

**F4 theorem (conditional template).** On every basis input in the F2/F3 promised domain, the exact circuit accumulates (-1)^⟨e,M⟩ and restores all non-phase output data. Linearity then gives the corresponding coherent diagonal action. Zero observed phase errors in finitely many shots is NUMERIC evidence only.

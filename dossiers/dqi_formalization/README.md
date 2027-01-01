# DQI formalization dossier set F1–F5

These five dossiers define a proof programme for the DQI circuit contract used by the Google Quantum AI verifiable-circuit compilation task. They are separate from the Fano–Hecke–Yang–Baxter work.

## Scope and evidence discipline

Target parameters: Reed–Solomon length 4095, dimension 4025, redundancy 70 over a field with 4096 elements. The exact field polynomial, basis, evaluation-point order, syndrome convention, and circuit serialization must be recovered from the pinned decoder source and official competition verifier before any theorem is marked PROVED.

Target semantic contract:
`|S⟩|M⟩|0_A⟩ → (-1)^⟨e,M⟩ |S⟩|M⟩|0_A⟩`,
where `⟨e,M⟩ = Σ(j=0..4094) popcount(bits(e_j) & M_j) mod 2`. Each field symbol is represented by its F1-specified 12-bit basis vector.

| Dossier | Mathematical target | Initial status |
|---|---|---|
| F1 | Exact RS code, field, syndrome and coordinate conventions | CONDITIONAL |
| F2 | Correctness of the classical decoder over the specified field | OPEN |
| F3 | Reversible implementation, block semantics and ancilla cleanup | OPEN |
| F4 | Phase-kickback identity and exact parity exponent | OPEN |
| F5 | Composition theorem for the complete serialized DQI circuit | OPEN |

Dependencies: F1 → F2 → F3 → F4 → F5, with F1's bit encoding also required by F4.

Evidence labels: PROVED (complete mathematical proof); EXACT_CERTIFICATE (finite exact computation); NUMERIC (finite-shot/floating-point evidence); CONDITIONAL (depends on stated lemmas); OPEN (not discharged). A CI pass, circuit hash, or finite-shot verifier pass does not by itself prove semantic correctness.

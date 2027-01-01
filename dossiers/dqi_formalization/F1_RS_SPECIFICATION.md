# F1 — Exact Reed–Solomon and finite-field specification

**Initial status: CONDITIONAL.** This dossier fixes the mathematical object the decoder and circuit are intended to implement. It must be reconciled against the exact pinned source and official verifier.

## Parameters

The target code is RS(4095,4025): length n=4095, dimension k=4025, redundancy 70, and minimum distance 71 for an ordinary (generalized) Reed–Solomon construction. Its unique-decoding radius is 35.

These parameters do not uniquely specify a code. The following must be pinned:
- The exact field F = GF(2^12), including irreducible polynomial or tower construction and proof it is a field.
- Ordered field basis and maps between source integers, tower coordinates, and Kickmix bit order.
- Ordered evaluation points, or the exact cyclic/primitive-element convention.
- Any generalized-RS column multipliers.
- Syndrome ordering, exponent signs, and locator-polynomial convention.
- Exact 12-bit encoding of each field element used by the phase mask.

No polynomial, primitive element, or basis ordering is silently assumed.

## Definition to instantiate

Specify either C={(v(a_0),...,v(a_4094)): deg(v)<4025} for the ordered evaluation set, or the exact generalized form C={(u_j v(a_j)): deg(v)<4025}, with distinct a_j and nonzero u_j. If the implementation uses an equivalent cyclic representation, state the equivalence map.

Define the parity-check matrix H, syndrome s=H r^T, error vector e=r-c, and the convention relating the 70 syndrome coordinates to circuit input S. In characteristic two subtraction equals addition, but coordinate ordering and field basis remain material.

## Exact certificates required

1. Verify the field construction has exactly 4096 elements and no zero divisors.
2. Verify source-to-circuit basis maps are mutually inverse GF(2)-linear maps.
3. Verify all 4095 evaluation points are distinct and H has rank 70.
4. Derive minimum distance 71 from the RS hypotheses, not sampled codewords.
5. Export the field construction, basis matrices, point order, syndrome order, symbol bit order, and source commit/hash.

## Theorem target

**F1 theorem (conditional template).** For the instantiated field and distinct evaluation points, the resulting length-4095, dimension-4025 generalized RS code has minimum distance 71 and unique-decoding radius 35. Mark PROVED only after the actual implementation conventions and hypotheses are fixed. Source-to-circuit coordinate agreement is a separate exact obligation.

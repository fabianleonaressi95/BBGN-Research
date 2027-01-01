# F2 — Reed–Solomon decoder correctness

**Initial status: OPEN.** This concerns the actual decoder algorithm and exact source revision, not merely an abstract RS decoder.

## Input/output specification

Fix F1's field, evaluation-point order, parity-check matrix, and syndrome convention. For every error vector e within the guaranteed unique-decoding radius, the decoder must map its syndrome to the exact error vector in the same coordinate convention:
`D(H e^T)=e, wt(e)≤35`,
subject to the decoder's stated nonzero-symbol and support assumptions. If the implementation uses a restricted error domain or probabilistic promise, state it explicitly.

## Algorithmic obligations

The pinned implementation uses a key-equation/divsteps stage and a Forney-style error-value recovery stage. Prove, with exact indexing and field conventions:

1. The syndrome polynomial is formed in the documented order.
2. Every divstep preserves the stated polynomial/module invariant, including swap and non-swap cases.
3. The final locator and evaluator polynomials satisfy the key equation.
4. Locator roots correspond exactly to error positions under the implementation's X=alpha^j convention (or its documented alternative).
5. The Forney formula returns the correct nonzero error magnitude at each root, including derivative and powers of X.
6. The recovered error vector has the requested syndrome and is unique in the promised domain.

Handle zero syndromes, repeated roots, zero denominators, degree-bound failures, and exceptional divstep branches. Include finite register bounds and exception registers in the theorem hypotheses.

## Proof strategy and artifacts

- Translate the pinned source into a transition system over F[x].
- Prove a loop invariant for every divstep and all branches.
- Prove termination and final degree bounds.
- Derive locator/evaluator relations and the Forney formula.
- Prove uniqueness of the returned weight-≤35 vector.
- Map each source branch to a transition-system case.
- Preserve source commit and hashes, symbolic transition table, exact polynomial identities, and small-instance exhaustive certificates. Small-instance checks are EXACT_CERTIFICATE, not a substitute for the full theorem.

## Theorem target

**F2 theorem (conditional template).** For every input in the stated decoding domain, the concrete decoder returns the unique error vector satisfying F1's syndrome equation and weight bound. Random tests and finite-shot verifier passes do not establish F2.

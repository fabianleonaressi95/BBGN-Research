# F3 — Reversible circuit semantics and ancilla cleanup

**Initial status: OPEN.** Prove that the emitted reversible circuit implements the classical functions established in F2 coherently and restores every work register.

## Gate-level contract

For every block specify ordered registers and widths, input/output basis conventions, exact reversible map, clean/borrowed ancillas, measurement/work bits, whether it is unitary/isometric/measurement-assisted, and its inverse or uncomputation conditions.

A classical function f:X→Y is not automatically reversible. Its standard embedding is
`|x⟩|y⟩ → |x⟩|y⊕f(x)⟩`.
Any in-place update must be proved bijective on the full register state space.

## DQI obligations

1. Prove each linear field map is implemented by its CNOT network.
2. Prove each bilinear multiplication emitter implements the exact field product in the declared basis.
3. Prove every AND/Toffoli and measurement-based uncomputation gadget, including branch-dependent phase corrections.
4. Prove key-equation and Forney blocks compute F2 values without corrupting preserved inputs.
5. Prove reverse replay clears stash and exception registers for every promised input.
6. Prove the complete ancilla ledger: every allocation has valid cleanup, and all required registers are |0⟩ at block exit.

Measurement-based uncomputation is a quantum instrument with branch-dependent corrections; it cannot be replaced by a classical assertion that a temporary value was erased.

## Register invariants

Maintain a machine-readable ledger at every program point: live register names/widths, symbolic contents, cleanliness, allocation/release events, controls, measurement dependencies, and maximum simultaneous live-qubit count. Reconcile this ledger with the emitted Kickmix circuit and serialization.

## Theorem target

**F3 theorem (conditional template).** Each compiled block implements its specified reversible map on all computational-basis inputs in its declared domain; composition restores protected inputs and returns designated ancillas to |0⟩. Extension to arbitrary superpositions requires the unitary or correct measurement-instrument semantics. Static qubit counts and successful simulator shots are evidence, not proof.

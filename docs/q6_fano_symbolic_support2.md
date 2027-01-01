# Exact symbolic classification on one- and two-orbital supports

This stage starts from the 25-orbital diagonal-GL(3,2) commutant and its exact integer Hecke and braid equations.

Unlike coefficient-grid searches, this computation places no small-integer restriction on the active coefficients. For each fixed support of size one or two, it computes a Groebner basis over QQ, with the auxiliary equation t*q-1 imposing q != 0. Thus the result concerns arbitrary algebraic coefficients on those fixed supports.

The CI checks all 25 singleton supports and all 300 two-orbital supports (325 total). It records whether the saturated ideal is the unit ideal and preserves small Groebner bases in the JSON artifact.

## Exact scope

- **Covered:** every fixed support of cardinality 1 or 2, arbitrary coefficients over the algebraic closure of QQ, and q != 0.
- **Not covered:** supports of size 3 or greater; the full 25-parameter variety; analytic or transcendental coefficients; colored coherence, Markov trace, or Jones invariant.

A non-unit ideal means only that this computation has not excluded that support; it is not automatically a proof of a non-scalar solution. Any surviving component requires dimension and solution analysis. A unit ideal is an exact exclusion for that fixed support.

Status labels are assigned only after CI artifacts are inspected: finite algebraic scope may be EXACT_CERTIFICATE; full classification remains OPEN.

# Q6 Fano: support-four expanded coefficient grid

This search extends the exact support-four unit-coefficient audit to all four active coefficients independently selected from
\[
\{-2,-1,1,2\},
\qquad q\in\left\{2,-2,\frac12,-\frac12\right\}.
\]

The complete finite domain has
\[
\binom{25}{4}\,4^4\,4=12,953,600
\]
candidates. Every candidate is tested against all 98 Hecke equations using exact rational arithmetic. For each fixed support, monomials involving inactive orbital variables are removed exactly before evaluation. Any Hecke survivors are then checked against the complete braid/Yang–Baxter equation system.

## Interpretation

This is an exhaustive finite-grid computation. A zero-survivor result excludes only the specified support, coefficient and q grid; it does not classify the full 25-parameter complex solution variety and does not establish a generic-q no-go theorem.

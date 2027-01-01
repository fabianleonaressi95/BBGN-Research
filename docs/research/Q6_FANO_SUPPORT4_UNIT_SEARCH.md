# Q6 Fano: exact support-four unit-coefficient search

This dossier extends the finite exact Hecke/Yang–Baxter search from support three to support four in the 25-orbital diagonal \(GL(3,2)\)-commutant.

## Search domain

Exactly four of the 25 orbital coefficients are nonzero. Each active coefficient is \(+1\) or \(-1\), and
\[
q\in\left\{2,-2,\frac12,-\frac12\right\}.
\]
The complete candidate count is
\[
\binom{25}{4}\,2^4\,4=809\,600.
\]

For each four-orbital support, the 98 Hecke polynomials are restricted to those four variables and the q variable. This is an exact restriction: every monomial involving an inactive orbital vanishes identically on that support. All arithmetic uses exact integers and rational numbers.

The workflow checks every candidate against the Hecke quadratic. If Hecke survivors exist, it checks those survivors against the full braid/Yang–Baxter system. The script asserts the complete candidate count; the observed survivor counts will be recorded after the GitHub Actions run.

## Scope

This is a finite search over exactly four active orbitals, unit coefficients, and the four specified q-values. It is not a classification of the full 25-parameter complex solution variety and does not settle generic-q or colored-Markov questions.

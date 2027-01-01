# Q6 Fano: exact support-three searches at nondegenerate q

This dossier records two finite exact searches in the 25-orbital diagonal \(GL(3,2)\)-commutant.

## Search A — unit coefficients

Exactly three active orbitals, each coefficient in \(\{-1,+1\}\), and \(q\in\{\pm2,\pm\frac12\}\):
\[
\binom{25}{3}2^3\cdot4=73\,600
\]
candidate pairs. GitHub Actions checked all 98 Hecke equations exactly and found **0 Hecke survivors**.

## Search B — four-value coefficient grid

Exactly three active orbitals, each coefficient independently in \(\{-2,-1,+1,+2\}\), with the same four q-values:
\[
\binom{25}{3}4^3\cdot4=588\,800
\]
candidate pairs. For speed, the script pre-restricts each Hecke polynomial to the selected three orbital variables and \(q\), without dropping any monomial that can be nonzero. All arithmetic is exact rational arithmetic. The full braid equations are constructed and checked for every Hecke survivor.

The CI report is the authority for the survivor and braid-solution counts; they are not assumed in advance.

## Interpretation limit

Even an empty solution set is a finite no-go result only for the stated support, coefficient and q grids. It does not exclude other coefficient values, larger supports, or generic solutions in the full 25-parameter complex variety.

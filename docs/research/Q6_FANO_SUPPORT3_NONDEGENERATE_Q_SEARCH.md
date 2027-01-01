# Q6 Fano: exact support-three search at nondegenerate q

This follow-up searches every operator with exactly three nonzero coefficients in the 25-orbital diagonal \(GL(3,2)\)-commutant, each coefficient in \(\{-1,+1\}\), and \(q\in\{\pm2,\pm\frac12\}\).

The domain contains
\[
\binom{25}{3}2^3\cdot4=73\,600
\]
pairs \((R,q)\). All arithmetic is exact rational arithmetic. The implementation first checks the 98 Hecke equations. It constructs and checks the full braid-defect system only for Hecke survivors.

## Result from GitHub Actions

<badge>EXACT_CERTIFICATE</badge>

All 73,600 candidates fail the Hecke quadratic:
\[
\boxed{N_{\mathrm{Hecke\ survivors}}=0.}
\]
Consequently there are no braid candidates in this finite domain. The workflow completed successfully and the script now asserts this zero-survivor result, so a change in the computation fails CI.

This extends the previous support-at-most-two finite search by testing support exactly three away from \(q=\pm1\).

## Interpretation limit

This is an exact finite no-go result only for:
- exactly three active orbitals among the 25;
- every active coefficient equal to \(+1\) or \(-1\);
- \(q\in\{\pm2,\pm\frac12\}\).

It does not exclude other coefficient values, larger supports, or generic solutions in the full 25-parameter complex variety.

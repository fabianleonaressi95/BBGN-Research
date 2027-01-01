# Q6 Fano: exact support-three search at nondegenerate q

This follow-up searches every operator with exactly three nonzero coefficients in the 25-orbital diagonal \(GL(3,2)\)-commutant, each coefficient in \(\{-1,+1\}\), and \(q\in\{\pm2,\pm\frac12\}\).

The domain contains
\[
\binom{25}{3}2^3\cdot4=73\,600
\]
pairs \((R,q)\). All arithmetic is exact rational arithmetic. The implementation first checks the 98 Hecke equations. It constructs and checks the full braid-defect system only for Hecke survivors.

This search specifically probes support size three away from \(q=\pm1\), extending the previous support-at-most-two finite search.

**Interpretation limit:** even an empty solution set is only a no-go result in this exact finite domain. It does not exclude other coefficient values, larger supports, or generic solutions in the full 25-parameter complex variety.

# Q6 Fano: generic-q ideal and scalar-branch saturation

This PR constructs the exact polynomial ideal over QQ[e_0,...,e_24,t], with t=q^2.

## Exact generators
- 25 coefficient equations of E^2-E=0, from the integer structure constants of the orbital algebra.
- All 2,058 braid equations after the exact substitution S=qR=(t+1)E-I.

The exporter serializes every coefficient and monomial. It does not sample points or truncate coefficients.

## Excluding scalar branches
The two scalar Hecke branches in idempotent coordinates are E=0 and E=I=A_0+A_7. The SageMath script saturates by:
1. (t(t+1)), restricting to q != 0 and q^2 != -1;
2. (e_0,...,e_24), removing the component supported on E=0;
3. (e_0-1,e_7-1,e_i for i not 0,7), removing the component supported on E=I.

Saturation by an ideal removes components contained in its zero locus. The remaining ideal is the generic-parameter non-scalar locus, if any.

## Known non-scalar point
The point E_F=A_0 + A_7/2 - A_10/2 at t=1 is recorded explicitly. It is not discarded as a scalar branch.

## Evidence status
**EXACT_CERTIFICATE:** ideal generators are constructed exactly from the canonical 25-orbital system; the scalar loci and generic parameter exclusions are explicit.

**OPEN until SageMath is run:** whether the saturated ideal is the unit ideal, its dimension, primary decomposition, irreducible components, and classification over algebraic extensions. The ordinary CI tests construction and counts; it does not claim a Groebner classification.

Run the optional expensive computation with:
sage -python experiments/q6_25_orbital_saturation.sage --groebner

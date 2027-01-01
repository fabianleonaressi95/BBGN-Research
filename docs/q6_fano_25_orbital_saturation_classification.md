# Q6 Fano: generic-q ideal and scalar-branch saturation

This PR constructs the exact polynomial ideal from the 25 idempotent equations and all 2,058 transformed braid equations.

## Generic parameter fibre

Set t=q^2 and work over the rational-function field QQ(t), not merely the polynomial ring QQ[t]. The generic ideal is built in QQ(t)[e_0,...,e_24]. This distinction matters: special solutions at t=1 must not be mistaken for generic-q families.

The two scalar Hecke branches in idempotent coordinates are E=0 and E=I=A_0+A_7. The SageMath script saturates the generic ideal successively by:
1. (e_0,...,e_24), removing the component supported on E=0;
2. (e_0-1,e_7-1,e_i for i not 0,7), removing the component supported on E=I.

A unit ideal after these saturations certifies that no non-scalar solution exists over the algebraic closure of QQ(t). A non-unit ideal requires dimension and component decomposition.

## Special fibre t=1

The script separately constructs the t=1 ideal over QQ and removes the two scalar branches. It records the known non-scalar point
E_F=A_0 + A_7/2 - A_10/2
at t=1. Thus the known q=±1 braid solution is not incorrectly interpreted as a generic-q family.

## Exceptional fibre

At t=-1 (q^2=-1), q+q^{-1}=0, so the idempotent substitution is singular. That fibre must be analyzed from the original Hecke equations and is explicitly outside the present saturation.

## Evidence status

**EXACT_CERTIFICATE:** ideal generators are constructed exactly from the canonical 25-orbital system; the generic and t=1 fibres are separated; scalar loci are explicit.

**OPEN until SageMath is run:** generic saturated ideal status, its dimension and primary decomposition, t=1 component decomposition, and the exceptional t=-1 fibre. CI tests generator construction and counts; it does not claim a Gröbner classification.

Run the optional expensive computation with:
sage -python experiments/q6_25_orbital_saturation.sage --groebner

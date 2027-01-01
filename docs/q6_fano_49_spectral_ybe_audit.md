# Exact Yang--Baxter audit of the 16 spectral Hecke points

The four-parameter operator
\[
R=aI+b(I\otimes A)+c(A\otimes I)+d(A\otimes A),\qquad A=J_7-I_7
\]
is an endomorphism of U tensor U, where U=C^7. Its braid equation is tested on U tensor U tensor U, dimension 343.

The 16 assignments at q=2 have eigenvalues in {2,-1/2} on four invariant sectors with multiplicities (1,6,6,36). Their exact rational coefficients are reconstructed by the inverse formulas in the companion reconciliation script.

## Exact reduction

The operator is equivariant for the diagonal action of S_7. The braid defect is therefore equivariant too. The 343 basis triples split into five equality-pattern orbits, represented by
(1,1,1), (1,1,2), (1,2,1), (2,1,1), (1,2,3).
It suffices to test the defect on these five representatives. The implementation uses exact Fraction arithmetic throughout.

## Scope

This audit tests all 16 Hecke points for the braid equation in this four-orbit ansatz. It does not identify this ansatz with the distinct 25-orbital diagonal-GL(3,2) commutant, and does not classify the full 25-parameter Hecke/YBE variety.

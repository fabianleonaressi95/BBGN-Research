# Q6 Fano: exact idempotent reduction of the 25-orbital Hecke system

Let A be the 25-dimensional orbital algebra for the diagonal GL(3,2) action on ordered pairs of nonzero vectors in F_2^3. Its basis A_0,...,A_24 is fixed by the lexicographically least quadruple representatives already used by the Hecke/YBE system.

For q nonzero and q+q^{-1} nonzero, the Hecke equation
\[
(R-qI)(R+q^{-1}I)=0
\]
is equivalent to
\[
E=\frac{R+q^{-1}I}{q+q^{-1}},\qquad E^2=E,
\]
or
\[
R=(q+q^{-1})E-q^{-1}I.
\]
This is an exact change of variables, not a numerical ansatz. It converts the Hecke locus into the idempotent variety of the orbital algebra.

## Exact multiplication table

The script computes integer structure constants
\[
A_iA_j=\sum_{k=0}^{24}c_{ij}^kA_k
\]
by counting intermediate ordered pairs. It verifies constancy on every entry of each orbital, both left and right unit identities, and the 25 coefficient equations of E^2-E=0.

## Known idempotents

The exact checks include 0, I=A_0+A_7, D=A_0, and
\[
E_F=\frac{I+(2D-P)}2
=\frac{A_0+A_7-A_{10}}2.
\]
Thus the previously known signed-flip braid solution at q=1 is represented by an idempotent in the same 25-orbital algebra.

## What this does and does not prove

**EXACT_CERTIFICATE:** the 25-orbital algebra multiplication table and its idempotent equations are computed over the integers; the listed idempotents are checked exactly.

**OPEN:** solving the full idempotent variety over C, imposing braid/YBE on its generic points, classifying all q-dependent branches, and constructing a Markov trace. Idempotence alone does not imply braid/YBE.

# Q6 Fano: reconciliation of previously known coefficients

## 1. Canonical 25-orbital basis

The 25 basis matrices are the orbital matrices for the diagonal action of
\(GL(3,2)\) on ordered quadruples \((a,b,x,y)\in(\mathbb F_2^3\setminus\{0\})^4\).
The coefficient \(r_i\) is the common matrix entry on the orbit whose
lexicographically least representative is listed at index \(i\).
The matrix convention is
\[
R_{(a,b),(x,y)}=r_{\operatorname{orb}(a,b,x,y)}.
\]

The relevant representatives and supports are:

| Index | Representative | Meaning |
|---:|---|---|
| 0 | (1,1,1,1) | all four labels equal |
| 3 | (1,1,2,2) | first pair equal, second pair equal, labels distinct |
| 7 | (1,2,1,2) | identity matching |
| 10 | (1,2,2,1) | flip matching |

Thus:
\[
I=A_0+A_7,\qquad P=A_0+A_{10},\qquad
D=A_0+A_3,
\]
where \(D\) projects onto equal-label pairs, and
\[
R_F=2D-P=A_0+2A_3-A_{10}.
\]

These are exact basis translations, not numerical fits.

## 2. Exact Hecke/Yang--Baxter checks

The audit script imports the same exact integer polynomial system used by
the 25-orbital search. It evaluates all 98 Hecke equations and all 2,058
braid equations on the known coefficient vectors, with \(q=\pm1\).

Expected outcomes:
- \(I\), \(P\), and \(R_F=2D-P\): Hecke and braid pass for both signs.
- \(D\): recorded only as a projector; it is not a Hecke operator and is not tested as a braid operator.

The diagonal projector \(D\) is not itself a Hecke solution (its spectrum contains 0 and 1); it is only an ingredient in the signed flip. The signed flip is involutive:
\[
R_F^2=I,
\]
and is the nontrivial incidence-blind/diagonal-equality-sensitive braid
operator already identified in the earlier bounded search. The exact test
is deliberately repeated on its explicit three-orbital coefficient vector,
rather than relying on a sparse-search summary.

## 3. Separate 49x49 spectral ansatz

The earlier four-parameter ansatz
\[
R=aI+b(I\otimes A)+c(A\otimes I)+d(A\otimes A),\quad A=J_7-I_7,
\]
acts on \(\mathbb C^7\otimes\mathbb C^7\), with four point-stabilizer
orbits of sizes \((1,6,6,36)\). It is not the 25-orbital commutant above:
the group action, operator space and basis are different.

Its four eigenvalues are
\[
\lambda_{00}=a+6b+6c+36d,\quad
\lambda_{01}=a-b+6c-6d,
\]
\[
\lambda_{10}=a+6b-c-6d,\quad
\lambda_{11}=a-b-c+d.
\]
The Hecke quadratic is equivalent to each eigenvalue belonging to
\(\{q,-q^{-1}\}\), hence 16 assignments. The inverse coefficient
formulas are implemented exactly over \(\mathbb Q\). At \(q=2\), all
16 assignments are checked exactly.

**Scope:** this is a Hecke spectral audit only. It does not test Yang--Baxter
for the four-parameter family and does not identify it with the 25-orbital
system. A YBE classification there remains open.

## 4. Epistemic status

- **EXACT_CERTIFICATE:** orbital representatives and coefficient translations.
- **EXACT_CERTIFICATE:** Hecke and braid checks for \(I,P,2D-P\) at
  \(q=\pm1\), when the added CI completes.
- **EXACT_CERTIFICATE:** 16 Hecke spectral assignments in the separate
  49x49 ansatz at \(q=2\), when the added CI completes.
- **OPEN:** full complex 25-parameter Hecke/YBE variety, generic-q
  solutions, colored coherence, Markov trace, and an intrinsic Q6 Jones
  invariant.

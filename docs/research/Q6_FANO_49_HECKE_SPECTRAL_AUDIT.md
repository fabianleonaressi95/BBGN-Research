# Q6 Fano 49-state Hecke spectral audit

**Status:** exact spectral classification inside a four-parameter commutant; colored Yang–Baxter and Markov trace remain OPEN.

## 1. Space and symmetry

Let \(V_L=\mathbb C^{\Omega_L}\), \(V_R=\mathbb C^{\Omega_R}\), where each \(\Omega_\bullet\) is the seven nonzero vectors of \(\mathbb F_2^3\). The mixed sector is
\[
W=V_L\otimes V_R\cong\mathbb C^{49}.
\]
The group \(G=GL(3,2)_L\times GL(3,2)_R\) acts independently on the two coordinates.

Since \(GL(3,2)\) is 2-transitive on the seven nonzero vectors, its permutation commutant on \(\mathbb C^7\) is spanned by \(I\) and \(J-I\). Consequently the commutant on \(W\) is four-dimensional, spanned by
\[
I\otimes I,\quad I\otimes A_R,\quad A_L\otimes I,\quad A_L\otimes A_R,
\qquad A_\bullet=J_7-I_7.
\]
Important limitation: this is equivariance for the full Fano point-permutation action, but it does **not** encode Fano line incidence. Full \(GL(3,2)\) is 2-transitive, so it cannot distinguish collinear from non-collinear ordered pairs of distinct points.

## 2. Exact spectral decomposition

Set
\[
E_0=\frac{J_7}{7},\qquad E_1=I_7-E_0.
\]
These are orthogonal idempotents of ranks 1 and 6. The four primitive projectors on \(W\) are
\[
P_{ij}=E_i\otimes E_j,\qquad (i,j)\in\{0,1\}^2,
\]
with ranks \(1,6,6,36\). Every operator in the commutant has the unique form
\[
R_F=\lambda_{00}P_{00}+\lambda_{01}P_{01}
       +\lambda_{10}P_{10}+\lambda_{11}P_{11}.
\]
Equivalently, writing
\[
R_F=aI+b(I\otimes A_R)+c(A_L\otimes I)+d(A_L\otimes A_R),
\]
the eigenvalues are
\[
\begin{aligned}
\lambda_{00}&=a+6b+6c+36d,\\
\lambda_{01}&=a-b+6c-6d,\\
\lambda_{10}&=a+6b-c-6d,\\
\lambda_{11}&=a-b-c+d.
\end{aligned}
\]
The inverse transformation is
\[
\begin{aligned}
d&=(\lambda_{00}-\lambda_{10}-\lambda_{01}+\lambda_{11})/49,\\
c&=(\lambda_{01}-\lambda_{11})/7+d,\\
b&=(\lambda_{10}-\lambda_{11})/7+d,\\
a&=\lambda_{11}+b+c-d.
\end{aligned}
\]

## 3. Hecke quadratic relation

For an invertible parameter \(q\), impose
\[
(R_F-qI)(R_F+q^{-1}I)=0.
\]
Because the four \(P_{ij}\) are pairwise orthogonal idempotents summing to identity, this holds if and only if every \(\lambda_{ij}\) is in \(\{q,-q^{-1}\}\). There are exactly \(2^4=16\) labelled spectral assignments (some can coincide at special values of \(q\)). For each assignment the inverse formulas above give a unique quadruple \((a,b,c,d)\).

This is an exact classification of the quadratic relation **within this commutant**. It is not a classification of Hecke algebra representations and does not establish a braid representation.

## 4. Why Yang–Baxter is not yet a 49×49 test

\(R_F\) acts on \(V_L\otimes V_R\), a mixed-state space. A colored braiding instead requires maps
\[
c_{XY}:V_X\otimes V_Y\longrightarrow V_Y\otimes V_X,
\qquad X,Y\in\{L,R\},
\]
with coherent Yang–Baxter equations on all color triples. The four-parameter endomorphism above does not by itself specify these maps, nor does its quadratic polynomial imply a braid relation.

A valid next construction must define the four colored maps (including their source/target color order), prove equivariance, and then check all eight color triples. Only after a compatible Markov trace/ribbon structure is supplied can one claim a link invariant.

## 5. Reproducibility

Run the following command:

    python -m unittest discover -s tests -p 'test_fano_hecke_49.py'

The dependency-free test checks all 16 assignments at a generic rational specialization \(q=2\), verifies the inverse spectral transform and the Hecke polynomial on each of the four eigenspaces. The symbolic projector argument above supplies the exact proof for indeterminate invertible \(q\).

## Epistemic ledger

| Claim | Status |
|---|---|
| Four-dimensional commutant for the independent full \(GL(3,2)\) action | PROVED |
| Four spectral multiplicities \(1,6,6,36\) | PROVED |
| 16 quadratic Hecke assignments | EXACT_CERTIFICATE |
| Fano-line-incidence-sensitive operator | OPEN |
| Colored Yang–Baxter maps | OPEN |
| Markov trace / Jones invariant from Q6 | OPEN |

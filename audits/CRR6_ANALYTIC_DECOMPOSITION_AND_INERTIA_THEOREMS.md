# CRR-6 analytic structure: direct-sum coordinates, Walsh sectors, and exact inertia

**Status:** the finite group decomposition and the conditional block-diagonalization theorem below are **PROVED**. Their application to the separate 1720-by-1720 matrix remains **OPEN** until its exact entries and index convention are recovered.

## 1. Correct linear-algebraic decomposition of Q6

Fix the coordinate order
\[
q=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z).
\]
Write
\[
W=\mathbb F_2^4
 =\{(l_X,l_Y,r_X,r_Y)\},\qquad
Z=\mathbb F_2^2
 =\{(l_Z,r_Z)\}.
\]
After the evident coordinate permutation there is a genuine direct sum
\[
V=Q_6=W\oplus Z,\qquad |W|=16,\quad |Z|=4.
\]
We write a state as \((w,z)\).

The four states previously called radial are precisely the subgroup
\[
R_0=\{(0,z):z\in Z\}\cong Z,
\]
namely
\[
000|000,\quad001|000,\quad000|001,\quad001|001.
\]
The remaining 60 states are
\[
T_0=\{(w,z):w\ne0,\ z\in Z\}.
\]
Thus
\[
Q_6=R_0\sqcup T_0,\quad |R_0|=4,\quad |T_0|=15\cdot4=60.
\]

**Important correction of language:** \(W\) and \(Z\) are complementary vector subspaces and \(Q_6=W\oplus Z\). The 60-element set \(T_0\) is not a vector subspace and must not be written as the second summand in a direct sum. The 4+60 partition is a distinguished fibre and its complement, not a decomposition of the vector space into two subspaces.

Equivalently, the projection \(\pi_W(w,z)=w\) has 16 fibres, each of size four. \(R_0\) is the fibre over \(w=0\); the 60-state complement is the union of the other 15 fibres.

## 2. Symmetry retained by the choice of radial coordinates

The subgroup
\[
G_\perp=GL(2,\mathbb F_2)_L\times GL(2,\mathbb F_2)_R
\]
acts on the two transverse pairs \((l_X,l_Y)\) and \((r_X,r_Y)\), leaving \(z=(l_Z,r_Z)\) fixed. It preserves \(R_0\) and \(T_0\).

The radial translation group
\[
Z\curvearrowright Q_6,\qquad
a\cdot(w,z)=(w,z+a)
\]
also preserves each of the 16 fibres. This is a finite \((\mathbb Z/2)^2\)-action on binary coordinates. It is **not** a continuous radial rotation and does not, by itself, define an \(SO(2)\)-action.

A general element of \(GL(3,2)_L\times GL(3,2)_R\) can mix the selected Z-coordinates with X,Y, so the split is not invariant under the full group.

## 3. Four exact Walsh sectors: the useful analytic theorem

Let \(\mathcal H=\mathbb R^{Q_6}\), the real vector space of functions on \(Q_6\), with its standard inner product. For each \(\eta=(\eta_L,\eta_R)\in Z\), define the character
\[
\chi_\eta(z)=(-1)^{\eta\cdot z}.
\]
For each \(w\in W\), define
\[
\phi_{w,\eta}(w',z)=
\begin{cases}
\frac12\chi_\eta(z),&w'=w,\\
0,&w'\ne w.
\end{cases}
\]
The 64 vectors \(\phi_{w,\eta}\) form an orthonormal basis of \(\mathcal H\). Consequently
\[
\mathcal H=\bigoplus_{\eta\in Z}\mathcal H_\eta,
\qquad
\mathcal H_\eta=
\{f(w,z)=g(w)\chi_\eta(z):g\in\mathbb R^W\},
\qquad \dim\mathcal H_\eta=16.
\]

**Theorem (radial-translation block diagonalization).**
Let \(M:\mathcal H\to\mathcal H\) be a real symmetric operator. Suppose that it commutes with every radial translation:
\[
M T_a=T_a M\qquad\text{for all }a\in Z,
\]
where \((T_af)(w,z)=f(w,z+a)\). Then every \(\mathcal H_\eta\) is M-invariant. In the orthonormal Walsh basis above,
\[
U^T M U=\operatorname{diag}
  (M_{00},M_{10},M_{01},M_{11}),
\]
with four real symmetric \(16\times16\) blocks. In particular,
\[
\boxed{\operatorname{In}(M)=
\sum_{\eta\in Z}\operatorname{In}(M_\eta).}
\]

Here \(\operatorname{In}(A)=(n_+(A),n_-(A),n_0(A))\), and the sum is componentwise.

**Proof.** Each \(T_a\) is orthogonal and the translations form a finite abelian group. The character relation
\[
T_a\phi_{w,\eta}=\chi_\eta(a)\phi_{w,\eta}
\]
shows that \(\mathcal H_\eta\) is the simultaneous eigenspace with character \(\chi_\eta\). If \(f\in\mathcal H_\eta\), then
\[
T_a(Mf)=M(T_af)=\chi_\eta(a)Mf
\]
for every \(a\), so \(Mf\in\mathcal H_\eta\). The four character spaces are mutually orthogonal and exhaust the 64-dimensional function space. Thus the matrix is block diagonal in their orthonormal concatenated basis. Orthogonal congruence preserves inertia, and inertia is additive on direct sums. \(\square\)

The block entries are exactly
\[
(M_\eta)_{w,w'}=
\frac14\sum_{z,z'\in Z}
\chi_\eta(z)\,
M_{(w,z),(w',z')}\,
\chi_\eta(z').
\]
This formula uses only rational coefficients (indeed multiples of \(1/4\)) when M has integer entries.

**Interpretation.** This is a stronger and more useful statement than merely separating four distinguished states from 60 others: under the stated symmetry, the full 64-dimensional operator reduces to four independent 16-dimensional problems. The hypothesis is essential. The 4+60 partition alone does not imply this block diagonalization.

## 4. How to test the symmetry before using the theorem

For a matrix indexed by \(Q_6\), first check exact symmetry \(M=M^T\). Then construct the four translation permutation matrices \(T_a\) and verify
\[
MT_a-T_aM=0
\]
entry by entry over the exact coefficient domain. It is sufficient to check the two generators \(a=(1,0),(0,1)\), since they generate \(Z\).

If either commutator is nonzero, the four Walsh sectors need not be invariant. One must then retain the coupled blocks or use a different proven symmetry. Numerical near-zero commutators are not an exact certificate.

## 5. The separate 4+60 Schur reduction

For a symmetric matrix indexed by the 64 states, one may instead order the four states of \(R_0\) first:
\[
M=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
\quad A\in\mathbb R^{4\times4},\ C\in\mathbb R^{60\times60}.
\]
If \(A\) is nonsingular, then
\[
S=C-B^TA^{-1}B
\]
and the exact congruence
\[
\begin{pmatrix}I&0\\-B^TA^{-1}&I\end{pmatrix}
M
\begin{pmatrix}I&-A^{-1}B\\0&I\end{pmatrix}
=\begin{pmatrix}A&0\\0&S\end{pmatrix}
\]
gives
\[
\operatorname{In}(M)=\operatorname{In}(A)+\operatorname{In}(S).
\]
This is a different reduction from the four Walsh blocks. It requires only the 4+60 index partition and invertibility of A; it does not require radial-translation symmetry.

If A is singular, do not invert it. A valid generalized elimination is available when every column of B belongs to \(\operatorname{range}(A)\): for symmetric A, with the exact Moore–Penrose inverse \(A^+\), the same congruence argument gives
\[
\operatorname{In}(M)=
\operatorname{In}(A)+
\operatorname{In}(C-B^TA^+B).
\]
The range condition is essential. If it fails, use symmetric-indefinite pivoting with 1-by-1 and 2-by-2 pivots or find another nonsingular principal block; do not silently apply the ordinary Schur formula.

## 6. Exact inertia certificate for rational symmetric matrices

For a rational symmetric matrix, an auditable certificate can be a rational congruence
\[
P^TMP=D,
\]
where P is exactly invertible and D is block diagonal with 1-by-1 and 2-by-2 symmetric blocks. Sylvester's law gives \(\operatorname{In}(M)=\operatorname{In}(D)\).

For a 1-by-1 block \([a]\), its contribution is determined by the exact sign of a. For a symmetric 2-by-2 block
\[
D_2=\begin{pmatrix}a&b\\b&c\end{pmatrix},
\]
use exact rational arithmetic:
- \(\det D_2<0\): one positive and one negative eigenvalue;
- \(\det D_2>0\): both eigenvalues have the sign of \(\operatorname{tr}D_2\);
- \(\det D_2=0\): rank is at most one; the sign of the nonzero eigenvalue is the sign of the trace, or both are zero if the block is zero.

The certificate must include P (or exact factor data from which P is reconstructed), D, exact verification of \(P^TMP=D\), and the final positive/negative/zero counts. A floating-point LDLᵀ output alone is not an exact certificate. Fraction-free rational elimination or modular/CRT reconstruction may be used to produce candidate exact factors, but the reconstructed identity must be checked exactly.

## 7. The 1720-dimensional bridge: a hard compatibility gate

The theorem in §3 applies to an operator indexed by \(Q_6\), hence a 64-dimensional space, or to a larger space for which a 64-state action and its representation on the index space have been explicitly constructed. It does **not** apply to an arbitrary 1720-by-1720 matrix.

Also, \(1720=64\cdot26+56\). Therefore there cannot be a uniform assignment of the 1720 indices into 64 equally sized fibres. This arithmetic observation does not rule out a nonuniform action, a structured direct sum, or a different combinatorial indexing; it rules out only the naive equal-multiplicity identification.

Before claiming any CRR-6 reduction of the 1720 matrix, recover and publish:
1. exact matrix entries and coefficient domain;
2. exact index ordering and provenance;
3. the action (if any) of the radial group \((\mathbb Z/2)^2\) on the 1720-dimensional index space;
4. exact permutation/relation matrices for its two generators;
5. exact commutator checks with M;
6. orbit/stabilizer data and invariant-subspace dimensions;
7. only then, the Walsh-sector matrices or a justified alternative block structure.

If no such action exists, the Q6 decomposition remains a separate finite geometric model and must not be used to reorder the 1720 matrix.

## 8. Evidence ledger

| Statement | Status | Scope |
|---|---|---|
| \(Q_6=W\oplus Z\), dimensions 4+2 | **PROVED** | Coordinate identity |
| \(R_0=\{0\}\times Z\) has 4 states; complement has 60 | **EXACT_CERTIFICATE** | Finite enumeration |
| Four Walsh character spaces have dimension 16 and are orthogonal | **PROVED** | Finite Fourier theory |
| Commutation with both radial generators implies four 16×16 blocks | **PROVED** | Conditional theorem, exact hypothesis |
| Inertia is the sum of the four Walsh-block inertias | **PROVED** | Real symmetric M satisfying the commutation hypothesis |
| 4+60 Schur identity | **PROVED / CONDITIONAL** | Symmetric M and nonsingular A |
| Singular-block pseudoinverse variant | **PROVED / CONDITIONAL** | Requires range(B) subset range(A) |
| The 1720 matrix carries the required radial action | **OPEN** | Matrix and index action not recovered |
| CRR-6 simplifies the actual 1720 inertia | **OPEN** | Depends on the previous item |

## 9. Reproducibility

Run:
\`\`\`bash
python -m pytest -q tests/test_q6_radial_walsh_blocks.py
\`\`\`
The exact test constructs a symmetric 64-by-64 integer operator invariant under simultaneous translations of the two radial bits, applies the unnormalised Walsh congruence, and verifies that all off-diagonal character blocks vanish. It also checks that a generic symmetric matrix need not satisfy this property. This test certifies the finite block algebra, not the 1720-dimensional problem.

## Change log

- 2026-12-30: Analytic refinement. Corrected the distinction between the direct sum \(W\oplus Z\) and the 4+60 fibre partition; proved the conditional four-sector Walsh reduction and stated exact compatibility gates for the 1720-dimensional application.

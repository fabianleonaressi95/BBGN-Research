# CRR-6: radial/transverse split of Q6 and an exact Schur-reduction protocol

**Status:** coordinate construction and finite combinatorial checks are exact; the connection to the 1720-dimensional inertia matrix is **OPEN**.

## 1. Scope and epistemic boundary

This note defines a two-channel coordinate split of
\[
Q_6=\mathbb F_2^3\oplus\mathbb F_2^3,
\qquad q=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z).
\]
It does **not** claim that this split is canonical under the full group
\(GL(3,2)\times GL(3,2)\), nor that Q6 labels have already been assigned
to rows or columns of the separate 1720-by-1720 inertia matrix.

The name **CRR-6** (calcolo radiale–rotazionale a due canali) is provisional.
Until a rotation action is specified and checked, the mathematically accurate
term for the second sector is **transverse**, not rotational.

## 2. Definition of the four radial configurations

Choose the Z-axis as the radial coordinate in each channel. Define
\[
R=\{(0,0,z_L\mid0,0,z_R):z_L,z_R\in\mathbb F_2\}.
\]
In the fixed bit order, its elements are
\[
R_{00}=000\mid000,\quad
R_{10}=001\mid000,\quad
R_{01}=000\mid001,\quad
R_{11}=001\mid001.
\]
Thus \(|R|=4\). Define the transverse sector by
\[
T=Q_6\setminus R.
\]
Consequently \(|T|=64-4=60\) and \(Q_6=R\sqcup T\).
Equivalently, a state is radial precisely when both XY-pairs vanish.
A state is transverse precisely when at least one of its two XY-pairs is
nonzero.

This is a basis-dependent split: choosing Z is additional structure.

## 3. Symmetries

The subgroup
\[
G_\perp=GL(2,\mathbb F_2)_L\times GL(2,\mathbb F_2)_R
\]
acts on the two XY-pairs independently and fixes \(z_L,z_R\). Since an
invertible linear map sends zero only to zero and nonzero only to nonzero,
both \(R\) and \(T\) are invariant under this subgroup.

This does not make the split invariant under the full
\(GL(3,2)\times GL(3,2)\): a general change of basis can mix Z with X,Y.

The global bit-complement (antipodal) map
\[
J(q)=q+(111\mid111)
\]
does not preserve \(R\). In fact it sends every radial state to a state
whose two XY-pairs are both \((1,1)\), hence into \(T\). Therefore the
partition \(4+60\) is not an antipodally invariant decomposition.

No continuous \(SO(2)\) rotation has been defined on the binary XY-pairs.
Calling \(T\) “rotational” requires a separate representation or a
geometric lift; it must not be inferred from the word transverse.

## 4. Exact Schur reduction for a symmetric inertia matrix

Suppose, and only after an explicit index map has been supplied, a real
symmetric matrix can be permuted into
\[
M=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
\]
where A indexes the radial variables and C the transverse variables.
If A is nonsingular, the Schur complement is
\[
S=C-B^TA^{-1}B.
\]
The congruence factorization
\[
\begin{pmatrix}I&0\\-B^TA^{-1}&I\end{pmatrix}
M
\begin{pmatrix}I&-A^{-1}B\\0&I\end{pmatrix}
=\begin{pmatrix}A&0\\0&S\end{pmatrix}
\]
(with the right factor the transpose of the left factor) gives Sylvester's
law of inertia:
\[
\operatorname{In}(M)=\operatorname{In}(A)+\operatorname{In}(S).
\]
Here \(\operatorname{In}(X)=(n_+(X),n_-(X),n_0(X))\).
This is an exact theorem, conditional on symmetry and invertibility of A.
It is not a claim that the 1720-dimensional matrix has this block structure.

If A is singular, this particular Schur formula cannot be applied as written.
A pivoted symmetric-indefinite factorization, a different nonsingular
principal block, or a separately proved singular-block reduction is needed.

## 5. Required bridge to the 1720-dimensional problem

Before attempting a full factorization, the following data are mandatory:

1. The exact matrix entries and their coefficient domain (integers/rationals).
2. The exact row/column index convention and any permutation already used.
3. A documented map from matrix indices to Q6 states, or a proof that such
   labels arise from the matrix construction.
4. The induced radial/transverse index sets and their cardinalities.
5. Exact checks of symmetry, block dimensions, block sparsity, and whether A
   is nonsingular.
6. Only then, an exact Schur complement computation, with fraction-free
   elimination or modular/CRT reconstruction and an independent certificate
   of the resulting inertia.

A mere partition of 64 abstract states does not partition 1720 matrix indices.
No 1720-dimensional matrix or index map was found in the accessible files
during this change; therefore no such bridge is asserted here.

## 6. Reproducibility

Run the finite checks with:

\`\`\`bash
python -m pytest -q tests/test_q6_radial_transverse.py
\`\`\`

The tests exhaust all 64 Q6 states, enumerate all six elements of
\(GL(2,2)\) in each channel, verify preservation of the two sectors under
\(G_\perp\), and verify that J sends R outside itself. They certify this
finite coordinate construction only; they do not certify a matrix inertia.

## 7. Evidence ledger

| Claim | Status | Reason |
|---|---|---|
| The four listed states form R | **EXACT_CERTIFICATE** | Exhaustive finite enumeration |
| The complement has 60 states | **EXACT_CERTIFICATE** | Exhaustive finite enumeration |
| \(G_\perp\) preserves R and T | **PROVED** | Invertible linear maps preserve zero/nonzero |
| Global complement J does not preserve R | **PROVED** | Direct coordinate calculation |
| T carries a specified rotation representation | **OPEN** | No such representation defined |
| Q6 states index the 1720 matrix | **OPEN** | No index map or source matrix recovered |
| Schur reduction simplifies the 1720 inertia | **CONDITIONAL / OPEN** | Requires the matrix blocks and nonsingular A |

## Change log

- 2026-12-30: Initial formal definition; explicitly separates finite Q6
  certificates from the unestablished Q6-to-inertia bridge.

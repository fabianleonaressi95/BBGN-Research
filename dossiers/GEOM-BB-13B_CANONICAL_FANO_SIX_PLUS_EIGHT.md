# GEOM-BB-13B — Canonical 6+8 decomposition of the seven Fano phase planes

**Parent:** GEOM-BB-13 / PR #115.  
**Dependency:** GEOM-BB-13A local augmentation planes; Fano–Heawood incidence geometry.  
**Status:** PROVED by an exact rational argument; finite audit supplied.

## Main theorem

Let \(P\) and \(\mathcal L\) be the seven points and seven lines of \(PG(2,2)\). Each line contains three points, and each point belongs to three lines. Set
\[
W=\bigoplus_{L\in\mathcal L}E_L,\qquad
E_L=\{(x_p)_{p\in L}:\sum_{p\in L}x_p=0\}.
\]
Equivalently, \(W\) is the space of real functions \(f(p,L)\) on the 21 incident flags satisfying
\[
\sum_{p\in L}f(p,L)=0\quad(L\in\mathcal L).
\]
Thus \(\dim W=14\). The group \(G=GL(3,2)\) acts by transporting flags and preserves \(W\) and its standard inner product.

Let
\[
A_P=\{y\in\mathbb R^P:\sum_{p\in P}y_p=0\},
\]
the canonical six-dimensional augmentation representation on Fano points.

## Incidence contraction

Define
\[
T:W\longrightarrow A_P,\qquad (Tf)(p)=\sum_{L\ni p}f(p,L).
\]
It is well-defined because the sum over all points equals the sum of the zero-sum blocks over all lines. It is \(G\)-equivariant because it is defined solely by incidence.

For \(y\in A_P\), its adjoint is
\[
(T^*y)(p,L)=y_p-\frac13\sum_{q\in L}y_q.
\]
For a fixed point \(p\), three lines contain \(p\), and each other point \(q\ne p\) occurs with \(p\) on exactly one of them. Therefore
\[
\begin{aligned}
(TT^*y)(p)
&=\sum_{L\ni p}\left(y_p-\frac13\sum_{q\in L}y_q\right)\\
&=3y_p-\frac13\left(3y_p+\sum_{q\ne p}y_q\right)\\
&=\frac73y_p,
\end{aligned}
\]
using \(\sum_qy_q=0\). Hence
\[
\boxed{TT^*=\frac73 I_{A_P}.}
\]
So \(T\) is surjective, \(T^*\) is injective, and \(\operatorname{rank}T=6\).

## Canonical orthogonal splitting

The operator
\[
\Pi_6=\frac37T^*T
\]
is the self-adjoint idempotent on \(W\) projecting onto \(V_6=\operatorname{im}T^*\). Its orthogonal complement inside \(W\) is
\[
V_8=\ker T,\qquad \Pi_8=P_W-\Pi_6,
\]
where \(P_W\) is the orthogonal projector from the 21-dimensional flag space onto the 14-dimensional balanced subspace \(W\). Thus
\[
\boxed{W=V_6\oplus V_8,\qquad \dim V_6=6,\quad\dim V_8=8.}
\]
Both summands are \(GL(3,2)\)-invariant. This is canonical: no line, point, cyclic orientation, or arbitrary triple is selected. The projector is intrinsic and rational.

## Representation-theoretic cross-check

The 21 flags are the edges of the Heawood incidence graph. The point permutation module is \(1\oplus 6\), and the flag permutation module decomposes as \(1\oplus2\cdot6\oplus8\). Since the line permutation module is \(1\oplus6\), its orthogonal complement in the flag module is \(W\cong6\oplus8\). This character-theoretic identity is a cross-check; the incidence proof above does not depend on character tables.

## Exact certificate and claim ledger

The accompanying standard-library Python audit uses fractions.Fraction and checks:
- seven lines, 21 flags, and rank(P_W)=14;
- \(TT^*=(7/3)C_P\) on \(\mathbb R^7\), hence \((7/3)I\) on \(A_P\);
- \(\Pi_6\) and \(\Pi_8=P_W-\Pi_6\) are symmetric idempotents;
- \(\Pi_6\Pi_8=0\), with exact ranks 6 and 8.

**PROVED:** canonical \(GL(3,2)\)-equivariant \(6+8\) splitting of the 14-dimensional Fano phase module.  
**EXACT_CERTIFICATE:** rational matrix identities and ranks.  
**OPEN:** identifying \(V_6\) with the previously constructed six Q6/Majorana axes requires an additional specified intertwiner; dimension matching alone is not that identification. A lift to \(Cl(6)\), a Maxwell helicity map, and a quaternionic \(Sp(1)\) connection remain open.

## References

- J. W. P. Hirschfeld, *Projective Geometries over Finite Fields*, 2nd ed., Oxford University Press, 1998.
- D. R. Hughes and F. C. Piper, *Projective Planes*, Springer, 1973.
- J. L. Gross and T. W. Tucker, *Topological Graph Theory*, Wiley, 1987.
- Jackson Walters, [Representations of finite general linear groups](https://github.com/jacksonwalters/finite-general-linear-reps) — includes the Fano building and its 8-dimensional Steinberg representation.
- [Character table of \(GL_3(2)\)](https://www.maths.bristol.ac.uk/~matyd/GroupNames/163/GL%283%2C2%29.html) — irreducible dimensions \(1,3,3,6,7,8\).

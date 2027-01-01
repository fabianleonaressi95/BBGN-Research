# GEOM-BB-13B — Canonical 6+8 decomposition of the seven Fano phase planes

**Parent:** GEOM-BB-13 / PR #115.  
**Dependency:** GEOM-BB-13A local augmentation planes; Fano–Heawood incidence geometry.  
**Status:** PROVED (exact rational argument); finite audit supplied.  
**Main result:** The 14-dimensional direct sum of the seven local phase planes has a canonical, orthogonal, (GL(3,2))-equivariant decomposition (14=6+8). The six-dimensional summand is selected by incidence, not by choosing three lines.

## 1. The global module as balanced flag functions

Let (P) and (mathcal L) be the seven points and seven lines of (PG(2,2)). Each line contains three points, and each point belongs to three lines. Define
[
W=igoplus_{Linmathcal L}E_L,qquad
E_L={(x_p)_{pin L}:sum_{pin L}x_p=0}.
]
Equivalently, (W) is the space of real functions (f(p,L)) on the 21 incident flags satisfying
[
sum_{pin L}f(p,L)=0quad(Linmathcal L).
]
Thus (dim W=7(3-1)=14). The group (G=GL(3,2)) acts by transporting flags and preserves (W) and its standard inner product.

Let
[
A_P={yinmathbb R^P:sum_{pin P}y_p=0},
]
the canonical six-dimensional augmentation representation on Fano points.

## 2. Incidence contraction

Define the incidence contraction
[
T:Wlongrightarrow A_P,qquad
(Tf)(p)=sum_{L
i p}f(p,L).
]
It is well-defined because
[
sum_{pin P}(Tf)(p)=sum_{Linmathcal L}sum_{pin L}f(p,L)=0.
]
It is (G)-equivariant because it is defined solely by incidence.

For (yin A_P), its adjoint is
[
(T^*y)(p,L)=y_p-rac13sum_{qin L}y_q.
]
This lies in (W) by construction.

## 3. Exact scalar identity

For fixed (p), exactly three lines contain (p). Each other point (q
e p) lies with (p) on exactly one of those lines. Therefore
[
egin{aligned}
(TT^*y)(p)
&=sum_{L
i p}left(y_p-rac13sum_{qin L}y_qight)\
&=3y_p-rac13left(3y_p+sum_{q
e p}y_qight)\
&=3y_p-rac13(3y_p-y_p)\
&=rac73y_p,
end{aligned}
]
where (sum_qy_q=0) was used. Hence
[
oxed{TT^*=rac73 I_{A_P}.}
]
This proves that (T) is surjective, (T^*) is injective, and (operatorname{rank}T=6).

## 4. Canonical orthogonal splitting

Since (TT^*=(7/3)I), the operator
[
Pi_6=rac37T^*T:W	o W
]
is a self-adjoint idempotent. Consequently
[
V_6=operatorname{im}T^*,qquad V_8=ker T
]
are orthogonal (G)-invariant subspaces and
[
oxed{W=V_6oplus V_8,qquad dim V_6=6,quaddim V_8=8.}
]
The six-dimensional carrier is canonical: it is the image of the adjoint of the incidence contraction. No line, point, cyclic orientation, or arbitrary triple is selected.

More explicitly, (V_6) is the unique copy of the point-augmentation module embedded in (W) by the incidence adjoint. The orthogonal projector (Pi_6) is intrinsic and rational.

## 5. Relation to Heawood and representation theory

The 21 flags are the edges of the Heawood incidence graph. The decomposition above is the balanced-edge submodule (zero sum at each line) split by the opposite incidence contraction (sum at each point). It is compatible with the standard representation-theoretic data for (GL(3,2)): the point permutation module is (1\oplus 6), while the flag permutation module is (1\oplus2\cdot6\oplus8). Removing the line permutation module (1\oplus6) leaves (W\cong6\oplus8).

This character-theoretic identity is a cross-check; the proof above does not depend on character tables.

## 6. Exact certificate and claim ledger

The accompanying standard-library Python audit constructs the seven Fano lines and all 21 flags, builds the rational matrices (T,T^*), and checks:
- (dim W=14), (dim A_P=6);
- (TT^*=(7/3)I_6) entry by entry using `fractions.Fraction`;
- (Pi_6=(3/7)T^*T) is symmetric and idempotent;
- (operatorname{rank}Pi_6=6), (operatorname{rank}(I-Pi_6)=8);
- the incidence-defined maps commute with the induced (GL(3,2)) action on a generating set (and the construction is intrinsically equivariant).

**PROVED:** canonical (GL(3,2))-equivariant (6+8) splitting of the 14-dimensional Fano phase module.  
**EXACT_CERTIFICATE:** rational matrix identities and ranks.  
**OPEN:** identifying (V_6) with the previously constructed six Q6/Majorana axes requires an additional specified intertwiner; the dimension match alone is not that identification. A lift to (Cl(6)), a Maxwell helicity map, and a quaternionic (Sp(1)) connection remain open.

## 7. References

- J. W. P. Hirschfeld, *Projective Geometries over Finite Fields*, 2nd ed., Oxford University Press, 1998 — (PG(2,2)), incidence and collineations.
- D. R. Hughes and F. C. Piper, *Projective Planes*, Springer, 1973 — finite projective-plane incidence.
- J. L. Gross and T. W. Tucker, *Topological Graph Theory*, Wiley, 1987 — incidence graphs and embeddings.
- Jackson Walters, [Representations of finite general linear groups](https://github.com/jacksonwalters/finite-general-linear-reps) — computational representation theory of (GL_3(mathbb F_q)), including the Fano building and its 8-dimensional Steinberg representation.
- [Character table of (GL_3(2))](https://www.maths.bristol.ac.uk/~matyd/GroupNames/163/GL%283%2C2%29.html) — irreducible dimensions (1,3,3,6,7,8).

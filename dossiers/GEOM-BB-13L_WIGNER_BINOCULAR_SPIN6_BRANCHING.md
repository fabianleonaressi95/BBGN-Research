# GEOM-BB-13L — Wigner SU(2), binocular Spin(6), and the Fock branching obstruction

**Parent:** GEOM-BB-13G/H/I/J/K.  
**Fixed carrier:** \(V_6=V_L\oplus V_R\), with the ordered Majorana triplets \((\gamma_1,\gamma_2,\gamma_3)\) and \((\gamma_4,\gamma_5,\gamma_6)\).  
**Question:** Can the momentum-dependent Wigner \(SU(2)\) of GEOM-BB-13K act on the two Majorana triplets and simultaneously realize physical half-integer spin on the Q6 Fock module?

## 1. The two commuting rotation factors

Let \(w\in SU(2)\), and let
\[
\pi:SU(2)\longrightarrow SO(3),\qquad
\pi(w)v= wvw^{-1}
\]
be the adjoint/vector rotation (identify \(\mathbb R^3\) with imaginary quaternions). The ordered six-dimensional carrier admits the block action
\[
\rho(w_L,w_R)=\operatorname{diag}(\pi(w_L),\pi(w_R))
\in SO(6).
\]
The two factors commute. This is precisely the finite group action underlying the independent left/right triplet rotations in GEOM-BB-13G/H.

Because \(SU(2)_L\times SU(2)_R\) is simply connected, \(\rho\) has a unique lift
\[
\widetilde\rho:SU(2)_L\times SU(2)_R\to Spin(6)
\]
once the identity is fixed. It induces an action on each chiral spin module \(S^+,S^-\), each of complex dimension four, and on the Dirac/Fock module \(S=S^+\oplus S^-\), dimension eight.

## 2. Exact branching rule of the two chiral Fock spinors

Choose three orthogonal rotation planes in \(\mathbb R^6\). A maximal-torus element in the two triplets has plane angles
\[
(\alpha,\beta,0),
\]
where \(\alpha\) is the left-triplet rotation angle and \(\beta\) the right-triplet angle. The weights of either half-spin representation of \(Spin(6)\) are the four appropriate sign choices
\[
\frac12(\pm\alpha\pm\beta\pm0).
\]
For either chirality, the resulting four weights are
\[
\frac{\alpha+\beta}{2},\quad
\frac{\alpha-\beta}{2},\quad
\frac{-\alpha+\beta}{2},\quad
-\frac{\alpha+\beta}{2}.
\]
These are exactly the weights of the tensor product of the two fundamental doublets. Consequently,
\[
\boxed{S^+\big|_{SU(2)_L\times SU(2)_R}
\cong (\mathbf2,\mathbf2),\qquad
S^-\big|_{SU(2)_L\times SU(2)_R}
\cong (\mathbf2,\mathbf2).}
\]
The two chiral modules are equivalent as representations of this particular subgroup; chirality remains a distinct Spin(6) label.

This is the key branching identity. It is not a numerical fit: it follows from the Spin(6) half-spin weights.

### Independent check from the vector representation

Under the exceptional isomorphism \(Spin(6)\cong SU(4)\), the complex six-dimensional vector representation is \(\Lambda^2\mathbf4\). For the subgroup at hand, the chiral spinor \(\mathbf4\) restricts as \((\mathbf2,\mathbf2)\). The standard exterior-square identity gives
\[
\begin{aligned}
\Lambda^2(\mathbf2\otimes\mathbf2)
&\cong
(\operatorname{Sym}^2\mathbf2\otimes\Lambda^2\mathbf2)
\oplus
(\Lambda^2\mathbf2\otimes\operatorname{Sym}^2\mathbf2)\\
&\cong (\mathbf3,\mathbf1)\oplus(\mathbf1,\mathbf3).
\end{aligned}
\]
This recovers exactly the two ordered three-dimensional vector factors. It independently confirms that the subgroup embedding is the one relevant to the two Majorana triplets, not merely a coincidentally matching list of torus weights.

## 3. Diagonal binocular action: integer spin only

Restrict to the diagonal subgroup
\[
\Delta SU(2)=\{(w,w):w\in SU(2)\}.
\]
The Clebsch–Gordan rule gives
\[
\boxed{\mathbf2\otimes\mathbf2
=\mathbf3\oplus\mathbf1.}
\]
Thus each chiral Q6 spinor branches as
\[
S^+|_{\Delta SU(2)}\cong\mathbf3\oplus\mathbf1,
\qquad
S^-|_{\Delta SU(2)}\cong\mathbf3\oplus\mathbf1.
\]
The full eight-dimensional Fock/Dirac module therefore has
\[
\boxed{S|_{\Delta SU(2)}
\cong 2\,\mathbf3\oplus2\,\mathbf1.}
\]
There are no doublets and no half-integer-spin sectors in this diagonal restriction.

The same fact is visible at the centre. The central element \((-I,-I)\) acts trivially on \((\mathbf2,\mathbf2)\), so the spinor representation factors through the diagonal \(SO(3)\). Equivalently, a 2π rotation in each vector triplet contributes two minus signs to the Spin(6) lift, which cancel.

**Consequence:** the already established common binocular rotation \(\operatorname{diag}(R,R)\) is geometrically valid on the six Majorana generators, but its canonical Spin(6) action cannot by itself be identified with the half-integer Wigner spin representation of a massive spin-1/2 particle.

## 4. One-triplet Wigner action: half-integer sectors do occur

Instead restrict to one factor, for example
\[
SU(2)_L\ni w\longmapsto\widetilde\rho(w,I).
\]
Then
\[
\boxed{(\mathbf2,\mathbf2)|_{SU(2)_L}
=2\,\mathbf2.}
\]
The same holds for \(SU(2)_R\). Hence each chiral spinor is two copies of a spin-1/2 doublet under a one-triplet action, and the full Fock module is four doublets.

At the centre,
\[
\widetilde\rho(-I,I)=-1\in Spin(6)
\]
on spinors, while
\[
\widetilde\rho(-I,-I)=+1.
\]
This is the exact centre test distinguishing the one-eye and binocular-diagonal embeddings.

This does **not** prove that one eye alone is the physical observer, nor that the unused triplet is physically inert. It proves the representation-theoretic alternative: a half-integer Wigner doublet can be carried by a one-factor action, whereas the diagonal two-triplet action has only integer-spin sectors.

## 5. The commutative diagram and the correct location of Wigner SU(2)

For a massive momentum, GEOM-BB-13K constructs
\[
w(\Lambda,u)=b(\Lambda u)^{-1}A_\Lambda b(u)\in SU(2).
\]
This is a momentum-dependent little-group element. Its physical spin-\(j\) action is \(D^{(j)}(w)\).

There are now two candidate maps into the Q6 Fock space:
\[
\begin{array}{ccc}
SU(2)_{W} & \xrightarrow{\ w\mapsto(w,w)\ } &
SU(2)_L\times SU(2)_R\\
\Big\downarrow D^{(1/2)} && \Big\downarrow\widetilde\rho\\
\mathbb C^2 & \qquad\qquad & Spin(6)\curvearrowright S^\pm
\end{array}
\]
and
\[
\begin{array}{ccc}
SU(2)_{W} & \xrightarrow{\ w\mapsto(w,I)\ } &
SU(2)_L\times SU(2)_R\\
\Big\downarrow D^{(1/2)} && \Big\downarrow\widetilde\rho\\
\mathbb C^2 & \qquad\qquad & Spin(6)\curvearrowright S^\pm.
\end{array}
\]
The first diagram has a target decomposition \(\mathbf3\oplus\mathbf1\), so it cannot contain a Wigner doublet. The second has target \(2\mathbf2\), so it can contain a doublet, with multiplicity two. To obtain an actual intertwiner one must choose a multiplicity line (or another physically defined selection rule); the Clifford algebra alone does not choose it.

A useful invariant formulation is the centre:
- physical spin-\(1/2\): \(D^{(1/2)}(-I)=-I\);
- diagonal binocular Fock action: \(\widetilde\rho(-I,-I)=+I\);
- one-factor Fock action: \(\widetilde\rho(-I,I)=-I\).

No unitary intertwiner can identify representations on which the same central element acts by opposite scalars.

## 6. What this says about two eyes and relative orientation

The binocular relative orientation \(Q_{\rm bin}=R_L^{-1}R_R\) from GEOM-BB-13G is unchanged by a common rotation. It is an observer-frame invariant, not itself the Wigner little-group element. The latter depends on momentum and on the chosen standard boosts.

A possible future construction may couple the Wigner element to one factor and use the other factor to encode relative binocular orientation. But that requires an explicit action on the multiplicity space and a physical rule for how the two channels are compared. It must not be inserted by hand as an identification.

The decomposition \((\mathbf2,\mathbf2)\) gives a natural four-dimensional complex carrier on each chirality; under the diagonal it splits into symmetric and antisymmetric parts:
\[
\operatorname{Sym}^2\mathbf2=\mathbf3,
\qquad
\Lambda^2\mathbf2=\mathbf1.
\]
The singlet is the invariant antisymmetric tensor \(\varepsilon\). This is a representation-theoretic splitting, not yet a model of stereoscopic perception or a physical qubit.

## 7. Exact certificate and limitations

The accompanying audit uses integer weight tuples and exact centre signs to verify:
- each chiral weight multiset for \((\alpha,\beta,0)\);
- restriction to the diagonal gives weights \((+1,0,0,-1)\), i.e. \(\mathbf3\oplus\mathbf1\);
- restriction to one factor gives two copies of weights \((+1/2,-1/2)\);
- diagonal centre acts as +1, one-factor centre as -1;
- dimension counts agree for each chirality and for the eight-dimensional Dirac/Fock module.

The audit is an exact finite verification of the weight and centre bookkeeping. The branching theorem itself is proved by the standard Spin(6) weight construction and the Clebsch–Gordan rule.

## 8. Claim ledger

| Claim | Status |
|---|---|
| Unique lift of \(SU(2)_L\times SU(2)_R\) to Spin(6) | PROVED |
| Chiral restriction \((\mathbf2,\mathbf2)\) | PROVED |
| Diagonal restriction \(\mathbf3\oplus\mathbf1\) per chirality | PROVED |
| Full Fock restriction \(2\mathbf3\oplus2\mathbf1\) diagonally | PROVED |
| One-factor restriction \(2\mathbf2\) per chirality | PROVED |
| Centre obstruction to diagonal spin-1/2 intertwiner | PROVED |
| Exact weight/centre audit | EXACT_CERTIFICATE |
| Physical assignment of Wigner SU(2) to one ocular factor | OPEN |
| Canonical multiplicity-line selection / physical intertwiner | OPEN |
| Coupling to \(Q_{\rm bin}\), Fano/Singer transport, and BBGN torsion | OPEN |

## 9. Literature

1. S. Weinberg, *The Quantum Theory of Fields*, Vol. I, Chapter 2: induced representations, standard boosts, and Wigner rotations.
2. R. F. Streater and A. S. Wightman, *PCT, Spin and Statistics, and All That*: spin representations and the double cover of the rotation group.
3. B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, sections on Spin groups, weights, and highest-weight representations.
4. Wigner little-group construction and standard-boost dependence: https://www.epfl.ch/labs/lptp/wp-content/uploads/2022/05/NewQFTLectureNotes.pdf
5. Explicit account of Wigner rotations and the momentum-dependent spin action: https://iopscience.iop.org/article/10.1088/1751-8121/ac2548
6. The SU(2) centre criterion for integer versus half-integer representations: https://matfiz.github.io/lie-grupes/en/lectures/13/

The sources support the standard Wigner and representation-theoretic background. The Q6 branching, centre obstruction, and binocular interpretation are derived explicitly here.

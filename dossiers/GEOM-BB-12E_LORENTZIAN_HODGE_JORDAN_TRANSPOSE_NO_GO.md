# GEOM-BB-12E — Lorentzian Hodge operator, Jordan transpose, and the OCF dimension audit

**Repository:** \`fabianleonaressi95/BBGN-Research\`  
**Branch:** \`geom/mobiusons-polariton-fluids-lorentzian-tetrads\`  
**Source under audit:** E. J. Brändas, “Source-free Maxwell’s equations from a nilpotent Jordan operator algebra”, *Academia Quantum* 3(4) (2026), DOI [10.20935/AcadQuant8534](https://doi.org/10.20935/AcadQuant8534).  
**Status vocabulary:** PROVED / DISPROVED / OPEN.  
**Scope:** construct the actual Lorentzian Hodge operator; test whether the paper's transpose operation can represent it; keep AJM, OCF, four-potential and bivector dimensions separate.

## 1. Main result

The Lorentzian Hodge operator on real two-forms in four dimensions is a real-linear endomorphism
\[
\star_g:\Lambda^2T^*M\longrightarrow\Lambda^2T^*M,
\qquad \star_g^2=-I.
\]
It is defined by the metric and orientation, not by a matrix transpose.

For the OCF chain \(N:x_1\mapsto x_2\mapsto x_3\mapsto0\), transposition is an involution:
\[
(N^T)^T=N,\qquad \tau^2=I.
\]
Consequently, there is a strict obstruction:

> **No-go theorem.** Let \(W\) be a real or complex vector space of matrices invariant under transpose, and let \(\Phi:W\to\Lambda^2T^*M\) be linear. If
> \[
> \Phi(X^T)=\star_g\Phi(X)\quad\text{for every }X\in W,
> \]
> then \(\Phi=0\).

**Proof.** Apply the proposed identity twice:
\[
\Phi(X)=\Phi((X^T)^T)=\star_g\Phi(X^T)
=\star_g^2\Phi(X)=-\Phi(X).
\]
Thus \(2\Phi(X)=0\), hence \(\Phi(X)=0\) over characteristic zero. \(\square\)

The result applies in particular to \(W=\operatorname{span}\{N,N^T\}\), which is transpose-invariant. If the paper's \(J,J^T\) are instead identified as the same complex-symmetric operator, the obstruction is even more immediate: a nonzero real two-form cannot satisfy \(\star F=F\), since applying \(\star\) again gives \(F=-F\).

Therefore the proposed literal identification “transpose = Lorentzian Hodge star” is **DISPROVED** as a linear intertwining relation on a transpose-stable space. This does not rule out a different, explicitly constructed map from a *larger* AJM/OCF structure to bivectors; that alternative remains **OPEN**.

## 2. Source-faithful dimension ledger

The Brändas paper explicitly distinguishes the following objects:

| Object in the paper | Dimension | Meaning in the source |
|---|---:|---|
| Intrinsic AJM block at \(J=1\) | \(n=J+1=2\) | One intrinsic Jordan transition |
| OCF orientational projection at \(J=1\) | \(2J+1=3\) | Three orientational states \(x_1,x_2,x_3\) |
| Projected electromagnetic potential \(A_\mu=(\phi,\mathbf A)\) | \(1+3=4\) | One scalar/time component and three spatial components |
| Real electromagnetic bivector \(F\) in 4D | \(\binom42=6\) | Six independent components, conventionally three electric and three magnetic |

The paper gives the OCF action
\[
N x_1=x_2,\qquad N x_2=x_3,\qquad Nx_3=0,
\]
with \(N^3=0\), \(N^2\ne0\), and the dyadic steps
\[
a_+=|x_2\rangle\langle x_1|,\qquad
a_-=|x_3\rangle\langle x_2|,\qquad N=a_++a_-.
\]
In the displayed ordered basis, one convention for its matrix is
\[
N=\begin{pmatrix}0&0&0\\1&0&0\\0&1&0\end{pmatrix};
\]
the transposed convention is equally possible depending on whether basis vectors are represented as columns or rows. The transpose remains an involution in either convention.

The paper then identifies the projected \(1+3\) coefficients with \(A_\mu\) and defines
\[
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu.
\]
These statements do not supply a six-dimensional real bivector space from the three-dimensional OCF state space. A linear map from a three-dimensional real space into a six-dimensional one can have image of dimension at most three; it cannot be an isomorphism onto all electromagnetic bivectors.

A complex three-dimensional sector *can* occur after complexification of the six-dimensional bivector space (the self-dual or anti-self-dual sector). But that construction requires the Lorentzian Hodge operator first; it is not furnished by the real OCF chain or by transpose alone.

## 3. Construct the Lorentzian Hodge star explicitly

Fix an oriented orthonormal coframe \((e^0,e^1,e^2,e^3)\) with
\[
g=-(e^0)^2+(e^1)^2+(e^2)^2+(e^3)^2,
\qquad
\mathrm{vol}_g=e^0\wedge e^1\wedge e^2\wedge e^3.
\]
Use the ordered basis of two-forms
\[
\begin{aligned}
E_1&=e^0\wedge e^1,& B_1&=e^2\wedge e^3,\\
E_2&=e^0\wedge e^2,& B_2&=e^3\wedge e^1,\\
E_3&=e^0\wedge e^3,& B_3&=e^1\wedge e^2.
\end{aligned}
\]
The Hodge star is defined by
\[
\alpha\wedge\star_g\beta=\langle\alpha,\beta\rangle_g\,\mathrm{vol}_g.
\]
For this signature and orientation, direct evaluation gives
\[
\star_g E_i=-B_i,\qquad \star_g B_i=E_i\quad(i=1,2,3).
\]
In the ordered basis \((E_1,E_2,E_3,B_1,B_2,B_3)\), its matrix is
\[
[\star_g]=
\begin{pmatrix}
0&I_3\\
-I_3&0
\end{pmatrix},
\qquad
[\star_g]^2=
\begin{pmatrix}
-I_3&0\\
0&-I_3
\end{pmatrix}
=-I_6.
\]
This is the required real six-dimensional structure. Reversing the orientation changes \(\star_g\) to \(-\star_g\), but leaves \(\star_g^2=-I_6\).

**Convention check.** The signs above use signature \((-+++)\), orientation \(e^0e^1e^2e^3\), and the stated \(B_i\) ordering. Other signature/orientation conventions can change the displayed signs, but not the Lorentzian two-form identity \(\star^2=-I\).

## 4. Why transpose cannot be the Hodge matrix

There are three separate obstructions.

### 4.1 Square obstruction

Transpose has square \(+I\); Lorentzian Hodge on two-forms has square \(-I\). The no-go theorem in §1 makes this a direct contradiction for any linear map intertwining them on a transpose-stable domain.

### 4.2 Dimension and type obstruction

- \(N\) is an endomorphism of a three-dimensional OCF state space.
- \(N^T\) is another endomorphism of that same three-dimensional space.
- \(\star_g\) is an endomorphism of the six-dimensional space \(\Lambda^2T^*M\).
- The potential \(A\) is a one-form (four components in a local spacetime frame); \(F=dA\) is a two-form (six independent components).

No canonical identification follows from these dimensions or types. In particular, the four components of \(A_\mu\) are not the six components of \(F_{\mu\nu}\).

### 4.3 Metric/orientation obstruction

The Hodge operator changes when the metric or orientation changes. Matrix transpose is defined from a chosen matrix representation and does not encode either datum. To identify an algebraic operator with \(\star_g\), one must specify a bundle map and prove that it intertwines the metric- and orientation-dependent Hodge action.

The paper's statement in §3.2 that transpose-related AJM realizations \(J,J^T\) correspond to complementary structures \(F,\star F\) is therefore a proposed identification, not a derivation of the Hodge operator. The displayed source does not define the required six-dimensional map, metric, orientation, or intertwining identity.

## 5. The correct complex chiral decomposition

Since \(\star_g^2=-I\), the real space of two-forms has no nonzero real eigenvectors of \(\star_g\) with eigenvalues \(+1\) or \(-1\). After complexification,
\[
\Lambda^2T^*M\otimes\mathbb C
=\Lambda^2_+\oplus\Lambda^2_-,
\]
where
\[
\Lambda^2_\pm=\{F:\star_gF=\pm iF\}.
\]
The projectors are
\[
P_\pm=\frac12(I\mp i\star_g).
\]
Each eigenspace has complex dimension three. This is the legitimate way in which a three-dimensional complex sector appears in four-dimensional Lorentzian bivector geometry.

The complex chiral split is compatible with the familiar decomposition of the complexified Lorentz bivector representation into two three-dimensional chiral sectors (often denoted \((1,0)\) and \((0,1)\)). It is not the same thing as the paper's real three-state OCF chain. A valid OCF-to-chiral-sector construction would still need:
1. a specified complex vector space and complex structure;
2. a specified \(SO(1,3)\) or \(\mathrm{Spin}(1,3)\) action;
3. explicit generators and their commutation relations;
4. an intertwiner into \(\Lambda^2_\pm\);
5. compatibility with the metric, orientation and reality condition.

None of these follows from \(N^3=0\) alone.

## 6. What additional BBGN structure could work

A valid construction should proceed from the Lorentzian tetrad, not from transpose.

Let \(e^I\) be a nondegenerate Lorentzian coframe and \(\eta_{IJ}=\mathrm{diag}(-1,1,1,1)\). Define
\[
g=\eta_{IJ}e^I\otimes e^J,\qquad
\mathrm{vol}_e=e^0\wedge e^1\wedge e^2\wedge e^3.
\]
These data determine \(\star_e\) on bivectors. A field-strength two-form can then be expanded as
\[
F=\sum_{i=1}^3(\mathsf E_i\,\mathcal E_i+\mathsf B_i\,\mathcal B_i),
\]
where \(\mathcal E_i=e^0\wedge e^i\), \(\mathcal B_1=e^2\wedge e^3\), \(\mathcal B_2=e^3\wedge e^1\), \(\mathcal B_3=e^1\wedge e^2\), and the coefficients \(\mathsf E_i,\mathsf B_i\) are the six real field components. This notation keeps the basis bivectors distinct from their coefficients. The action of \(\star_e\) is the explicit six-by-six matrix already computed.

Only after this construction should one ask whether the BBGN/Q6 data provide:
- a six-dimensional real coefficient module carrying the bivector representation;
- a Q6 cochain map into that module;
- a metric-compatible and orientation-compatible intertwiner;
- a discrete Hodge operator \(H\) satisfying \(H^2=-I\) on degree-two cochains (or a clearly specified approximation/projection);
- covariance under the relevant Lorentz/tetrad transformations.

A block operator
\[
K=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix}
\]
on a doubled three-dimensional space has \(K^2=-I_6\), so it is a possible *algebraic complex structure*. But it becomes the physical Hodge star only if the two three-dimensional blocks are identified with the electric and magnetic bivector subspaces using the Lorentzian tetrad and orientation, and the identification is shown to transform correctly. Merely writing this block matrix beside \(N,N^T\) would not establish that result.

Keep the following connections distinct until explicit maps are proved:
- electromagnetic \(U(1)\) connection \(A\);
- Lorentz/spin connection \(\omega\);
- affine/Q6 transport connection;
- the induced Hodge operator on spacetime forms.

## 7. Consequence for Maxwell's equations

For \(F=dA\), the identity
\[
dF=d^2A=0
\]
is automatic and yields the homogeneous Maxwell equations. It does not imply
\[
d\star_gF=0.
\]
The latter is the independent source-free field equation; for example, it follows from varying
\[
S[A;g]=-\frac12\int_M F\wedge\star_gF
\]
with respect to \(A\), with compactly supported variations and fixed metric.

Thus the new Hodge calculation does not repair the missing Maxwell equation in the Brändas derivation. It makes the missing data precise: the paper must provide a nonzero six-dimensional Lorentzian bivector module and its metric/orientation-compatible Hodge map, plus a valid dynamical or variational argument for \(d\star_gF=0\).

## 8. Result ledger

| Statement | Status | Reason |
|---|---|---|
| Lorentzian 4D Hodge star maps real 2-forms to real 2-forms and squares to \(-I\) | **PROVED** | Signature \((-+++)\), metric and orientation |
| Hodge matrix in the \((E_i,B_i)\) basis is \(\begin{psmallmatrix}0&I\\-I&0\end{psmallmatrix}\) | **PROVED** | Direct coframe computation |
| Transpose can linearly intertwine with Lorentzian Hodge on a transpose-stable space | **DISPROVED** | Applying the relation twice gives \(\Phi=-\Phi\) |
| Real 3D OCF chain alone is the full real bivector module | **DISPROVED** | Dimension \(3\) versus \(6\) |
| Complex 3D OCF sector can be identified with one chiral bivector sector | **OPEN** | Requires complex structure, Lorentz representation and intertwiner |
| A doubled \(3+3\) module can carry a complex structure with square \(-I\) | **PROVED** | Explicit block matrix \(K\) |
| That doubled module is already the physical Hodge star | **NOT ESTABLISHED** | Needs tetrad/orientation identification and covariance |
| Brändas's displayed \(F=dA\) implies \(d\star_gF=0\) | **DISPROVED** | Counterexamples in GEOM-BB-12D |

## 9. Next proof obligations

1. **Tetrad realization:** specify the BBGN tetrad/coframe, signature and orientation, then compute its induced \(\star_e\) on the six-dimensional field module.
2. **Representation:** construct the Lorentz generators on the proposed six-dimensional module and verify the bivector commutators; identify the two complex chiral sectors.
3. **Q6 comparison:** define the degree-two cochain module, discrete Hodge map, inner product and boundary conditions. Test \(H^2=-I\) exactly on the intended subspace.
4. **Dynamics:** derive \(d\star_eF=0\) from a stated action or an independently justified algebraic constraint, and explicitly show that the two counterexamples in GEOM-BB-12D are excluded.
5. **Only then** revise the Pellis and Rizzo work packages with demonstrated constructions rather than open-ended requests.

## 10. References

1. E. J. Brändas, “Source-free Maxwell’s equations from a nilpotent Jordan operator algebra”, *Academia Quantum* 3(4) (2026), DOI [10.20935/AcadQuant8534](https://doi.org/10.20935/AcadQuant8534), especially §§2.1.1, 3.1–3.5, pp. 6–14.
2. K. Krasnov, *Formulations of General Relativity: Gravity, Spinors and Differential Forms*, Cambridge University Press, §5.1, for the four-dimensional Hodge operator, Lorentzian \(\star^2=-1\) on two-forms, and complex self-dual/anti-self-dual decomposition.
3. E. Glass and J. Kress, “The algebra of bivectors and the Lorentz group”, *Journal of Mathematical Physics* 40 (1999), for the bivector inner product, Hodge operator and Lorentz bivector algebra.
4. O. Lechtenfeld and G. Picanço, *Aspects of Classical Physics — Tutorial 1: Maxwell’s equations with differential forms*, University of Hannover (2021), for the differential-form Maxwell pair and the distinction between \(dF=0\) and the metric-dependent co-closed equation.

## Change log

- 2026-12-31: constructed the Lorentzian Hodge matrix explicitly; proved the transpose/Hodge no-go theorem; separated the AJM, OCF, potential and bivector dimensions; identified the legitimate complex chiral three-dimensional sectors and the additional BBGN/Q6 data required.

# GEOM-BB-12D — Independent mathematical audit of Brändas's source-free Maxwell derivation

**Source:** E. J. Brändas, “Source-free Maxwell’s equations from a nilpotent Jordan operator algebra”, *Academia Quantum* 3(4) (2026), DOI [10.20935/AcadQuant8534](https://doi.org/10.20935/AcadQuant8534).  
**Purpose:** establish which implications in the paper follow mathematically from its displayed definitions, and identify the first false/unjustified inference.  
**Status:** exact counterexamples and standard identities below are established independently; no claim is made about the author's unpublished intended construction.

## 1. Executive result

The paper's displayed definition
\[
F=dA,\qquad F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu
\]
does establish
\[
dF=d^2A=0,
\]
i.e. the homogeneous Maxwell equations.

It does **not** establish the inhomogeneous vacuum equation
\[
d\star_gF=0.
\]
The paper's Section 3.4 moves from the potential definitions to all four vacuum Maxwell equations, including \(\nabla\cdot E=0\), without deriving the required additional constraint. Two elementary exact counterexamples, using smooth polynomial potentials on Minkowski space, satisfy the paper's potential definitions and homogeneous identities but violate one of the inhomogeneous equations.

This is not a small missing algebraic detail: it is the decisive logical gap in the claimed derivation. The result is:

- **PROVED:** the displayed potential construction yields the homogeneous Maxwell pair.
- **DISPROVED:** the displayed potential construction / nilpotency alone implies all four source-free Maxwell equations.
- **OPEN:** whether an additional, explicitly defined AJM/OCF structure and variational principle can supply the missing equation.

## 2. Source map: exact claims being audited

The following are the relevant statements in the supplied paper:

- Section 2.1.1, pp. 6–8: distinguishes the intrinsic AJM block dimension \(n=J+1=2\) at \(J=1\) from the three-dimensional OCF projection \(2J+1=3\); defines the three-step operator by \(x_1\mapsto x_2\mapsto x_3\mapsto0\), with \(N^3=0\), \(N^2\ne0\).
- Section 3.1, p. 9, Eq. (17): defines \(\mathcal F=[\mathcal D,\mathcal A]\) and writes \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\); identifies this with the standard antisymmetric field tensor.
- Section 3.1, p. 9: identifies the cyclic derivative identity with the homogeneous Maxwell equations and then invokes an adjoint closure \([\mathcal D^\dagger,\mathcal F]=0\).
- Section 3.2, p. 10: identifies transpose-related AJM realizations \(J,J^T\) with the complementary pair \(F,\star F\), and states both \(dF=0\) and \(d\star F=0\).
- Section 3.4, pp. 12–13, Eqs. (27)–(30): asserts all four source-free Maxwell equations, including \(\nabla\cdot E=0\) and \(\nabla\times B=\partial_t E\).
- Section 3.5, p. 14, Eq. (35): states the Lorenz condition \(\partial_\mu A^\mu=0\) as a consequence of the nilpotent construction.

The audit below tests these implications as written. Page references are PDF page numbers.

## 3. Exact theorem: what follows from the potential

Let \(M\) be a smooth four-manifold and \(A\in\Omega^1(M)\) a smooth one-form. Define \(F=dA\in\Omega^2(M)\). Since the exterior derivative satisfies \(d\circ d=0\),
\[
dF=d(dA)=0.
\]
In a 3+1 decomposition this is exactly
\[
\nabla\cdot B=0,\qquad
\nabla\times E+\partial_tB=0
\]
(up to the paper's choice of units and sign conventions).

No nilpotency of a finite matrix is needed for this implication once \(F=dA\) has been defined. It is the standard nilpotence of the exterior derivative.

There is no corresponding identity \(d\star_gdA=0\) for arbitrary \(A\). The Hodge star \(\star_g\) depends on a metric and orientation, and the equation \(d\star_gF=0\) is an additional differential equation.

## 4. Exact counterexample A: Gauss's vacuum law fails

Work on Minkowski space with coordinates \((t,x,y,z)\), set \(c=1\), and use the potential convention in the paper:
\[
\phi(x,y,z)=x^2+y^2+z^2,\qquad
\mathbf A=0.
\]
Then the fields defined by the paper's Eq. (25) and magnetic curl definition are
\[
\mathbf E=-\nabla\phi-\partial_t\mathbf A
=(-2x,-2y,-2z),\qquad \mathbf B=\nabla\times\mathbf A=0.
\]
Consequently,
\[
\nabla\cdot\mathbf B=0,\qquad
\nabla\times\mathbf E=0=-\partial_t\mathbf B,
\]
so both homogeneous Maxwell equations hold. But
\[
\boxed{\nabla\cdot\mathbf E=-2-2-2=-6\ne0.}
\]
Thus the vacuum Gauss law asserted as Eq. (28) fails.

This is an exact smooth counterexample. It satisfies the potential definitions, and therefore the antisymmetric derivative construction, without satisfying the inhomogeneous vacuum equation. It disproves the implication from those definitions and closure identities alone.

## 5. Exact counterexample B: vacuum Ampère law fails

Take instead
\[
\phi=0,\qquad \mathbf A=(0,0,x^2),
\]
independent of time. Then
\[
\mathbf E=0,\qquad
\mathbf B=\nabla\times\mathbf A=(0,-2x,0).
\]
The homogeneous equations again hold:
\[
\nabla\cdot\mathbf B=0,\qquad
\nabla\times\mathbf E+\partial_t\mathbf B=0.
\]
But
\[
\nabla\times\mathbf B=(0,0,-2),\qquad
\partial_t\mathbf E=0,
\]
so
\[
\boxed{\nabla\times\mathbf B\ne\partial_t\mathbf E.}
\]
This independently disproves the claimed derivation of the other inhomogeneous vacuum equation.

## 6. The missing equation and its legitimate derivation

Given a Lorentzian metric \(g\), orientation and electromagnetic action
\[
S[A;g]= -\frac12\int_M F\wedge\star_gF,
\qquad F=dA,
\]
consider compactly supported variations \(A\mapsto A+\varepsilon\,a\). Then \(\delta F=da\) and
\[
\delta S
=-\int_M da\wedge\star_gF
=-\int_M a\wedge d\star_gF
\]
after integration by parts, discarding the boundary term under the stated support/boundary condition. Stationarity for arbitrary \(a\) gives
\[
\boxed{d\star_gF=0.}
\]
This derivation requires the metric-dependent Hodge star and a variational principle. It is not a consequence of \(d^2=0\), a finite-dimensional Jordan nilpotency relation, or transpose symmetry by themselves.

The standard differential-form pair is therefore:
\[
dF=0,\qquad d\star_gF=0.
\]
The first follows from \(F=dA\); the second is the source-free Euler–Lagrange equation of the Maxwell action (or an independently imposed field equation).

## 7. Why an adjoint symbol is not yet a Hodge-star derivation

The paper uses an adjoint closure involving \(\mathcal D^\dagger\) and identifies transpose-related Jordan sectors with \(F\) and \(\star F\). These identifications require additional definitions.

For differential forms on an oriented metric manifold, the formal adjoint of \(d\) is the codifferential \(\delta\), related to the Hodge star by a dimension- and degree-dependent sign:
\[
\delta=\pm\star_g d\star_g.
\]
To use this identity one must first specify:
1. the manifold and metric (including Lorentzian signature);
2. the orientation and the induced Hodge star;
3. the inner product on forms and the operator domains/boundary conditions defining the adjoint;
4. the precise meaning of \(\mathcal D\), and whether it is the exterior derivative \(d\), a covariant derivative, or a projected coefficient operator;
5. the map from the finite AJM/OCF operator space to differential forms.

A matrix transpose \(N\mapsto N^T\) is not, without a constructed intertwiner, the metric Hodge star on two-forms. The Hodge star is a map \(\Lambda^2T^*M\to\Lambda^2T^*M\) determined by the metric and orientation; transpose is basis-dependent matrix algebra. Their dimensions alone do not identify them.

In particular, the equation \([\mathcal D^\dagger,\mathcal F]=0\) is not automatically the equation \(d\star_gF=0\). The former needs a defined operator commutator; the latter is a specific differential-form equation. The map between them is an unproved obligation, not a notational substitution.

## 8. Gauge invariance does not impose the missing field equation

For any smooth scalar \(\chi\),
\[
A\mapsto A+d\chi
\quad\Longrightarrow\quad
F\mapsto dA+d^2\chi=F.
\]
This proves gauge invariance of \(F\). It does not impose \(d\star_gF=0\). Both counterexamples above are compatible with the gauge-invariant potential construction.

Likewise, the Lorenz condition \(\nabla_\mu A^\mu=0\) is not a consequence of gauge invariance or of \(F=dA\). It is a gauge condition or a constraint that must be separately imposed/derived. Under \(A\mapsto A+d\chi\), it changes by \(\Box_g\chi\); residual gauge transformations preserving it satisfy \(\Box_g\chi=0\).

## 9. OCF chain and rotational representation: a separate proof obligation

The paper's three-state OCF operator is a nonzero nilpotent Jordan chain. Such a chain is a valid algebraic object, but the existence of a three-dimensional vector space and a nilpotent map on it does not by itself define a representation of \(SO(3)\) or \(SU(2)\).

A spin-one representation requires three generators obeying the Lie-algebra relations, e.g.
\[
[J_i,J_j]=i\epsilon_{ijk}J_k,
\qquad J_1^2+J_2^2+J_3^2=2I
\]
in units \(\hbar=1\), together with a specified invariant inner product and an intertwiner. A single nilpotent transition operator is not this data. In particular, a nonzero nilpotent operator cannot itself be skew-adjoint with respect to a positive-definite inner product: a skew-adjoint finite-dimensional operator is normal and diagonalizable over \(\mathbb C\), whereas a nilpotent diagonalizable operator is zero.

This does not rule out the OCF chain being embedded into a separate spin-one representation. It means that the embedding and generators must be explicitly supplied.

## 10. Result ledger

| Claim | Audit result | Reason |
|---|---|---|
| \(F=dA\Rightarrow dF=0\) | **PROVED** | Exterior derivative squares to zero |
| Gauge invariance \(A\mapsto A+d\chi\) leaves \(F\) fixed | **PROVED** | \(d^2\chi=0\) |
| Potential definitions imply \(\nabla\cdot E=0\) | **DISPROVED** | Counterexample A gives \(-6\) |
| Potential definitions imply \(\nabla\times B=\partial_tE\) | **DISPROVED** | Counterexample B gives \((0,0,-2)\ne0\) |
| AJM transpose is the Hodge star | **OPEN / NOT ESTABLISHED** | No metric-orientation Hodge map or intertwiner specified |
| \([\mathcal D^\dagger,\mathcal F]=0\) is equivalent to \(d\star_gF=0\) | **OPEN / NOT ESTABLISHED** | Operator, adjoint, domain and map to forms unspecified |
| Lorenz condition follows from nilpotency | **OPEN / NOT ESTABLISHED** | No derivation from displayed potential definitions |
| OCF chain alone is spin-one representation | **NOT ESTABLISHED** | No three-generator Lie algebra representation supplied |
| A Maxwell action supplies the missing equation | **PROVED, standard variational result** | Variation of \(-\frac12\int F\wedge\star_gF\) |

## 11. What we must now construct ourselves

The paper's full claim can only be rescued by an additional structure that excludes the counterexamples. The next steps are therefore precise:

1. **Metric/Hodge construction:** construct an explicit map \(\Phi\) from the AJM/OCF operator data to a Lorentzian four-dimensional two-form bundle and prove \(\Phi(N^T)=\star_g\Phi(N)\) (or give the correct alternative relation).
2. **Constraint/dynamics:** identify the exact algebraic condition that rules out both counterexample potentials. If this condition is equivalent to \(d\star_gF=0\), prove equivalence rather than restating Maxwell.
3. **Variational route:** define an AJM/OCF action and show that its variation in the potential yields the missing equation. If the action is only a global stationarity condition, it cannot be advertised as the dynamical derivation.
4. **Representation route:** supply the OCF-to-spin-one intertwiner and derive the physical two-helicity quotient.
5. **BBGN/Q6 bridge:** only after (1)–(4), test whether the same Hodge/adjoint structure can be represented on the existing Q6 cochain and transport data. Do not identify Q6 affine transport, Lorentz connection and electromagnetic (U(1)) connection without explicit bundle maps.

## 12. References

1. E. J. Brändas, “Source-free Maxwell’s equations from a nilpotent Jordan operator algebra,” *Academia Quantum* 3(4) (2026), DOI [10.20935/AcadQuant8534](https://doi.org/10.20935/AcadQuant8534).
2. O. Lechtenfeld and G. Picanço, *Aspects of Classical Physics — Tutorial 1: Maxwell’s equations with differential forms* (2021), University of Hannover course notes. The notes explicitly distinguish \(dF=0\) from the codifferential/Hodge equation.
3. P. J. Olver, *Introduction to Quantum Mechanics*, section on representations of \(SO(3)\), for the infinitesimal-generator commutation relations and skew-Hermitian generators.
4. J. K. Beem, P. E. Ehrlich and K. L. Easley, *Global Lorentzian Geometry*, 2nd ed., Marcel Dekker (1996), for Lorentzian metric and Hodge structures.

## 13. Change log

- 2026-12-31: first independent proof audit. Added two exact polynomial counterexamples to the inhomogeneous vacuum equations; established the exact scope of the homogeneous identity; isolated the Hodge/adjoint and spin-representation obligations.

# GEOM-BB-14 — Original quadric deformation, fixed conic at infinity, Pascal–Brianchon boundary geometry, and Möbiuson monodromy

**Provenance.** The two-parameter family below is the user's original construction, recovered from the July 2026 correspondence addressed to Davide Zuliani. Zuliani is the recipient of the scientific communication; this dossier does not attribute authorship of the family to him.

**Parent material.** The oriented-projective/Vesica sequence (GEOM-BB-07), the quaternionic–Lorentzian–Q6 sequence (GEOM-BB-13A–M), and the separate physical dossier GEOM-BB-11 on Möbiusons, polariton fluids and Lorentzian tetrad transport.

**Scope.** Exact algebraic geometry of the family; exact symbolic Pascal and Brianchon certificates on its fixed boundary conic; a carefully delimited \(\mathbb Z_2\) monodromy comparison with physical Möbiusons. No unproved identification between these structures is asserted.

## 1. Original affine family and its singular locus

The original family is
\[
F(x,y,z;a,b)=x^2+yz-ax-b=0.
\]
Write
\[
\mu=b+\frac{a^2}{4}=\frac{a^2+4b}{4}.
\]
Completing the square gives the exact normal form
\[
F=\left(x-\frac a2\right)^2+yz-\mu.
\]
The affine gradient is
\[
\nabla F=(2x-a,z,y).
\]
Its unique critical point is \((a/2,0,0)\), and the critical value is \(-\mu\). Thus the affine fibre is singular exactly when
\[
\Delta(a,b)=a^2+4b=0.
\]
On this discriminant it has one ordinary quadratic \(A_1\) singularity at \((a/2,0,0)\); off the discriminant it is smooth. In particular, a deformation removes the original vertex only for parameters off \(\Delta=0\), not for every nonzero parameter pair.

The Hessian in \((x,y,z)\) is
\[
\begin{pmatrix}2&0&0\\0&0&1\\0&1&0\end{pmatrix},
\qquad \det=-2\ne0,
\]
so the isolated critical point is nondegenerate.

**Status:** the normal form, discriminant and affine singular-locus statements are **PROVED**.

## 2. Projective closure and the fixed conic at infinity

Homogenizing in \(\mathbb P^3_{[X:Y:Z:W]}\) gives
\[
\mathcal F=X^2+YZ-aXW-bW^2=0.
\]
On the plane at infinity \(W=0\), every member restricts to the same conic
\[
C_\infty:\quad X^2+YZ=0.
\]
Its symmetric matrix is
\[
Q=\begin{pmatrix}1&0&0\\0&0&1/2\\0&1/2&0\end{pmatrix},
\qquad \det Q=-\frac14\ne0.
\]
Hence \(C_\infty\) is a nondegenerate projective conic, independent of \(a,b\).

The projective gradient is
\[
(2X-aW,\ Z,\ Y,\ -aX-2bW).
\]
At \(W=0\), its vanishing would force \(X=Y=Z=0\), which is not a projective point. Therefore the projective closure has no singular point at infinity. Its singularities are precisely the affine ones already described.

A parametrization of the fixed conic is
\[
P([s:t])=[st:-s^2:t^2].
\]
Indeed \(X^2+YZ=s^2t^2-s^2t^2=0\). The map \(\mathbb P^1\to C_\infty\) is the standard conic parametrization.

**Status:** fixed boundary conic and absence of singularities at infinity are **PROVED**.

## 3. Pascal theorem on the invariant boundary

Choose six distinct parameters \(\tau_0,\ldots,\tau_5\) and points
\[
P_i=P([1:\tau_i])=[\tau_i:-1:\tau_i^2]\in C_\infty.
\]
Let \(\ell_i=P_i\times P_{i+1}\) be the six cyclic side covectors (indices modulo six). The three intersections of opposite sides are
\[
A_0=\ell_0\times\ell_3,\quad
A_1=\ell_1\times\ell_4,\quad
A_2=\ell_2\times\ell_5.
\]
The Pascal collinearity certificate is
\[
\det(A_0,A_1,A_2)=0.
\]
The executable SymPy audit constructs these cross products from six independent indeterminates and factors the determinant exactly; the result is the zero polynomial. This is a symbolic identity, not a floating-point sample.

Since \(C_\infty\) is independent of \(a,b\), the same six boundary points, six sides and Pascal line are unchanged throughout the entire quadric family. The statement concerns the projective boundary configuration; it does not assert that the interior surfaces are mutually projectively equivalent.

## 4. Brianchon theorem, dual certificate

The tangent line to \(C_\infty\) at \(P([1:\tau_i])\) has covector
\[
t_i=(2\tau_i,\tau_i^2,-1).
\]
Let the circumscribed hexagon have consecutive sides \(t_0,\ldots,t_5\), and vertices
\[
V_i=t_i\times t_{i+1}.
\]
Its three main diagonals join opposite vertices:
\[
d_0=V_0\times V_3,\quad
d_1=V_1\times V_4,\quad
d_2=V_2\times V_5.
\]
Brianchon concurrency is the exact identity
\[
\det(d_0,d_1,d_2)=0.
\]
The audit factors this determinant over \(\mathbb Z[\tau_0,\ldots,\tau_5]\) and obtains zero identically. This is the dual certificate to Pascal, independently checked in the tangent-line coordinates.

As with Pascal, the six tangents and their Brianchon point are fixed along the deformation because the underlying conic is fixed.

## 5. Möbiusons: the physical structure and its precise topological content

The term **Möbiusons** refers to the localized soliton–vortex assemblies experimentally realized in chiral, nonpolar liquid crystals by Zhao, Tai, Wu and Smalyukh (Nature Physics 19, 451–459, 2023; DOI 10.1038/s41567-022-01851-1). The observed structures combine twist domain walls and vortex lines, fold spontaneously, and can undergo electrically controlled transformations, rotations, translations and topological-cargo transport.

The director is nonpolar:
\[
\mathbf n\sim-\mathbf n,
\]
so its order-parameter space is \(\mathbb{RP}^2=S^2/\mathbb Z_2\). The relevant fundamental group is
\[
\pi_1(\mathbb{RP}^2)\cong\mathbb Z_2.
\]
The Möbius-like topology is a property of the three-dimensional director texture and its non-orientable alignment field; it is not a claim that the projective conic \(C_\infty\) itself is a Möbius strip. Nor is a Möbiuson simply a geometric Möbius band: it is a physical soliton–defect assembly with a director field, singular vortex structure and controlled dynamics.

For the present programme, the mathematically relevant datum is a possible sign local system: transport around a nontrivial \(\mathbb Z_2\) defect loop reverses a chosen local lift \(\mathbf n\leftrightarrow-\mathbf n\). In cochain language one may encode a proposed discrete sign transport by
\[
W(\gamma)=(-1)^{\langle \alpha,\gamma\rangle},
\qquad [\alpha]\in H^1(X;\mathbb Z_2).
\]
This is a candidate comparison language for Q6/BBGN transport, not yet a constructed map from a Möbiuson director field to the present quadric family.

## 6. Exact bridge: \(A_1\) smoothing monodromy is a sign reversal

There is a genuine, explicit \(\mathbb Z_2\) bridge inside the quadric family, independent of any physical identification. After the translation \(x'=x-a/2\), the fibre is
\[
x'^2+yz=\mu.
\]
For complex \(\mu\ne0\), take a loop \(\mu(\theta)=\mu_0e^{i\theta}\), \(0\leq\theta\leq2\pi\). The maps
\[
(x',y,z)\longmapsto e^{i\theta/2}(x',y,z)
\]
identify the fibre at \(\mu_0\) with the fibre at \(\mu(\theta)\). After one circuit the endpoint map is
\[
(x',y,z)\longmapsto-(x',y,z).
\]
The \(A_1\) Milnor fibre has a vanishing \(2\)-sphere; on that sphere the endpoint map is antipodal, hence has degree \(-1\). Therefore the vanishing homology \(H_2\) carries monodromy \(-1\), an exact order-two action.

This gives a rigorous algebraic-geometric sign monodromy around the discriminant, analogous at the level of \(\mathbb Z_2\) transport to the director sign reversal in Möbiusons. It does **not** prove that the quadric smoothing is physically a Möbiuson, nor that the conic boundary acquires non-orientability. It identifies a shared algebraic pattern: a loop in parameter space induces a sign reversal on a distinguished transported object.

## 7. Relationship to the wider programme

- **GEOM-BB-07:** oriented projective geometry, Vesica and Fano/Singer context. The present \(C_\infty\) is a specific nondegenerate conic; it is not silently identified with a Fano incidence structure.
- **GEOM-BB-11:** Möbiusons, polariton fluids and Lorentzian tetrad transport. This dossier imports the Möbiuson physical/topological comparison only; polariton dynamics and tetrad transport remain in their own physical module.
- **GEOM-BB-13A–M:** Q6, Clifford, Majorana, binocular rotations and Lorentzian tetrads. A Q6 sign-holonomy realization would require an explicit cellular complex, a \(\mathbb Z_2\) cocycle, and a verified transport representation. It is not inferred from the current \(A_1\) monodromy alone.
- **BBGN/Cartan:** no identification of Picard–Lefschetz monodromy with Cartan torsion is asserted. Torsion is a tensorial 2-form; the monodromy here is an action on vanishing homology.

## 8. Claim ledger

| Claim | Status | Evidence / boundary |
|---|---|---|
| Affine normal form and discriminant \(\Delta=a^2+4b\) | **PROVED** | Exact completion of square and gradient |
| Unique \(A_1\) singularity on \(\Delta=0\) | **PROVED** | Nondegenerate Hessian |
| Fixed nondegenerate conic \(C_\infty:X^2+YZ=0\) | **PROVED** | Homogenization and determinant |
| No projective singularity at infinity | **PROVED** | Homogeneous gradient |
| Six-point Pascal identity | **EXACT_CERTIFICATE** | Symbolic determinant in six indeterminates |
| Six-tangent Brianchon identity | **EXACT_CERTIFICATE** | Independent symbolic dual determinant |
| \(A_1\) smoothing monodromy acts by \(-1\) on vanishing \(H_2\) | **PROVED** | Explicit half-phase transport / antipodal map |
| Möbiuson director has \(\mathbb Z_2\) sign topology | **LITERATURE-SUPPORTED** | Zhao et al. 2023; \(\pi_1(\mathbb{RP}^2)=\mathbb Z_2\) |
| Möbiuson physically realizes this quadric-family monodromy | **OPEN** | No physical coupling or map constructed |
| Fano/Singer-equivariant action on the six Pascal parameters | **OPEN** | No compatible action/intertwiner supplied |
| Q6/BBGN cellular sign-transport realization | **OPEN** | Requires explicit cocycle and transport |
| Polariton/tetrad realization of the quadric monodromy | **OPEN** | Remains separate from GEOM-BB-11 |

A passing audit establishes the stated symbolic identities only. It does not establish the open physical or equivariant bridges.

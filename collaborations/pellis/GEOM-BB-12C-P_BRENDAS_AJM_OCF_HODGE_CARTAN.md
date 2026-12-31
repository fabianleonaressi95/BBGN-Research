# GEOM-BB-12C-P — Brändas AJM/OCF: Hodge duality, Cartan IV and spectral realization

**Track:** Pellis / continuous geometry and operator theory  
**Source under review:** Erkki J. Brändas, “Source-free Maxwell’s equations from a nilpotent Jordan operator algebra”, *Academia Quantum* 3(4), 3 December 2026, DOI [10.20935/AcadQuant8534](https://doi.org/10.20935/AcadQuant8534).  
**Repository context:** `fabianleonaressi95/BBGN-Research`, GEOM-BB-12, PR #52, issue #53.  
**Status:** independent mathematical reading note; it does not attribute any result below to Pellis or Brändas unless explicitly identified as the source's claim.

## 1. Why this paper is relevant to the Pellis track

Brändas proposes a finite nilpotent Jordan construction (AJM), distinguishes its intrinsic Jordan chain from a three-component (J=1) orientational projection (OCF), and identifies the projected four-potential (A_\mu=(\phi,\mathbf A)). The field tensor is then introduced as
\[
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu,
\qquad F=dA.
\]
The paper claims that the transpose-related AJM realization supplies the complementary closure (d\star F=0), completing source-free Maxwell. This is precisely where a geometric Hodge operator, metric, orientation and functional-analytic domain must be made explicit.

The most useful Pellis contribution is therefore not to assume the claimed Maxwell derivation, but to determine whether the required Hodge structure can be constructed on a specified geometric carrier and whether the relevant operators have well-defined closed/self-adjoint realizations.

## 2. Source claims and independent mathematical audit

### 2.1 AJM versus OCF: two different nilpotent dimensions

The article distinguishes:
- intrinsic AJM block dimension (n=J+1=2) for (J=1);
- OCF orientational projection dimension (2J+1=3);
- a projected four-component object (1+3).

In its Methods section it defines a separate three-state operator
\[
N x_1=x_2,\quad Nx_2=x_3,\quad Nx_3=0,
\qquad N^3=0,\quad N^2\ne0.
\]
This is a valid nilpotent Jordan chain of length three. It is not, by itself, a representation of rotations. To establish the claimed spin-one interpretation one needs operators (J_1,J_2,J_3) on this space satisfying
\[
[J_i,J_j]=i\epsilon_{ijk}J_k,
\qquad J_1^2+J_2^2+J_3^2=2I
\]
(in units (\hbar=1)), together with an explicit relation between (N) and a ladder operator such as (J_+\). A basis called “axis-free” does not establish these identities.

**Required deliverable P-B1:** give explicit matrices for (J_1,J_2,J_3), the invariant inner product, the OCF-to-spin-one intertwiner, and the precise map from the intrinsic two-state AJM block to the three-state projected space. If no such map is intended, state the weaker algebraic meaning of OCF and remove the spin-representation implication.

### 2.2 What follows from (F=dA), and what does not

For a smooth (U(1)) potential one has
\[
F=dA,\qquad dF=d^2A=0.
\]
This yields the homogeneous Maxwell equations. It does not imply the second vacuum equation
\[
d\star_g F=0.
\]
The latter depends on a metric (g), orientation and the induced Hodge operator (\star_g\), and is an Euler–Lagrange equation (or an independently imposed field equation). A transpose (J\mapsto J^T) is not automatically the Hodge star: the paper must define an intertwiner from the transpose-related AJM sector to the metric-dependent Hodge dual and prove its square/signature properties.

For a Lorentzian four-manifold, with the usual convention on two-forms,
\[
\star_g^2=-I\quad\text{on }\Lambda^2,
\]
whereas in Riemannian four dimensions (\star_g^2=+I\) on two-forms. The signature and orientation therefore matter. A three-dimensional nilpotent chain alone cannot choose between these cases.

**Required deliverable P-B2:** define (g), orientation, (\star_g), the relevant bundle of two-forms and the map induced by (J^T); prove (or explicitly fail to prove) (\mathcal T(J^T)=\star_g\mathcal T(J)), including (\star_g^2=-I) in Lorentz signature.

### 2.3 LAT and the variational meaning of stationarity

The article says LAT is a global algebraic stationarity condition and not an independent dynamical principle. A statement such as (dS=0) is not enough to derive (d\star F=0) unless:
1. (S) is an explicitly defined functional of (A) and the metric;
2. admissible variations (\delta A) and boundary conditions are specified;
3. the first variation is computed and shown to yield the field equation.

For comparison, the standard vacuum action is
\[
S_{\rm EM}[A;g]= -\frac12\int_M F\wedge\star_g F
\]
(up to the conventional overall coupling and units). Varying (A), with suitable boundary conditions, gives (d\star_g F=0). This is a useful benchmark, not a result of the nilpotent construction.

**Required deliverable P-B3:** identify the action/functional claimed by LAT, compute its first variation with respect to the projected potential, and compare the Euler–Lagrange equation with (d\star_gF=0). If LAT is only an invariant/stationarity statement, classify it as such rather than as a field-equation derivation.

### 2.4 Lorenz gauge and the photon sector

Gauge invariance (A\mapsto A+d\chi) leaves (F) unchanged. The Lorenz condition (\nabla_\mu A^\mu=0), however, is a gauge condition; it is not a consequence of (F=dA) alone. Under a gauge transformation it is preserved only when the gauge parameter satisfies the corresponding wave equation (with sign convention fixed).

Likewise, a massless dispersion relation (E=pc) is not by itself a proof of the physical photon representation. The two helicities (+1,-1) follow after imposing the massless representation constraints and removing gauge/redundant polarizations. The paper's reduction from three orientational components to two transverse modes therefore needs an explicit constraint map and a dimension count on the physical quotient.

**Required deliverable P-B4:** construct the gauge complex, identify the Lorenz-gauge residual kernel, and show that the physical solution space modulo gauge has exactly two helicity sectors. Do not identify the three OCF labels with three photon polarizations.

## 3. Cartan IV (D^{IV}_5): a possible carrier, not an automatic spacetime

The existing Pellis programme concerns the rank-two bounded symmetric domain
\[
D^{IV}_5\simeq SO_0(5,2)/(SO(5)\times SO(2)),
\]
with its Bergman metric, invariant measure, restricted-root density and radial spectral operator. This is a ten-real-dimensional Riemannian symmetric space. It is not automatically four-dimensional Lorentzian spacetime.

A valid bridge must specify one of the following, without conflating them:
- (D^{IV}_5) as an auxiliary parameter/spectral manifold over which a four-dimensional Lorentzian field bundle is defined;
- a specified four-dimensional Lorentzian submanifold/reduction, with induced metric and orientation;
- a different representation-theoretic construction that maps the Cartan-IV data into a Lorentzian four-dimensional carrier.

The Hodge star relevant to Maxwell must act on the four-dimensional Lorentzian two-form bundle (or a precisely defined equivalent object), not be silently borrowed from the ten-dimensional Bergman geometry.

**Required deliverable P-B5:** provide domain/codomain, regularity, metric and measure for the proposed map (D^{IV}_5\to) electromagnetic field data; state whether it is a fibration, restriction, embedding or spectral transform; prove the compatibility of the induced differential and Hodge operators.

## 4. Concrete tasks for the Pellis track

| ID | Task | Acceptance criterion | Status |
|---|---|---|---|
| P-B1 | AJM/OCF representation audit | Explicit (\mathfrak{su}(2)) matrices, invariant inner product and intertwiner, or a corrected weaker interpretation | OPEN |
| P-B2 | Transpose-to-Hodge map | Explicit metric/orientation/Hodge star and proof of compatibility, including Lorentzian (\star^2=-I) on 2-forms | OPEN |
| P-B3 | LAT variational audit | Explicit functional, admissible variations and Euler–Lagrange derivation of (d\star F=0), or a clear non-derivation statement | OPEN |
| P-B4 | Gauge and helicity quotient | Gauge complex and exactly two physical helicity sectors | OPEN |
| P-B5 | Cartan-IV bridge | Explicit map from (D^{IV}_5) to the Lorentzian field carrier; no dimension/signature conflation | OPEN |
| P-B6 | Operator realization | Closed quadratic form, self-adjoint domain and spectral type for any proposed radial/operator realization | OPEN |

The existing tasks on the Bergman kernel, rank-two Jacobian, radial Laplacian, shell multipliers versus spectral projections, and (SU(2)) deck covariance remain separate work packages. The Brändas note does not certify or replace them.

## 5. Evidence registry

- **PROVED (standard differential geometry):** (F=dA\Rightarrow dF=0), by (d^2=0).
- **PROVED (standard variational benchmark):** variation of the source-free Maxwell action gives (d\star_gF=0), subject to the stated boundary/regularity assumptions.
- **OPEN (Brändas derivation):** identification of transpose-AJM closure with the metric Hodge equation.
- **OPEN:** Lorenz gauge as a consequence of AJM/LAT.
- **OPEN:** two physical helicities from the OCF projection.
- **OPEN:** a Cartan-IV-to-Lorentzian electromagnetic field map.

## 6. References

1. E. J. Brändas, “Source-free Maxwell’s equations from a nilpotent Jordan operator algebra,” *Academia Quantum* 3(4) (2026), DOI [10.20935/AcadQuant8534](https://doi.org/10.20935/AcadQuant8534).
2. S. Helgason, *Groups and Geometric Analysis*, Academic Press (1984) — symmetric spaces and restricted-root integration.
3. L. K. Hua, *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*, AMS (1963) — classical bounded symmetric domains.
4. T. Frankel, *The Geometry of Physics*, 3rd ed., Cambridge University Press (2011) — differential forms, Hodge theory and gauge fields.
5. M. Nakahara, *Geometry, Topology and Physics*, 2nd ed., CRC Press (2003) — bundles, connections and characteristic classes.

## 7. Change log

- 2026-12-31: initial independent review note based on the 20-page Brändas PDF supplied for this project. No claim is promoted to a theorem merely because it appears in the source.

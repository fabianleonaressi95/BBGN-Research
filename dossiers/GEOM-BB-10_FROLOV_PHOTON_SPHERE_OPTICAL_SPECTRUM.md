# GEOM-BB-10 — Frolov regular black holes: photon sphere, optical geometry and discrete spectrum

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN)  
**Status:** analytical identities below are derived; sample roots are NUMERIC; discrete-continuum and astrophysical bridges remain OPEN.  
**Issue:** #49

## 1. Scope and source attribution

This dossier studies the static, spherically symmetric charged regular black-hole metric introduced by Valeri P. Frolov. It does not identify this spacetime with a geodesic dome or with a fullerene construction. The geometric object of interest is the photon sphere (more precisely, the constant-radius photon surface in the static spherical geometry) and the associated critical impact parameter governing the shadow for a distant observer.

The original construction is Frolov's 2016 paper. The 2023 EHT horizon-scale analysis reproduces the charged metric function, while a 2025 paper studies null geodesics, lensing and shadow observables. These sources motivate the calculations; this dossier independently derives the elementary photon-orbit condition and supplies a reproducible polynomial-root audit.

## 2. Metric and conventions

Use signature ((-+++)) and units (G=c=1):
[
 ds^2=-A(r)dt^2+A(r)^{-1}dr^2+r^2(d\theta^2+\sin^2\theta,d\phi^2),
]
[
 A(r)=1-\frac{(2Mr-q^2)r^2}{r^4+(2Mr+q^2)\ell^2}.
]
Here (M>0), (q) is the charge parameter and \(\ell\) is the regularization length. Both (q) and \(\ell\) have dimensions of length in this convention. The asymptotic expansion is
[
 A(r)=1-\frac{2M}{r}+\frac{q^2}{r^2}+O(r^{-4}),
]
so the large-radius limit has the Reissner–Nordström form. The limits are:
- \(\ell\to0\): Reissner–Nordström exterior;
- \(q\to0\): Hayward metric, \(A=1-2Mr^2/(r^3+2M\ell^2)\).

The model is designed to replace the central singularity with a regular core. The parameter called charge is a metric parameter with an electric-charge interpretation at infinity; detailed matter-sector interpretation belongs to the source theory.

## 3. Photon circular orbit: derivation

Restrict a null geodesic to the equatorial plane. The Killing constants are
\[
 E=A(r)\dot t,\qquad L=r^2\dot\phi,\qquad b=L/E.
\]
The null condition gives
\[
 \dot r^2+L^2\frac{A(r)}{r^2}=E^2.
\]
A circular null orbit at \(r=r_{ph}\) is a stationary point of the effective potential:
\[
 \frac{d}{dr}\left(\frac{A(r)}{r^2}\right)=0
 \quad\Longleftrightarrow\quad
 \boxed{r_{ph}A'(r_{ph})-2A(r_{ph})=0.}
\]
At the orbit, \(b^2=r^2/A(r)\), hence
\[
 \boxed{b_{sh}=\frac{r_{ph}}{\sqrt{A(r_{ph})}}.}
\]
For an asymptotically flat observer, this is the critical impact parameter setting the shadow radius in the ideal spherical, distant-observer limit. It is not the event-horizon radius.

### 3.1 Polynomial form

Put \(D(r)=r^4+(2Mr+q^2)\ell^2\). Clearing the positive denominator \(D(r)^2\), the photon equation is equivalent (away from denominator singularities, which are absent for positive parameters and \(r>0\)) to
\[
\begin{aligned}
0={}&r^8-3Mr^7+2q^2r^6+4M\ell^2r^5
+2q^2\ell^2r^4+2Mq^2\ell^2r^3\\
&+4M^2\ell^4r^2+4Mq^2\ell^4r+q^4\ell^4.
\end{aligned}
\]
This is an exact algebraic identity. It is useful for root isolation, but not every positive root is a physically relevant outer photon orbit. One must check that the root lies in the exterior static region, \(A(r)>0\), and select the outer unstable circular orbit relevant to capture/scattering.

The horizon equation is separately
\[
 A(r)=0\quad\Longleftrightarrow\quad
 r^4-2Mr^3+q^2r^2+2M\ell^2r+q^2\ell^2=0.
\]
The horizon roots and photon roots must never be conflated.

## 4. Induced geometry and continuum spectrum

On a constant-radius sphere \(r=r_{ph}\), the induced metric is
\[
 d\sigma^2=r_{ph}^2d\Omega^2.
\]
Its intrinsic Gaussian curvature is \(K=1/r_{ph}^2\), area is \(4\pi r_{ph}^2\), and the Laplace–Beltrami spectrum (for the nonnegative operator \(-\Delta\)) is
\[
 \lambda_j=\frac{j(j+1)}{r_{ph}^2},\qquad
 \operatorname{mult}(\lambda_j)=2j+1,\quad j=0,1,2,\ldots
\]
The Dirichlet energy is
\[
 \mathcal E_{ph}[f]=\int_{S^2_{r_{ph}}}|\nabla f|^2dA
 =\int_{S^2}|\nabla_{S^2}f|^2d\Omega.
\]
The last equality follows because the inverse metric contributes \(r_{ph}^{-2}\) while the area form contributes \(r_{ph}^2\). Thus the two-dimensional Dirichlet form is scale invariant, whereas the Laplacian eigenvalues scale as \(r_{ph}^{-2}\).

**Important geometric distinction.** The induced round metric on the photon sphere has radius \(r_{ph}\). The optical spatial metric, obtained from the static spacetime by conformal rescaling with the lapse, is a different metric. For null trajectories, the optical metric is useful for spatial projections, but its induced geometry must not be silently substituted for the physical induced metric above.


## 5. Jitterbug transformation chain and the 600-cell link

This section imports the previously developed **T154 / Extended Jitterbug** audit. It is included as a geometric discretization and symmetry programme, not as an established dynamical model of the Frolov spacetime.

### 5.1 Keep the two transformation notions separate

The classical Fuller Jitterbug is a continuous folding/deformation of a cuboctahedral framework. In the earlier Jitterbug notes its parameterization was recorded as
\[
V(\gamma)=\sqrt{\frac{2}{3}}\,E L\cos\gamma,
\qquad
\cos\theta=
\frac{\sqrt3\cos\gamma}{\sqrt{1+2\cos^2\gamma}},
\]
where \(E,L,\gamma,\theta\) retain the conventions of that construction. These formulae belong to the classical cuboctahedral Jitterbug model; \(V(\gamma)\) is its volume expression and must not be interpreted as a photon-sphere radius or a Frolov throat radius.

The separately audited **Extended Jitterbug / In2Infinity** sequence is the list of configurations
\[
\boxed{O\longrightarrow I\longrightarrow C\longrightarrow S\longrightarrow RC}
\]
with:
- \(O\): octahedron, \((V,E,F)=(6,12,8)\);
- \(I\): icosahedron, \((12,30,20)\);
- \(C\): cuboctahedron, \((12,24,14)\);
- \(S\): snub cube, \((24,60,38)\);
- \(RC\): rhombicuboctahedron, \((24,48,26)\).

These are audited polyhedral configurations and combinatorial counts. They do **not** by themselves establish a single continuous articulated mechanism through all five states. In particular, the metric equivalence and continuous kinematic transition \(RC\to S\) remain OPEN. The earlier audit found that fixed-vertex diagonal splits are combinatorial and do not prove an isometry or a physical hinge mechanism.

### 5.2 Exact coordinate and angle data retained from T154/T159/T160

The earlier coordinate constructions record:
- the rhombicuboctahedral orbit generated by signed permutations of \((1,1,1+\sqrt2)\);
- the snub-cube chiral orbit generated from \((1,t,t^{-1})\), where \(t\) is the real root greater than one of
  \[
  t^3-t^2-t-1=0;
  \]
- the standard snub-cube angle
  \[
  \theta_S=\arctan\!\left(\frac{t-1}{t+1}\right)
  \approx16.4675604^\circ;
  \]
- the separate In2Infinity angle map \(\Theta(x)=\arctan((x-1)/(x+1))\), for which \(\Theta(1+\sqrt2)=22.5^\circ\). The difference from the snub-cube angle is approximately \(6.0324396^\circ\).

The alternating binary assignments \(010101010101\) and \(101010101010\) were recorded as complementary combinatorial labelings. Their proposed trigram/group interpretation is not a certified geometric symmetry and is not used as a premise here.

### 5.3 The 600-cell vertex link and the icosahedral gap

The 600-cell is a regular four-dimensional polytope. The vertex link at any vertex is an icosahedron with
\[
(V,E,F)=(12,30,20).
\]
For its 12-vertex icosahedral graph, the adjacency characteristic polynomial recorded in the previous exact audit is
\[
p_A(x)=(x-5)(x+1)^5(x^2-5)^3.
\]
Thus the adjacency eigenvalues are \(5\) (multiplicity 1), \(-1\) (multiplicity 5), and \(\pm\sqrt5\) (each multiplicity 3). The graph Laplacian \(L=5I-A\) has spectrum
\[
0^{(1)},\quad (5-\sqrt5)^{(3)},\quad
(5+\sqrt5)^{(3)},\quad 6^{(5)}.
\]
Consequently the first positive Laplacian eigenvalue (the graph spectral gap) is exactly
\[
\boxed{\lambda_1=5-\sqrt5.}
\]
This is a finite exact graph result for the icosahedral link, not the spectral gap of the full Frolov spacetime.

A previously reported global graph gap \(9-3\sqrt5\) belongs to a different global operator/graph in the earlier work. Its precise matrix definition and certificate are not yet imported into this repository; it is therefore recorded as **PENDING SOURCE RECOVERY**, not promoted to a new certificate in this dossier. Likewise, the earlier statement about the first positive spectrum of \(S^3/2I\) (value 168, multiplicity 13) requires its original operator convention and source certificate to be recovered before reuse.

### 5.4 Embedding the icosahedral link on a Frolov spherical shell

Let \(r\) be the areal radius of a round sphere in the Frolov spacetime. If \(q_0,q_1,\ldots,q_{11}\in S^3\subset\mathbb R^4\) are the 600-cell vertices adjacent to a fixed vertex \(q_0\), the earlier link normalization gives
\[
q_0\cdot q_i=\frac{\varphi}{2},\qquad
\varphi=\frac{1+\sqrt5}{2}.
\]
The induced angular link is the regular icosahedron. Under a radial/angular projection to a round sphere of areal radius \(r\), its Euclidean chord length is
\[
a(r)=r\sqrt{2-\varphi},
\]
and its great-circle edge length is
\[
s(r)=r\arccos\!\left(\frac{\varphi}{2}\right).
\]
These are exact scale relations once the unit-sphere link normalization is fixed. They give a natural icosahedral mesh on the photon sphere by setting \(r=r_{ph}\). They do not assert that the 600-cell itself is embedded in the four-dimensional Frolov spacetime.

### 5.5 What is and is not connected to Frolov

The mathematically legitimate bridge is:
1. solve the Frolov photon equation for \(r_{ph}\);
2. use \(r_{ph}\) as the scale of the round induced sphere;
3. place the icosahedral vertex-link mesh on that sphere;
4. compare its discrete Laplacian spectrum with \(j(j+1)/r_{ph}^2\);
5. use the Jitterbug configurations as a separate family of candidate polyhedral transformations and test which transformations preserve or control the discrete energy and spectrum.

The following identifications are **not established**:
- Jitterbug parameter \(\gamma\) equals a Frolov radial or optical coordinate;
- the Jitterbug volume is the Frolov areal radius or a throat function;
- the extended five-polyhedron chain is one continuous mechanism;
- the 600-cell graph gap \(5-\sqrt5\) is a spacetime, quasinormal-mode, or shadow observable;
- any of the listed polyhedral transformations preserves the Frolov optical metric.

### 5.6 Evidence ledger for the imported chain

| Claim | Status |
|---|---|
| Polyhedral V/E/F counts listed in §5.1 | EXACT FINITE COMBINATORICS |
| Snub-cube parameter equation and angle formula | EXACT ALGEBRAIC DATA from prior coordinate audit |
| \(22.5^\circ\) vs \(16.4675604^\circ\) distinction | EXACT formula / NUMERIC decimal |
| Extended Jitterbug as a continuous articulated chain | OPEN |
| 600-cell vertex link is an icosahedron | EXACT POLYTOPE INCIDENCE |
| Icosahedral adjacency polynomial and gap \(5-\sqrt5\) | EXACT_CERTIFICATE (reproduced by the new SymPy script in this PR) |
| Global gap \(9-3\sqrt5\) | PENDING SOURCE RECOVERY |
| Link mesh scaled to Frolov photon sphere | PROVED geometric scaling construction |
| FEM convergence and transformation invariance on the photon sphere | OPEN |

## 6. BBGN discretization programme

The existing GEOM-BB-09 octahedral mesh can be radially scaled by \(r_{ph}\). An icosahedral mesh can be used as an independent symmetry comparison. On either family, assemble the surface stiffness and mass matrices \(K_h,M_h\) and solve
\[
 K_h u=\lambda_h M_hu.
\]
Compare the first eigenvalue clusters with \(j(j+1)/r_{ph}^2\), including multiplicities \(2j+1\). Report mesh level, maximum edge length, mass convention (consistent or lumped), eigenvalue errors and cluster splitting.

This is a discretization of the intrinsic round photon-sphere geometry. It does **not** by itself calculate the shadow, lensing transfer function, quasinormal modes, or a perturbation spectrum of the full four-dimensional spacetime. Such identifications require separate equations and proofs.

## 7. Reproducible finite audit

Run:
```bash
python certificates/geom_bb_10_frolov_photon_sphere_audit.py
python certificates/geom_bb_10_icosahedral_link_gap.py
```
The script:
- constructs the exact symbolic polynomial coefficients from the metric formula (with a symbolic expression documented in comments);
- computes positive real roots numerically for horizons and circular null orbits;
- rejects photon roots not in the exterior static region;
- reports the critical impact parameter for the outer admissible root;
- checks the Schwarzschild limit \((q,\ell)=(0,0)\): \(r_h=2M\), \(r_{ph}=3M\), \(b_{sh}=3\sqrt3M\);
- checks the Reissner–Nordström limit \(\ell=0\), where the outer photon radius is \((3M+\sqrt{9M^2-8q^2})/2\).

Numerical polynomial roots are **NUMERIC**, not exact root certificates. Exactness attaches to the derived polynomial and limiting formulas, not to floating-point outputs.

## 8. Evidence ledger

| Claim | Status | Reason |
|---|---|---|
| Frolov metric and parameter limits stated above | SOURCE-BASED | Attributed to Frolov and subsequent literature |
| Circular-null-orbit equation | PROVED | First integrals and null effective potential |
| Critical impact parameter | PROVED | Null radial equation at a circular orbit |
| Degree-eight photon polynomial | EXACT ALGEBRAIC IDENTITY | Direct denominator clearing |
| Horizon quartic | EXACT ALGEBRAIC IDENTITY | Direct solution of \(A(r)=0\) |
| Round-sphere intrinsic spectrum | PROVED | Standard spherical-harmonic spectrum |
| Example roots and shadow parameter from script | NUMERIC | Floating-point polynomial roots |
| FEM convergence on the BBGN mesh families | OPEN | Requires mesh estimates and spectral convergence audit |
| Mapping discrete eigenmodes to shadow/QNM observables | OPEN | Different operators and physical observables |
| New BBGN prediction for Frolov/EHT data | OPEN | No calibrated inference established |

## 9. Open questions and work plan

1. Derive a parameter-domain map in \((q/M,\ell/M)\) distinguishing no horizon, extremal horizon, and two-horizon cases; verify the admissible photon-orbit branches.
2. Certify root counts and root ordering with interval arithmetic or exact Sturm sequences, not only floating-point roots.
3. Derive the optical spatial metric and compare its geodesics with the null-geodesic equations.
4. Implement FEM on the existing octahedral and an icosahedral mesh; test convergence of the \(j=1,2,3\) eigenvalue clusters and multiplicities.
5. Study whether any discrete spectral quantity has a controlled relation to lensing observables. Keep this separate from the intrinsic Laplacian spectrum.
6. Only after these steps, consider comparison with EHT constraints; account for astrophysical emission models and observational nuisance parameters.

## 10. References

See [references/GEOM-BB-10_FROLOV_BIBLIOGRAPHY.md](../references/GEOM-BB-10_FROLOV_BIBLIOGRAPHY.md).

---
**Change log:** 2026-12-31 — initial dossier and finite numerical audit.

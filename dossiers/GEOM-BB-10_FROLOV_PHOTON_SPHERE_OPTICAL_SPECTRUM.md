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

## 5. BBGN discretization programme

The existing GEOM-BB-09 octahedral mesh can be radially scaled by \(r_{ph}\). An icosahedral mesh can be used as an independent symmetry comparison. On either family, assemble the surface stiffness and mass matrices \(K_h,M_h\) and solve
\[
 K_h u=\lambda_h M_hu.
\]
Compare the first eigenvalue clusters with \(j(j+1)/r_{ph}^2\), including multiplicities \(2j+1\). Report mesh level, maximum edge length, mass convention (consistent or lumped), eigenvalue errors and cluster splitting.

This is a discretization of the intrinsic round photon-sphere geometry. It does **not** by itself calculate the shadow, lensing transfer function, quasinormal modes, or a perturbation spectrum of the full four-dimensional spacetime. Such identifications require separate equations and proofs.

## 6. Reproducible finite audit

Run:
```bash
python certificates/geom_bb_10_frolov_photon_sphere_audit.py
```
The script:
- constructs the exact symbolic polynomial coefficients from the metric formula (with a symbolic expression documented in comments);
- computes positive real roots numerically for horizons and circular null orbits;
- rejects photon roots not in the exterior static region;
- reports the critical impact parameter for the outer admissible root;
- checks the Schwarzschild limit \((q,\ell)=(0,0)\): \(r_h=2M\), \(r_{ph}=3M\), \(b_{sh}=3\sqrt3M\);
- checks the Reissner–Nordström limit \(\ell=0\), where the outer photon radius is \((3M+\sqrt{9M^2-8q^2})/2\).

Numerical polynomial roots are **NUMERIC**, not exact root certificates. Exactness attaches to the derived polynomial and limiting formulas, not to floating-point outputs.

## 7. Evidence ledger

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

## 8. Open questions and work plan

1. Derive a parameter-domain map in \((q/M,\ell/M)\) distinguishing no horizon, extremal horizon, and two-horizon cases; verify the admissible photon-orbit branches.
2. Certify root counts and root ordering with interval arithmetic or exact Sturm sequences, not only floating-point roots.
3. Derive the optical spatial metric and compare its geodesics with the null-geodesic equations.
4. Implement FEM on the existing octahedral and an icosahedral mesh; test convergence of the \(j=1,2,3\) eigenvalue clusters and multiplicities.
5. Study whether any discrete spectral quantity has a controlled relation to lensing observables. Keep this separate from the intrinsic Laplacian spectrum.
6. Only after these steps, consider comparison with EHT constraints; account for astrophysical emission models and observational nuisance parameters.

## 9. References

See [references/GEOM-BB-10_FROLOV_BIBLIOGRAPHY.md](../references/GEOM-BB-10_FROLOV_BIBLIOGRAPHY.md).

---
**Change log:** 2026-12-31 — initial dossier and finite numerical audit.

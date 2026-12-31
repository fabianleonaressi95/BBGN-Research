> **Latest correspondence update (27 December 2026):** the principal Pellis direction is the rank-two Cartan domain (D^{IV}_5), its Bergman kernel/metric/invariant measure, restricted-root radial density, self-adjoint spectral problem, shell-localization versus spectral projections, and exact Q6/SU(2) covariance. The spherical Bessel-shell material below is retained as a separate comparison problem, not as the main GSR spectral model. See [GEOM-BB-11B-P](GEOM-BB-11B_PELLIS_EMAIL_2026-12-27_ACTION_ITEMS.md) for the accepted work plan and explicit mathematical requests.

# GEOM-BB-11A-P — Stergios Pellis: Golden Spheres Resonance audit and corrected equations

**Parent:** GEOM-BB-11 / PR #52  
**Tracking:** Issue #53  
**Primary source:** Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, dated 11 September 2025, SSRN 5473588.  
**Status:** critical reconstruction; the manuscript's claims are not treated as established physics.

## 1. Purpose

Integrate the Golden Spheres Resonance (GSR), Pellis Function, Golden Resonance Operator and prior nested-shell/Green–Kubo work with BBGN's spherical, quaternionic, Q6 and spectral programme. The first requirement is to repair internal convention conflicts before any physical interpretation or numerical fit is reused.

## 2. Radius/frequency convention: correction required

Let
\[
\varphi=\frac{1+\sqrt5}{2}>1.
\]
For a hierarchy of shrinking concentric spheres, the consistent convention is
\[
R_n=R_0\varphi^{-n},\qquad
A_n=4\pi R_0^2\varphi^{-2n},\qquad
V_n=\frac{4\pi}{3}R_0^3\varphi^{-3n}.
\]
A characteristic inverse-length/frequency scale therefore grows:
\[
\omega_n\propto R_n^{-1}=R_0^{-1}\varphi^n.
\]
If instead the hierarchy is indexed outward with increasing radii, all exponents must be reversed consistently. The source's table has radii increasing as \(1,\varphi,\varphi^2,\ldots\) while other equations describe \(R_n=R_0\varphi^{-n}\); its frequency column and prose also reverse the monotonicity in different places. These cannot be mixed in one sequence.

**Adopted convention in this dossier:** shrinking radii and increasing characteristic frequencies. The table must be regenerated from these formulas, not copied.

## 3. Surface, ball and shell are different domains

For consecutive radii \(R_n>R_{n+1}\), define shell thickness
\[
\Delta R_n=R_n-R_{n+1}
=R_0\varphi^{-n}(1-\varphi^{-1})
=R_0\varphi^{-(n+2)}.
\]
The surface \(S^2_{R_n}\), solid ball \(B_{R_n}\), and shell
\[
\mathcal A_n=\{x:R_{n+1}<|x|<R_n\}
\]
have different Laplacians, measures, spectra and boundary conditions. A formula derived for a one-dimensional interval is not automatically the radial spectrum of a three-dimensional spherical shell.

## 4. Correct radial spectral formulation

For a scalar Helmholtz mode in a spherical domain,
\[
-\Delta u=k^2u,
\qquad
u(r,\theta,\phi)=R_\ell(r)Y_{\ell m}(\theta,\phi),
\]
and
\[
R_\ell(r)=a j_\ell(kr)+b y_\ell(kr).
\]
The admissible \(k\) are roots of the boundary determinant determined by the actual conditions at both radii. For Dirichlet conditions on a shell:
\[
\det\begin{pmatrix}
j_\ell(kR_{n+1})&y_\ell(kR_{n+1})\\
j_\ell(kR_n)&y_\ell(kR_n)
\end{pmatrix}=0.
\]
For Neumann or mixed conditions, differentiate the radial functions and use the corresponding determinant.

The interval approximation
\[
k_{n,q}\approx\frac{q\pi}{\Delta R_n}
=\frac{q\pi\varphi^{n+2}}{R_0}
\]
is a **thin-shell / high-radial-mode approximation**, not an exact spherical-shell eigenvalue formula. It becomes exact only for the corresponding one-dimensional Dirichlet interval model. Curvature and angular momentum contribute additional terms.

On a sphere surface, by contrast,
\[
-\Delta_{S^2_R}Y_{\ell m}
=\frac{\ell(\ell+1)}{R^2}Y_{\ell m}.
\]
For a solid ball, radial roots of spherical Bessel functions depend on regularity at the origin and the outer boundary condition.

## 5. Pellis Function: convergence is not physical derivation

The manuscript uses surface-, volume- and higher-order-inspired geometric series such as
\[
A=\sum_{n\ge0}\varphi^{-2n}
=\frac{1}{1-\varphi^{-2}},\qquad
B=\sum_{n\ge0}\varphi^{-3n}
=\frac{1}{1-\varphi^{-3}}.
\]
These sums converge because their ratios have modulus below one. This proves convergence of those geometric series, not that a physical observable equals their weighted combination.

The manuscript's example with free integer weights (including a fit of the form \(202A-145B\)) is a numerical parameter choice. Unless the coefficients are derived independently from a specified action, mode degeneracies, boundary data or a selection principle, the agreement with \(\alpha^{-1}\) is a fit/coincidence, not a derivation of the fine-structure constant.

The third contribution \((3\varphi)^{-5n}\) and other correction terms require an independent dimensional and spectral derivation. They cannot be introduced solely because they improve a numerical fit.

## 6. Pellis Function and Golden Resonance Operator: operator requirements

A mathematically defined operator requires:
1. Hilbert space \(\mathcal H\) and inner product;
2. orthonormal mode basis and degeneracies;
3. domain and boundary conditions;
4. self-adjointness (or a declared non-self-adjoint/open-system framework);
5. explicit action/matrix elements;
6. spectrum, multiplicities and convergence of traces/expectations;
7. a physical rule fixing state coefficients and weights.

Writing a formal sum over \(|\psi_{n,m}\rangle\) does not by itself define a self-adjoint operator. If the operator is diagonal with freely chosen eigenvalues/weights, an expectation can be tuned to a target number; this does not explain that number.

## 7. Energy scaling audit

The source asserts that certain geometric factors cancel in the energy per harmonic. This must be recomputed from a specified field normalization and mode energy. For a classical wave, energy depends on the amplitude normalization, domain measure, dispersion and boundary conditions; it cannot be inferred from \(k\propto R^{-1}\) alone.

In particular, if the number of radial/angular modes increases with scale index or the mode amplitudes are selected freely, convergence of the total energy is not automatic. The previous audit flagged a divergent infinite energy sum under the stated unweighted mode assumptions. Any regularization must be physically motivated and stated before summation.

## 8. Green–Kubo and nested-shell response

The earlier BBGN/Pellis work includes a Green–Kubo treatment of nested shells. Its correct starting point is a response kernel or equilibrium correlation function, schematically
\[
\chi(\omega)=\int_0^\infty e^{i\omega t}
\langle A(t)B(0)\rangle\,dt,
\]
with the precise Kubo prefactors and equilibrium state fixed by the microscopic model.

For a Markov generator \(L\), integrated correlations are related to a resolvent on the mean-zero subspace, typically involving \((-L)^{-1}\), not automatically the inverse of a graph/surface Laplacian. Equality requires a specified generator, invariant measure, detailed balance or appropriate nonreversible theory, and a proved identification of operators.

The shell hierarchy must define inter-shell couplings and boundary exchange. A collection of independent spheres does not by itself produce a Green–Kubo transport law.

## 9. BBGN bridges to test

### 9.1 Spherical and icosahedral spectra

Compare:
- continuum sphere harmonics \(\ell(\ell+1)/R^2\);
- spherical-shell Bessel spectra;
- the exact \(S^3/2I\) invariant spectrum, with Molien series
\[
M(t)=\frac{1+t^{30}}{(1-t^{12})(1-t^{20})};
\]
- finite Q6/graph-Hodge spectra.

The previously recorded \(S^3/2I\) calculation uses
\[
\lambda_l=l(l+2),\qquad
m_l=(l+1)[t^l]M(t),
\]
with first positive eigenvalue 168 and multiplicity 13 under that scalar-Laplacian convention. Reproduce the convention and exact character calculation before claiming a GSR match. A match of one eigenvalue is not an intertwiner.

### 9.2 Discrete-to-continuum

Use the Q6 and octahedral mesh work as finite approximants only after specifying embeddings, measures, forms and comparison maps. Mosco convergence and spectral convergence are separate theorems to prove. The golden radial hierarchy is not automatically the same as the octahedral surface refinement.

### 9.3 Quaternionic and two-sheet structures

A possible comparison with quaternionic/icosahedral symmetry or the two-sheet Q6 involution must be made through an explicit representation and intertwiner. Similarity of golden-ratio constants is not enough to identify groups, representations or physical sectors.

## 10. Corrected equation ledger

| Quantity | Adopted formula / requirement | Status |
|---|---|---|
| Shrinking radii | \(R_n=R_0\varphi^{-n}\) | EXACT |
| Surface area | \(4\pi R_0^2\varphi^{-2n}\) | EXACT |
| Ball volume | \(4\pi R_0^3\varphi^{-3n}/3\) | EXACT |
| Characteristic inverse-radius frequency | \(\omega_n\propto\varphi^n/R_0\) | CONDITIONAL on dispersion |
| Shell thickness | \(R_0\varphi^{-(n+2)}\) | EXACT |
| Shell radial spectrum | Bessel determinant for declared BCs | EXACT formulation; roots to compute |
| \(q\pi/\Delta R_n\) | interval/thin-shell approximation | CONDITIONAL |
| \(\alpha^{-1}\) from Pellis weights | needs independent coefficient selection | OPEN |
| Golden Resonance Operator | needs Hilbert space/domain/self-adjointness | OPEN |
| Infinite energy convergence | depends on amplitudes, degeneracies and couplings | OPEN |
| Green–Kubo = inverse Laplacian | only under proved generator/operator hypotheses | CONDITIONAL |
| GSR = \(S^3/2I\) or Q6 spectrum | requires explicit intertwiner | OPEN |

## 11. Collaboration deliverables

1. Corrected, internally consistent radius/frequency table.
2. Explicit domain choice: surface, ball or shell, not a mixture.
3. Bessel-root computation for each stated boundary condition.
4. A fully defined Pellis Function and Golden Resonance Operator.
5. Derivation of all weights and coefficients without fitting to \(\alpha^{-1}\).
6. Corrected Green–Kubo derivation with generator and invariant measure.
7. Reproducible spectral comparison against \(S^3/2I\) and Q6, including multiplicities and error bounds.

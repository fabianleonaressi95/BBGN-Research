# GEOM-BB-11 — Möbiusons, polariton fluids and Lorentzian tetrad transport

**Status:** research dossier / draft  
**Branch:** `geom/mobiusons-polariton-fluids-lorentzian-tetrads`  
**Issue:** #51  
**Parent dossier:** GEOM-BB-10 (#49 / PR #50)  
**Epistemic convention:** PROVED / EXACT_CERTIFICATE / NUMERIC / CONDITIONAL / OPEN

## 0. Scope and central question

This dossier connects five distinct mathematical/physical layers:

1. Möbius topology in material director fields and in optical polarization-ellipse fields;
2. photon and exciton-polariton dynamics, including quantum fluids of light;
3. spacetime four-vectors and four-momentum;
4. vierbein/tetrad geometry, spin connection, curvature and torsion;
5. rotating spacetime benchmarks (Kerr and explicitly specified regular rotating metrics).

The intended bridge is **not** an identification of a Möbiuson with a photon, a polariton, or a PSU–Anti-Twin degree of freedom. The task is to define maps between their state spaces and prove which structures are preserved.

## 1. Three different meanings of “Möbius”

### 1.1 Material Möbiusons

Zhao, Tai, Wu and Smalyukh (Nature Physics 19, 451–459, 2023; DOI 10.1038/s41567-022-01851-1) report localized soliton–vortex assemblies in a nonpolar chiral liquid crystal. The director field is non-orientable and tangent to a Möbius-strip surface. The structures are reconstructed by nonlinear optical microscopy and modelled through Landau–de Gennes free-energy minimization. Their field-driven interconversions and motions are material nonequilibrium phenomena.

For a nonpolar nematic director, the local order parameter identifies
\[
\mathbf n\sim-\mathbf n.
\]
The order parameter is therefore a line (a point of \(\mathbb{RP}^2\)), not an oriented unit vector on \(S^2\). A closed path can reverse a continuous lift \(\mathbf n(s)\in S^2\) while returning to the same physical director. This is the basic topological mechanism behind non-orientability; the full Möbiuson is a three-dimensional field configuration with additional solitonic and singular structure.

### 1.2 Optical polarization Möbius strips

In a three-dimensional electromagnetic field, polarization ellipses can be traced around polarization singularity lines. The major/minor axes may form a non-orientable ribbon. Optical Möbius polarization structures have been experimentally reconstructed (Bauer et al., Science 347, 964–966, 2015; DOI 10.1126/science.1260635). Freund's analyses distinguish C-lines and L-lines and show different twist classes. Later work demonstrates variable Berry phases in Möbius-strip microcavities.

For a monochromatic field with complex amplitude \(\mathbf E\), the real electric field is \(\Re(\mathbf E e^{-i\omega t})\). At a generic point this traces an ellipse in the plane orthogonal to the local propagation direction in the transverse approximation. The ellipse's major axis is an unoriented line: \(\mathbf a\sim-\mathbf a\). Along a closed contour around a polarization singularity, the transported axis can return reversed. This is an optical polarization/topology statement, not a claim that the photon itself is a Möbius strip.

### 1.3 Möbius resonators and Berry phase

A physical Möbius-shaped optical microcavity can produce a geometric/Berry phase. The measured phase depends on polarization ellipticity and the path in polarization-state space; it is not universally fixed to \(\pi\). A Berry phase is a holonomy of a specified connection on a specified state bundle.

**Consequence:** the dossier must record separately (i) material director topology, (ii) polarization-ellipse topology, and (iii) resonator Berry holonomy. A common mathematical language is possible, but equivalence requires an explicit bundle map.

## 2. A minimal exact model of a Möbius line bundle

Let \(s\in[0,2\pi]\) parametrize a closed loop. Define a unit lift
\[
u(s)=\begin{pmatrix}\cos(s/2)\\\sin(s/2)\end{pmatrix},
\qquad P(s)=u(s)u(s)^T.
\]
Then
\[
u(2\pi)=-u(0),\qquad P(2\pi)=P(0).
\]
The physical unoriented line \(P(s)\) closes, while its oriented lift changes sign. This is the elementary Möbius line-bundle monodromy.

The exact finite calculation is recorded in `certificates/geom_bb_11_mobius_tetrad_audit.py`. It certifies this abstract line-bundle example only. It does **not** certify that a particular material Möbiuson, optical C-line, or BBGN field realizes this exact parametrization.

### 2.1 PSU–Anti-Twin comparison

The previously used two-sector algebra has an involution \(J_{AT}\) with
\[
J_{AT}^2=I,\qquad J_{AT}QJ_{AT}^{-1}=-Q.
\]
This is an algebraic sign-exchange relation. A Möbius monodromy is a holonomy of a line bundle around a closed path. To identify them, one must construct a bundle whose fibre carries the PSU sectors and show that its parallel transport around the relevant loop equals \(J_{AT}\), up to a stated gauge convention.

At present this identification is **OPEN**. A sign reversal by itself is insufficient: one must specify the base space, fibre, connection, transition functions, and observable.

## 3. Polaritons and quantum fluids of light

### 3.1 Exciton-polaritons

Exciton-polaritons in semiconductor microcavities are hybrid light–matter quasiparticles formed in the strong-coupling regime. They inherit photonic and excitonic properties, have a dispersion and effective mass, and interact through their matter component. They are generally driven-dissipative: pumping and losses are part of the physical model.

A common open-dissipative mean-field model is
\[
i\hbar\partial_t\psi=
\left[-\frac{\hbar^2\nabla^2}{2m_{\rm eff}}+V
+g_C|\psi|^2+g_R n_R
+\frac{i\hbar}{2}(R n_R-\gamma_C)\right]\psi,
\]
\[
\partial_t n_R=P-(\gamma_R+R|\psi|^2)n_R.
\]
Here \(\psi\) is the lower-polariton order parameter, \(n_R\) a reservoir density, \(P\) the pump, and \(\gamma_C,\gamma_R\) loss rates. Different experimental pumping regimes require different equations; the above is a representative reservoir-coupled model, not a universal polariton law.

The parameter \(m_{\rm eff}\) is a band/dispersion effective mass. It is not the invariant rest mass of a free photon. A free vacuum photon has null four-momentum; a cavity polariton is a medium-dependent quasiparticle.

### 3.2 Photon fluids

“Quantum fluid of light” also includes nonlinear optical systems in which photon–photon effective interactions are mediated by matter or a nonlinear optical response. This is not identical to an exciton-polariton condensate. The microscopic mechanism, dimensionality, dispersion, losses and interaction range must be specified.

### 3.3 Analogue gravity

In suitable hydrodynamic regimes, small perturbations (Bogoliubov modes) on a moving fluid background can obey a wave equation on an effective acoustic/analogue metric. Polariton experiments have realized subsonic/supersonic flows, horizons and rotating vortex-flow configurations.

This establishes **analogue spacetime dynamics for selected excitations**, not Einstein gravity, not a dynamical spacetime metric sourced by the polariton stress tensor, and not a solution of the Einstein equations. The analogy must state the field, background flow, dispersion regime, effective metric and deviations from Lorentz invariance.

## 4. Four-vectors and four-momentum

Use signature \((-+++ )\) unless a source explicitly states otherwise:
\[
x^\mu=(ct,\mathbf x),\qquad
p^\mu=(E/c,\mathbf p),\qquad
p_\mu p^\mu=-m^2c^2.
\]
For a free photon in vacuum, \(m=0\) and \(p_\mu p^\mu=0\), hence \(E=c|\mathbf p|\). In a medium, the canonical wave four-vector, kinetic energy-momentum, and quasiparticle crystal momentum need careful distinction; Abraham/Minkowski momentum questions cannot be settled by relabelling a polariton's effective mass.

For electromagnetism in vacuum, the symmetric stress-energy tensor (with conventions fixed consistently) is
\[
T^{\mu\nu}_{\rm EM}
=\frac{1}{\mu_0}\left(
F^{\mu\alpha}F^\nu{}_{\alpha}
-\frac14 g^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}
\right)
\]
for the corresponding metric/sign convention. In curved spacetime, the covariant conservation law is modified by exchange with matter/current:
\[
\nabla_\mu T^{\mu\nu}_{\rm EM}
=-F^{\nu}{}_{\lambda}J^\lambda
\]
(up to the chosen sign convention for the Lorentz-force density). The combined field-plus-matter stress-energy is conserved when the matter equations are included.

For driven-dissipative polaritons, the condensate subsystem alone is not closed: pump, reservoir, cavity and output channels exchange energy and momentum. A covariant stress tensor for the effective polariton field must therefore be derived from a specified action or balance law, not copied from the vacuum Maxwell tensor.

## 5. Vierbein, tetrad and Cartan transport

Let \(e^a{}_{\mu}\) be a vierbein and \(e_a{}^\mu\) its inverse:
\[
g_{\mu\nu}=\eta_{ab}e^a{}_{\mu}e^b{}_{\nu},
\quad e_a{}^\mu e^a{}_{\nu}=\delta^\mu_\nu,
\quad e_a{}^\mu e^b{}_{\mu}=\delta_a^b.
\]
A spacetime vector and its local Lorentz components are related by
\[
p^a=e^a{}_{\mu}p^\mu,\qquad
p^\mu=e_a{}^\mu p^a.
\]
The local components are measured in the orthonormal tangent frame. The vierbein is not a second spacetime coordinate system; it is a local frame field.

For a Lorentz connection \(\omega^a{}_b\), define
\[
T^a=de^a+\omega^a{}_b\wedge e^b,
\qquad
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
In torsion-free general relativity, \(\omega\) is the Levi-Civita spin connection determined by the tetrad. In Einstein–Cartan or other torsionful models, the connection has independent torsion degrees of freedom and requires field equations/sources.

The electromagnetic field strength is a two-form \(F=dA\) locally, with
\[
dF=0,\qquad d\star F=\star J
\]
in a convention where the current 3-form and units are absorbed into \(J\). In a tetrad basis, \(F_{ab}=e_a{}^\mu e_b{}^\nu F_{\mu\nu}\). Maxwell's equations are generally covariant; tetrads are particularly useful for local polarization/spinor decompositions and coupling to spinorial fields.

## 6. A controlled bridge: from optical polarization to tetrad holonomy

A viable research route is:

1. Choose a specified optical field \(F_{\mu\nu}(x)\) and a polarization-singularity contour \(C\).
2. Construct the polarization ellipse along \(C\), including the unoriented major/minor axes.
3. Define a real line bundle (or an appropriate rank-two polarization bundle) over \(C\), with transition functions and a connection.
4. Compute its holonomy and topological index.
5. Separately choose a spacetime metric and tetrad along a ray/loop, and compute Lorentz/spin holonomy.
6. Compare the two holonomies only after specifying a representation map from the polarization bundle to the tetrad/spin bundle.
7. Test whether the resulting representation contains the BBGN PSU–Anti-Twin involution as a monodromy operator.

This route distinguishes geometric phase in polarization space from spacetime parallel transport. They can couple in curved optics, but are not automatically identical.

## 7. Kerr and regular rotating geometries

Kerr is the vacuum rotating solution of Einstein's equations. The static charged Frolov metric used in GEOM-BB-10 is not, by itself, a rotating solution. “Rotating Frolov” is not a unique metric specification: different rotating regular metrics and generating procedures can yield different stress tensors, cores, horizons and causal structures.

The next dossier stage must select an explicit metric \(g_{\mu\nu}(M,a,q,\ell,\ldots)\), compute its tetrad, curvature invariants, horizon structure and Einstein tensor, and check regularity in a stated domain. Only then can one calculate null geodesics, polarization transport, frame dragging and wave spectra. Do not identify an analogue polariton vortex horizon with a Kerr event horizon.

## 8. Reproducible certificate

Run:
\`\`\`bash
python certificates/geom_bb_11_mobius_tetrad_audit.py
\`\`\`

The script uses exact rational/symbolic checks for:
- the half-angle lift sign reversal and closed projector;
- preservation of the Minkowski norm under a symbolic Lorentz boost;
- vierbein/inverse identities for a simple diagonal tetrad;
- the algebraic sign-flip identity for an abstract involution.

The script is a **finite algebraic consistency certificate** for these toy constructions. It does not derive Maxwell, Gross–Pitaevskii, Einstein–Cartan, a physical Möbiuson solution, or a Kerr/Frolov rotating metric.

## 9. Epistemic status

| Claim | Status |
|---|---|
| Material Möbiusons exist in chiral liquid-crystal director fields | **SOURCE-ESTABLISHED** (published experiment/model) |
| Optical polarization Möbius strips exist | **SOURCE-ESTABLISHED** (published experiments and analyses) |
| Abstract Möbius line-bundle sign monodromy | **PROVED** |
| Polaritons are hybrid light–matter quasiparticles with effective dispersion and interactions | **SOURCE-ESTABLISHED** |
| Selected polariton-fluid perturbations admit analogue-metric descriptions | **CONDITIONAL / SOURCE-ESTABLISHED** for the stated hydrodynamic regimes |
| Free vacuum photon has null four-momentum | **PROVED** |
| Vierbein maps spacetime tensors to local Lorentz components | **PROVED** |
| Optical Möbius holonomy equals PSU–Anti-Twin | **OPEN** |
| Polariton effective mass is photon rest mass | **FALSE** |
| Quantum fluid of light derives Einstein gravity | **OPEN / not established** |
| One covariant BBGN action unifies Maxwell, polaritons and Einstein–Cartan | **OPEN** |
| Unique rotating Frolov metric follows from the static Frolov ansatz | **OPEN / not specified** |

## 10. Primary references

See `references/GEOM-BB-11_MOBIUS_POLARITON_TETRAD_BIBLIOGRAPHY.md`.

## Change log

- 2026-12-31: Initial dossier created. Explicit separation of material Möbiusons, optical polarization Möbius strips, polaritons, vacuum photons, and Lorentzian tetrads.

> **Latest correspondence update (13 December 2026):** this document's 2025 axial-torsion/β discussion is historical and secondary. Rizzo's current work is the December 2026 metric General Singularity draft plus a separate first-order tetrad/independent-Lorentz-connection action with auxiliary (F), an Euler 4-form and a perturbative Schwarzschild-exterior vacuum-torsion example. See [GEOM-BB-11B-R](GEOM-BB-11B_RIZZO_EMAIL_2026-12-13_ACTION_ITEMS.md) for his exact requests, equations, corrections and audit order. Do not treat (areta=4/3), 4 meV or 2 TeV as definitive predictions; Rizzo explicitly calls the 4 meV value a calibration and flags the earlier 2 TeV value as incompatible for the same mode.

# GEOM-BB-11A-R — Alessandro Rizzo: General Theory of Singularity audit

**Parent:** GEOM-BB-11 / PR #52  
**Tracking:** Issue #53  
**Status:** independent technical audit; no endorsement of unverified claims  
**Source family:** Alessandro Rizzo, *On a Unified Geometric Field Equation: The General Theory of Singularity*; *The Foundations of the General Theory of Singularity*; related torsion/spectral manuscripts.

## 1. Scope and version control

This file concerns Alessandro Rizzo's General Theory of Singularity (GS) programme, not unrelated works by other authors named Rizzo. The central proposal is a torsionful Riemann–Cartan framework with Nieh–Yan topology, a proposed unified geometric field equation, and claims about regularity, gauge couplings and spectral stability.

Related works in the same programme include *On a Unified Geometric Field Equation: The General Theory of Singularity* (February 2025), *The Foundations of the General Theory of Singularity* (revised 2025), *On the Omission of the β-Term in the Field Equation: Consequences and Revised Predictions* (April 2025), *Spacetime Axial Torsion as a Spin-Coupled Vector Field and the Vortex Geometry of General Relativity* (June 2025), and the earlier *On the Vacuum Hydrodynamics of Moving Bodies* (2023). The last title is relevant to the vacuum-fluid/phonon analogy, but it must not be conflated with a demonstrated microscopic photon fluid or with the later torsion action.

The papers are version-sensitive. In particular, the May 2025 *Foundations* manuscript includes a derivative torsion term
\[
S_T\supset \frac{1}{2\kappa^2}\int d^4x\sqrt{-g}\,
\bar\beta M_{\rm Pl}^{-2}(\nabla_aT_b)(\nabla^aT^b),
\]
which must not be dropped when reproducing calculations. Rizzo's April 2025 note explicitly states that restoring the omitted term changes the torsion dynamics and voids earlier numerics. This is a source-version correction that the audit must respect, not an independently validated physical result. The omission changes the differential order and spectrum; numerics from the incomplete action cannot be carried forward as verification of the revised model.

## 2. Objects that must be kept distinct

- Metric \(g_{\mu\nu}\), coframe/vierbein \(e^a{}_{\mu}\), and independent Lorentz connection \(\omega^{ab}{}_{\mu}\).
- Torsion 2-form \(T^a=de^a+\omega^a{}_b\wedge e^b\).
- Contorsion \(K^a{}_b=\omega^a{}_b-\omega^a{}_b(e)\).
- Torsion tensor, its trace vector, axial vector and tensor irreducible part.
- Curvature of the full connection \(\widehat R(\omega)\), versus Levi-Civita curvature \(R(g)\).

A torsion-vector model with \(T_a\) treated as an independent Proca-like field is not automatically equivalent to a general Riemann–Cartan theory with independent connection. The variational variables and constraints must be declared before comparing field equations.

## 3. Unified field equation and curvature bookkeeping

The programme has used a compact schematic equation of the form
\[
(\widehat R-\nabla K+K^2)_{AB}=0,
\]
alongside Einstein-like equations with torsion contributions. These expressions require a precise index convention and derivation from an action.

The full curvature already contains contorsion:
\[
\widehat R^a{}_b
=R^a{}_b(\omega_{\rm LC})
+D_{\rm LC}K^a{}_b
+K^a{}_c\wedge K^c{}_b.
\]
Therefore a further subtraction/addition of \(\nabla K\) and \(K^2\) can double-count terms unless the hatted curvature in the compact equation is defined differently. The symmetric and antisymmetric parts of the Ricci tensor, contractions, and boundary terms must all be tracked.

**Required result:** derive the metric/coframe equation and connection equation independently from one stated action, then show exactly how (or whether) the proposed UFE follows.

## 4. Action audit

A representative action in the May 2025 *Foundations* text is
\[
S=\frac{1}{2\kappa^2}\int_M\!\sqrt{-g}\left[
R-\frac{1}{\chi}T_aT^a
+\bar\beta M_{\rm Pl}^{-2}(\nabla_aT_b)(\nabla^aT^b)
\right]d^4x
+2\pi N\,I_{NY}.
\]
This is to be treated as the author's stated model, not as an independently verified action. The audit must settle:
1. Is \(T_a\) the trace of the torsion of an independent connection, an independent vector field, or a constrained composite?
2. Which connection defines \(\nabla_aT_b\)?
3. Does the Nieh–Yan contribution vary in the bulk or only at the boundary under the declared boundary conditions?
4. Are the metric and connection variations independent, and are all surface terms included?
5. Are dimensions and normalization of \(I_{NY}\), \(N\), \(\chi\), \(\bar\beta\), and \(M_{\rm Pl}\) consistent?

## 5. Nieh–Yan term

With coframe \(e^a\), torsion \(T^a\), and curvature \(R^{ab}\), the Nieh–Yan 4-form is conventionally
\[
\mathcal N_{NY}=d(e_a\wedge T^a)
=T_a\wedge T^a-e_a\wedge e_b\wedge R^{ab}.
\]
It is exact as a differential form. A nonzero integral/quantized flux therefore requires a specified manifold, boundary, global bundle data, boundary conditions and normalization. One must not infer integer quantization merely from writing an exact form. The manuscript's alternate expression as \(dC^{(3)}\) and its flux condition must be reconciled with this standard identity and the chosen torsion irreducible sector.

## 6. Stability and the claimed \(\bar\beta=4/3\)

The manuscript argues for a preferred value \(\bar\beta=4/3\) using transverse/longitudinal decomposition, ghost/tachyon conditions, gradient causality and an RG fixed point. The audit must reproduce the quadratic action with consistent signature and integrations by parts.

A condition such as
\[
1<\bar\beta\leq\frac43
\]
does not by itself select the endpoint unless an additional equality/decoupling condition is independently derived. A claimed non-propagating longitudinal mode must be demonstrated by the constrained Hamiltonian or propagator, not inferred solely from a coefficient becoming zero. The beta function and its fixed point are perturbative claims requiring derivation and scheme specification.

**Status:** author's claim; independent proof OPEN.

## 7. Spectral/zeta programme

The earlier spectral claim \(\zeta_T(s)=\zeta(s)\) requires:
- an explicitly defined operator \(D_T\) and Hilbert space;
- a self-adjoint realization and domain;
- boundary conditions and treatment of zero modes;
- correct spectral shift/normalization (including the claimed shift to the critical half-plane);
- proof that multiplicities and spectra match, not merely a symmetry or a formal functional equation;
- reproducible exact/numerical data and error bounds.

Symmetry of a formal expression does not imply self-adjointness. Agreement of selected poles or functional equations does not prove equality of spectral zeta functions. The prior audit also flagged that the revised derivative term changes the operator and invalidates unqualified reuse of calculations from an earlier action.

**Status:** OPEN pending a complete operator-theoretic proof and reproducible computation.

## 8. Other claims requiring independent verification

- Dimensional reduction/Kaluza–Klein gauge identification and integer level assignments.
- Flux-to-coupling relations and all normalization factors.
- Fractional derivative variants such as \((dx)^\beta\): define a coordinate-invariant calculus, measure, action and variational principle before interpreting them geometrically.
- Regular black-hole solution: verify field equations, curvature/torsion invariants, geodesic completeness and matter/energy conditions for the exact metric.
- Observational predictions (Yukawa range/strength, birefringence, Faraday rotation): reproduce parameter fits and compare with current bounds using the same conventions.

## 9. Connection to GEOM-BB-11

The legitimate shared language is Cartan geometry:
\[
g=\eta_{ab}e^a\otimes e^b,\quad
T^a=de^a+\omega^a{}_b\wedge e^b,\quad
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
This provides a natural interface with the tetrad module. A polariton/optical field may couple to this geometry only after specifying its covariant action and stress-energy. Rizzo's torsion model does not by itself prove a photon–graviton fluid or a Maxwell–Einstein unification.

## 10. Epistemic ledger

| Statement | Status |
|---|---|
| Rizzo proposes a torsionful Riemann–Cartan framework with Nieh–Yan term | SOURCE-CLAIM |
| Revised *Foundations* action contains a derivative torsion term | SOURCE-CLAIM (manuscript text) |
| Full curvature contains \(DK+K\wedge K\) relative to Levi-Civita curvature | PROVED (Cartan identity) |
| Compact UFE follows from the stated action | OPEN |
| Nieh–Yan flux is quantized under the stated assumptions | OPEN |
| \(\bar\beta=4/3\) is uniquely required by stability | OPEN |
| \(\zeta_T(s)=\zeta(s)\) | OPEN |
| Claimed gauge couplings and regular black-hole solution follow | OPEN |
| Rizzo programme can be compared with BBGN tetrad/torsion constructions | CONDITIONAL; requires common variables/action |

## 11. Source trail

- *On a Unified Geometric Field Equation: The General Theory of Singularity* (February 2025): [author profile/publication listing](https://www.researchgate.net/profile/Alessandro-Rizzo-19).
- *The Foundations of the General Theory of Singularity* (revised May 2025): [manuscript record](https://www.researchgate.net/publication/387053887_The_Foundations_of_the_General_Theory_of_Singularity).
- *On the Omission of the β-Term in the Field Equation: Consequences and Revised Predictions* (April 2025): listed in [Rizzo's publication profile](https://www.researchgate.net/profile/Alessandro-Rizzo-19).
- *A Complete Proof of the Equivalence ζ_T(s)=ζ(s)*: [manuscript record](https://www.researchgate.net/publication/380210765_A_Complete_Proof_of_the_Equivalence_zeta_Ts_zetas_for_the_Validity_of_the_Riemann_Hypothesis).

These are author-uploaded preprints/manuscripts. Their presence is evidence of the programme and its claims, not peer-reviewed validation of those claims.

## 12. Collaboration deliverables

1. Versioned action and exact conventions.
2. Independent coframe/metric and connection variations.
3. Nieh–Yan global/boundary derivation.
4. Quadratic Hamiltonian and propagator with constraints.
5. Spectral operator/domain/zeta proof or explicit correction.
6. Reproducible scripts, input data and parameter tables.

# GEOM-BB-12 — Frolov–Poincaré–Celestial Bridge
## Global Lorentzian geometry, local affine transport, celestial directions, Möbius structure and spectral geometry

**Status:** programme specification / research roadmap. This document is a coordination layer, not a claim that the full global-to-discrete equivalence has already been proved.

**Purpose.** The Frolov–Poincaré–celestial construction is the common geometric bridge intended to connect the three coordinated research documents/programmes: (i) Rizzo's Lorentzian/affine and gravitational programme, (ii) Pellis's Cartan-IV/Bergman and operator-theoretic programme, and (iii) the BBGN discrete-geometric programme (Q6, transport, Hodge and incidence). These are complementary parts of one construction, not independent projects.

## 1. Dependency graph

```text
GLOBAL LORENTZIAN GEOMETRY (Frolov-type geometries)
    |  metric, throat/exterior, null geodesics, optical geometry,
    |  regularity, boundary conditions and global causal structure
    v
LOCAL RELATIVISTIC GEOMETRY (Poincare/Lorentz)
    |  tetrads, coframes, four-momentum, Lorentz transformations,
    |  affine transport, connection, curvature, torsion and holonomy
    v
CELESTIAL DIRECTION GEOMETRY
    |  null directions at an observer, celestial S^2, oriented frames,
    |  projective action and aberration
    v
MOBIUS / DOUBLE-COVER / VESICA STRUCTURES
    |  CP^1 <-> S^2, PSL(2,C) action, SU(2) spin lift,
    |  deck/antipodal involution, PSU-Anti-Twin conventions,
    |  oriented two-sheet bookkeeping and Vesica matching
    v
DISCRETE GEOMETRIC MODEL (Q6 / BBGN / B7 / Fano)
    |  vertices, directed edges, square/cube circuits, sectors,
    |  affine edge maps, exact incidence and Hodge operators
    v
CARTAN-IV / BERGMAN / SPECTRAL MODEL
       D^IV_5, rank-two radial geometry, invariant measure,
       shell multipliers vs spectral projections, self-adjoint domains
```

The arrows denote mathematical constructions to be specified and tested. They must not be presented as already-proved equivalences.

## 2. Three coordinated documents and their roles

### A. Rizzo — Lorentzian dynamics and affine/gravitational transport
Connect the global spacetime geometry to local tetrad data and directed affine transport. Priority work from the 13 December 2026 correspondence:
- actual Q6 cap-0/cap-7 directed-edge data ((U_e,E_e)), bases, circuits, comparison paths, weights and energy definitions;
- compare full affine holonomies ((H,b)), including the class of (b) modulo ({\rm im}(I-H)), not only rotation angles;
- reproduce the six-path affine Bianchi closure on all 160 Q6 cubes with explicit orientation conventions;
- independently derive the first-order tetrad/connection action, including signs, coefficient 4, (dF) terms and boundary terms;
- audit the perturbative Schwarzschild-exterior torsion solution and distinguish perturbative results from nonlinear claims;
- keep the metric General Singularity draft, torsionful first-order action, and 2025 axial-torsion model as distinct formulations until their equivalence is proved.

The previously supplied Vesica/Q6-RC PDF was reported to contain cap torsion/energy values but not the per-edge (U_e,E_e) data. Do not invent these missing matrices or vectors. The numerical energy checks (6(1.308)^2=10.265184) and (6(2.326)^2=32.461656) are consistency checks only, not a substitute for the underlying edge data.

### B. Pellis — Cartan IV, Bergman geometry and operator theory
Connect the observer/celestial and projective direction picture to the invariant geometry and spectral operators. Priority work from the 27 December 2026 correspondence:
- preserve and audit the original Pellis Functions/GSR equations equation-by-equation; do not silently replace or discard them;
- derive the Cartan-IV domain (D^{IV}_5=SO_0(5,2)/(SO(5)\times SO(2))), rank two, its Bergman kernel, metric, invariant measure, distance normalization, maximal abelian coordinates and Weyl chamber;
- derive restricted-root multiplicities and the radial Jacobian (the proposed (J(t_1,t_2)=\sinh(t_1-t_2)\sinh(t_1+t_2)\sinh^3(t_1)\sinh^3(t_2)) remains to be verified);
- establish the closed quadratic form, self-adjoint realization and spectral type; do not infer discreteness merely from bounded complex coordinates;
- distinguish geometric shell multipliers (P_{m,n}) from spectral projections (E_\Delta(-\Delta_B)); prove commutation/reduction before identifying their weights;
- verify scalar Q6 antipodal double-cover intertwining exactly, then separately derive SU(2) deck covariance using the actual directed edge transporters and reverse-edge convention;
- preserve the GSR fine-structure formula as a numerical hypothesis until the coefficients have an independent geometric/operator derivation.

### C. BBGN — discrete bridge and exact combinatorics
Provide the finite, reproducible layer between continuum geometry and operator models:
- Q6=((\mathbb Z_2)^6), 64 vertices, 192 edges, 240 squares, 160 cubes; document orientations and chain conventions;
- retain the established incidence/Hodge baseline and exact identities, but label any proposed continuum interpretation separately;
- keep the B7 heptagonal-bipyramid construction, BGTD/Cartan bridge, Fano incidence and Q6 sectors as separate modules connected by explicit maps;
- retain the Fano design (D=\{0,1,3\}), the two-channel/left-right interpretation and the 64-to-60 construction as conjectural/under-audit until their exact maps and commutative diagrams are supplied;
- record the B7-to-Q6 bridge and its current limitations: the flat Q6 transport result and the absence of direct active Fano_L–Fano_R squares do not establish full transport/cobordism equivalence.

## 3. Möbius, celestial sphere, double cover and PSU–Anti-Twin

This is a required part of the unifying bridge, not an optional appendix.

1. **Celestial sphere and projective null directions.** At a fixed observer, future null directions are represented by a celestial (S^2). The projective spinor description identifies (S^2) with (mathbb{CP}^1). Fix the observer tetrad and normalization before comparing different observers.
2. **Möbius action.** The proper orthochronous Lorentz group acts on celestial directions through its spin cover (SL(2,\mathbb C)), with projective action (PSL(2,\mathbb C)) on (mathbb{CP}^1). Separate the exact group-theoretic statement from any proposed physical interpretation of the two-sheet construction.
3. **SU(2) lift and antipodal/deck map.** The compact rotation subgroup lifts to (SU(2)). Specify whether the involution is the antipodal map (n\mapsto -n), a deck transformation on Q6, or a fibre exchange; these are not automatically identical. State the representation and convention explicitly.
4. **PSU–Anti-Twin.** Preserve the user's PSU–Anti-Twin sign/permutation construction as a named model to be formalized. Define its state space, action, involution, sign convention and invariant observables before asserting that it solves an electromagnetic or gravitational problem. Do not infer a Maxwell/Einstein solution from group covariance alone.
5. **Vesica geometry.** Keep the planar Vesica (S^1) and a spherical throat (S^2) distinct. Equality of characteristic radii is a hypothesis, not a topological identity. For a throat, specify the regular minimum (r(0)>0,r'(0)=0,r''(0)>0), lapse regularity, tetrad/connection matching, orientations and boundary terms. The Nieh–Yan identity is
   [
   d(e_a\wedge T^a)=T_a\wedge T^a-e_a\wedge e_b\wedge\Omega^{ab}.
   ]
   Flux claims require the complete world-tube/boundary calculation; a trace-torsion perturbation does not by itself establish a nonzero leading axial flux.
6. **Orientation-sensitive holonomy.** For (A=U_{\rm ref}(C)), (B=U_{\rm tot}(C)), (V=A^{-1}B), reversal gives (V_{\rm rev}=AB^{-1}=AV^{-1}A^{-1}). Trace observables alone lose orientation information. Retain the oriented spin/observer data, especially for affine and boost components.

## 4. Frolov–Poincaré–celestial bridge: required mathematical interfaces

### Interface I — global to local
Choose a specific Frolov-type metric and state the coordinate patch, signature, units, regularity assumptions and boundary conditions. Construct an orthonormal coframe (e^a), dual frame, Levi-Civita connection and curvature. If an independent connection is used, distinguish it from the Levi-Civita one and calculate torsion explicitly.

### Interface II — local to celestial
For an observer field (u^a), define the normalized null direction (k^a=\omega(u^a+n^a)), with (u\cdot n=0) and (n\cdot n=1), under the chosen signature. Derive the induced Lorentz/Möbius action on (n\in S^2\simeq\mathbb{CP}^1). Specify aberration, spin-frame and orientation conventions.

### Interface III — celestial to discrete
Give an explicit sampling/map from oriented celestial directions (or a finite invariant subset) to Q6/B7 data. State what is preserved: adjacency, orientation, incidence, metric, transport, measure, or only a selected subset. Do not claim a global discretization until injectivity/surjectivity and error bounds are established.

### Interface IV — discrete to Cartan/spectral
Define the map from discrete cochains/operators to the Cartan-IV Hilbert space or a controlled family of approximations. Specify inner products, measures, operator domains and convergence mode (strong resolvent, norm resolvent, quadratic-form/Mosco, or another justified notion). A finite-dimensional intertwiner is not by itself a continuum limit.

## 5. Status labels and evidence rules

Use the project's epistemic labels consistently:
- **PROVED:** complete proof with hypotheses and conventions.
- **EXACT_IDENTITY / EXACT_CERTIFICATE:** finite or symbolic identity with reproducible certificate.
- **NUMERICAL:** computed result with precision, code and seeds.
- **CONDITIONAL:** follows only under stated assumptions.
- **OPEN:** missing proof, data, map, or reproducibility.

Do not turn numerical agreement into derivation, a kinematic example into physical evidence, or a proposed continuum correspondence into a theorem. Preserve provenance and attribution: original Pellis results, Rizzo proposals, BBGN constructions, independent verifications, corrections and conjectures must be separately identified.

## 6. Immediate work packages

| ID | Work package | Lead/interface | Status |
|---|---|---|---|
| BB12-01 | Fix Frolov metric, patch, signature and boundary data | Global geometry | OPEN |
| BB12-02 | Derive tetrad/connection/curvature and distinguish torsionful formulation | Rizzo | OPEN |
| BB12-03 | Derive celestial (S^2\simeq\mathbb{CP}^1) and Lorentz/Möbius action with conventions | Poincaré–celestial | OPEN |
| BB12-04 | Formalize Möbius, SU(2) lift, antipodal/deck involution and PSU–Anti-Twin | Shared | OPEN |
| BB12-05 | Specify Vesica (S^1), throat (S^2), matching and Nieh–Yan flux | Rizzo/shared | OPEN |
| BB12-06 | Recover actual Q6 cap-0/cap-7 ((U_e,E_e)) data and reproduce affine holonomies | Rizzo/BBGN | OPEN |
| BB12-07 | Reproduce affine Bianchi identity on all 160 cubes | Rizzo/BBGN | OPEN |
| BB12-08 | Derive Cartan-IV Bergman data, root multiplicities and radial measure | Pellis | OPEN |
| BB12-09 | Establish shell/spectral projection relation and self-adjoint operator | Pellis | OPEN |
| BB12-10 | Prove Q6/B7 sampling and discrete-to-continuum approximation | BBGN/shared | OPEN |
| BB12-11 | Audit original GSR/Pellis Functions and coefficient provenance | Pellis | OPEN |
| BB12-12 | Produce one commutative diagram and interface tests across all three documents | Shared | OPEN |

## 7. Bibliographic and provenance discipline

Build a source register for: Frolov's exact geometry/model intended by the collaborators; Poincaré/Lorentz group and spinor/Möbius celestial sphere; Cartan bounded symmetric domains and Bergman geometry; discrete Hodge/graph connections and affine holonomy; Nieh–Yan/torsion; original Pellis Functions/GSR; Rizzo's metric and first-order actions; BBGN Q6/B7/Fano dossiers. Record exact editions, DOI/arXiv/URLs and the proposition each source supports. Do not cite a broad author name as support for a formula without locating the actual source.

## 8. Acceptance criteria

GEOM-BB-12 is ready for scientific claims only when:
- every arrow in the dependency graph has an explicit definition and a proved or clearly conditional preservation statement;
- Möbius/projective, spin-lift, deck and antipodal actions are not conflated;
- all affine edge data and orientation conventions are available and reproducible;
- Cartan-IV measure/operator/domain are independently derived;
- shell multipliers and spectral projections are kept distinct unless a commutation/reduction theorem is proved;
- the three collaborator documents retain their original contributions and provenance;
- all results carry the appropriate epistemic status.

**Repository rule:** keep the working PR open and draft until the user explicitly authorizes otherwise. Never merge automatically.

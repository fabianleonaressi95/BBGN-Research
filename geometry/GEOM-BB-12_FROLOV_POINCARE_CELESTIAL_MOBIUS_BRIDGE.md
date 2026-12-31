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


## 9. PSU–Anti-Twin as the organizing principle (not a downstream module)

**Structural correction:** PSU–Anti-Twin is not merely one item after Möbius. It is the proposed two-sheet organizing architecture within which the global Lorentzian, local Poincaré, celestial/projective, Möbius, Vesica, discrete Q6/B7 and Cartan/spectral descriptions must be compared. The dependency graph in §1 is therefore a sequence of interfaces inside a doubled structure, not a one-way chain that introduces Anti-Twin only near its end.

### 9.1 Preserve the user's two-sheet geometric seed

The previously used geometric state is
[
X=(x,y,\ell,\theta,s),\qquad s\in\{+1,-1\},
]
with sheet exchange
[
\tau(x,y,\ell,\theta,s)=(x,y,\ell,\theta,-s),\qquad \tau^2=I.
]
The Möbius seam is
[
(0,s)\sim(2\pi,-s),\qquad
M(\theta,s)=(\theta+2\pi,-s),\qquad
M^2(\theta,s)=(\theta+4\pi,s).
]
Thus one circuit exchanges sheets and two circuits restore the sheet label. The even/odd decomposition of a field is
[
\Phi_+=\tfrac12(\Phi+\tau^*\Phi),\qquad
\Phi_-=\tfrac12(\Phi-\tau^*\Phi).
]
These are exact algebraic consequences once the involution and field action are defined. They do not, by themselves, establish a physical field equation.

The user's geometric interpretation to preserve is that the two sheets overlap in a Vesica Piscis construction. Keep the two circles/sheets and their overlap as geometric data; do not identify the planar Vesica circle with a spherical spacetime throat without a separate map and regularity proof.

### 9.2 PSU is not yet expanded: do not fabricate its name or meaning

The prior project record uses the label **PSU**, but no authoritative expansion of that acronym was supplied. Preserve the label exactly and mark its formal definition as **OPEN**. In particular, do not silently replace it with a familiar group name or assume that it means a specific unitary/projective group.

The mathematical task is to specify PSU by its actual data:
- carrier/state space and its geometric variables;
- action on the two sheets and on orientation/phase/scale variables;
- composition law and any quotient or projectivization;
- invariant bilinear/Hermitian form, if one is intended;
- relation to the Anti-Twin involution;
- observable algebra and physical interpretation, if any.

Until these are supplied, use “PSU sector” as the user's model name, not as a fully defined standard mathematical object.

### 9.3 Keep three involutions/actions distinct until a theorem identifies them

There are at least three candidate operations in the previous constructions:

1. **Geometric sheet exchange**
   [
   \tau_s:(x,y,\ell,\theta,s)\mapsto(x,y,\ell,\theta,-s).
   ]

2. **Q6 antipodal/complement involution**
   [
   J(v)=v+\mathbf1\pmod2=63-v,
   \qquad v\in(\mathbb Z_2)^6.
   ]
   It pairs the 64 vertices into 32 complementary pairs and commutes with the standard Q6 adjacency/Laplacian.

3. **Doubled-space Anti-Twin**
   [
   Q_6^{AT}=Q_6\times\{+1,-1\},\qquad
   \mathsf{AT}(v,s)=(J(v),-s).
   ]
   This acts on 128 states and combines complement with sheet exchange.

These maps are compatible candidates, not automatically the same map. Prove their commutation, quotient relations and induced actions on edges, squares, cubes, cochains and transporters. In particular, distinguish the antipodal map on the celestial sphere (n\mapsto-n) from Q6 complement (J), and from the sheet flip (\tau_s). Any identification must be given by an explicit equivariant map.

### 9.4 Doubled operators and parity sectors

For a two-sheet graph/operator model, retain the general block form
[
\mathcal L=
\begin{pmatrix}
L_+&C\\ C^T&L_-
\end{pmatrix},\qquad
S=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
]
The symmetric case requires (L_+=L_-) and (C=C^T) (with compatible domain/inner-product conventions), giving ([\mathcal L,S]=0). Then the sheet-even and sheet-odd subspaces reduce the operator, with effective blocks (L+C) and (L-C). In general, if the commutator is nonzero, these are not invariant sectors and must not be used as if they decoupled.

For Q6, define
[
P_\pm=\tfrac12(I\pm J),\qquad
\mathcal H_6=\mathcal H_+\oplus\mathcal H_-.
]
For the standard translation-invariant Q6 adjacency/Laplacian, the Walsh characters satisfy
[
A\chi_S=(6-2|S|)\chi_S,\qquad
J\chi_S=(-1)^{|S|}\chi_S.
]
This gives a parity decomposition by even/odd (|S|). It is an exact finite combinatorial statement; assigning the names PSU and Anti-Twin to these two parity sectors is a model convention that must be explicitly declared, not inferred from the spectrum.

An earlier candidate polynomial
[
f(L)=\tfrac12I+\tfrac1{120}L+\tfrac1{240}L^2
]
and its proposed eigenvalue mapping must be retained only as a **candidate certificate to recheck** against the exact operator convention (adjacency versus Laplacian, normalization and spectrum). Do not carry it forward as a proved PSU operator without rerunning the exact calculation.

### 9.5 Relation to celestial Möbius and Lorentz geometry

The common programme must ask whether the two-sheet action lifts equivariantly through the sequence
[
\text{observer tetrad}
\to S^2_{\rm celestial}\simeq\mathbb{CP}^1
\to PSL(2,\mathbb C)
\to SL(2,\mathbb C)
\to SU(2)\text{ rotation lift}.
]
At each stage define:
- the action on the base direction;
- the action on the spinor/fibre;
- whether the Anti-Twin reverses sheet, orientation, sign, or all three;
- which quantities are invariant and which are exchanged;
- whether the action is unitary, antiunitary, or merely a real-linear involution.

Do not identify a Möbius transformation with the Anti-Twin involution. A Möbius map is an orientation-preserving conformal automorphism of the Riemann sphere; the Anti-Twin may be an additional involution on a lifted/doubled state space. Its precise relation to the antipodal map and to complex conjugation must be calculated, not assumed.

### 9.6 Vesica as the geometric realization of the two-sheet overlap

Use the two sheets (V_+,V_-) and their overlap as the starting data for the Vesica construction. Record the planar circle geometry and its intersection locus explicitly. Then separately construct any 3D/4D embedding, spherical throat, or world-tube. Establish:
- the embedding and induced metric;
- the two sheet orientations and seam/gluing map;
- regularity at the overlap/throat;
- induced coframe and connection;
- transport across the seam;
- boundary and orientation contributions to the Nieh–Yan integral.

A common radius, a √3 relation, or a proposed circle-to-sphere identification remains a hypothesis until derived from the chosen embedding and metric.

### 9.7 Neutrino propagation belongs to the PSU–Anti-Twin information/propagation sector

Preserve the user's explicit requirement that neutrinos enter the PSU–Anti-Twin programme as a propagation/information sector. **Anti-Twin is not an antineutrino.** Do not identify sheet exchange with particle–antiparticle conjugation, CP, or a neutrino flavour transformation.

A previously explored candidate enlarged space was
[
\mathcal H=\mathbb C^3_{\rm flavor}\otimes
\mathbb C^2_{\rm sheets}\otimes\mathbb C^{64}_{Q6},
\qquad \dim\mathcal H=384,
]
with
[
H_\nu(E)=\frac1{2E}U_{\rm PMNS}
\operatorname{diag}(m_1^2,m_2^2,m_3^2)U_{\rm PMNS}^\dagger
]
and a candidate sheet/Q6 coupling of the form
[
H_{\rm eff}=H_\nu\otimes I_2\otimes I_{64}
+I_3\otimes[\kappa\,\tau_x\otimes P_A+
\lambda\,I_2\otimes L_{Q6}].
]
Here (P_A|v\rangle=|63-v\rangle). This is a proposed model ansatz, not an established neutrino result. Check Hermiticity, dimensions, commutators, propagation probabilities, limiting cases and experimental constraints before interpreting it. Keep established PMNS oscillation physics separate from any new PSU–Anti-Twin coupling hypothesis.

### 9.8 MHD analogy is a comparison, not an identification

The earlier comparison with Elsässer variables (z^\pm=u\pm b/\sqrt{\mu_0\rho}) may be used as a structural analogy for paired sectors, but it does not prove that the two sheets are MHD variables or that a plasma model derives PSU–Anti-Twin. If retained, state the precise map and its limitations.

### 9.9 New work packages — PSU–Anti-Twin first

| ID | Work package | Required output | Status |
|---|---|---|---|
| BB12-13 | Define PSU without expanding the acronym by guesswork | State space, action, composition, invariants | OPEN |
| BB12-14 | Formalize geometric Anti-Twin | Involution, sheet action, field pullback | OPEN |
| BB12-15 | Relate sheet flip, Q6 complement and celestial antipode | Equivariant maps/commuting diagram or proof of distinction | OPEN |
| BB12-16 | Prove doubled Q6 operator decomposition | Exact commutators, parity projectors, spectra | OPEN |
| BB12-17 | Recheck candidate PSU polynomial (f(L)) | Exact symbolic certificate with operator convention | OPEN |
| BB12-18 | Derive PSU–Anti-Twin Möbius lift | Base/fibre action, spin lift, orientation and phase | OPEN |
| BB12-19 | Derive two-sheet Vesica embedding and throat matching | Metric, seam, coframe, connection, flux | OPEN |
| BB12-20 | Specify neutrino propagation sector | Hermitian model, probabilities, limits and constraints | OPEN |
| BB12-21 | Build common PSU–Anti-Twin interface for Rizzo/Pellis/BBGN | Three-way commuting diagram and tests | OPEN |

**Acceptance condition:** GEOM-BB-12 must be organized around a mathematically defined PSU–Anti-Twin action, with the Frolov, Poincaré, celestial, Möbius, Vesica, Q6/B7/Fano and Cartan descriptions treated as representations or realizations only where explicit intertwining maps have been constructed. Until PSU is fully defined, this is a research architecture with clearly marked OPEN foundations, not a completed unification.

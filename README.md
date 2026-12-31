# BBGN Research Dossiers

Research archive for the **Baldi–Borgi–Guadagnuolo–Naressi (BBGN)** mathematical programme.

The repository collects, organizes, and audits research dossiers concerning the mathematical constructions and published work of Mauro Maria Baldi, Alessio Borgi, and Francesco Maria Guadagnuolo, together with the collaborative developments explicitly belonging to the BBGN programme.

## Scope

- Discrete and combinatorial geometry
- Fano geometry and incidence structures
- The heptagonal bipyramid (B7) and its sheaf constructions
- Bochner–Weitzenböck theory
- BGTD and Cartan connections
- Torsion, curvature, and holonomy
- Q6 constructions when they form part of a documented BBGN dossier
- Exploratory radial/transverse Q6 coordinates, finite Walsh-sector decomposition, and exact inertia criteria
- Spectral and cohomological analysis
- Dirichlet forms, low/high spectral bands, inertial dynamics and Green–Kubo response
- Polygonal bipyramids B6/B7/B8, prism/antiprism duality and simplicial transformations
- Archimedean inner/outer polygon bounds and Mosco graph-to-continuum programme
- Reproducible computational certificates and audits
- Research notes, references, and correspondence relevant to these dossiers

The separate inertia project was **not part of the initial dossier import**. The CRR-6 notes prove a conditional four-sector Walsh decomposition for Q6 operators with the required radial-translation symmetry, while the separate 1720/1712-dimensional Freudenthal sheaf matrices are non-CRR-6 and are now audited and linked to PR #16/PR #17 in `dossiers/bridges/BRIDGE_01_square_freudenthal_chain_map.md` (with `EXACT_CERTIFICATE` inertia `[7, 6, 6, 7]`).

## Oriented projective frame and the six-bit Q6 model

The projective-geometric programme uses three oriented Cartesian axes, not two:

- (X): East–West;
- (Y): North–South;
- (Z): Zenith–Nadir.

These are three unoriented coordinate axes, each equipped with a pair of opposite oriented directions. In particular, Zenith and Nadir are the two directions of the (Z)-axis; neither is an additional fourth axis.

The Q6 state is organized as two ordered three-bit channels over the same (X,Y,Z) coordinate frame:
```math
V=\mathbb F_2^3\oplus\mathbb F_2^3,\qquad
q=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z).
```
The left channel is (L=(l_X,l_Y,l_Z)), and the right channel is (R=(r_X,r_Y,r_Z)). Thus the six bits are not an unrelated six-dimensional label: they are the binary coordinates of two channel copies of the three-axis frame.

For a bit $b\in\mathbb F_2$, the sign lift is $\epsilon(b)=(-1)^b$. It gives two signed triples
```math
\epsilon(L)=( (-1)^{l_X},(-1)^{l_Y},(-1)^{l_Z}),\quad
\epsilon(R)=( (-1)^{r_X},(-1)^{r_Y},(-1)^{r_Z}),
```
and hence a vertex of the six-dimensional sign cube $\{\pm1\}^6$. The global bit-complement
(J(q)=q+(1,1,1\mid1,1,1)) acts on the sign lift by the antipodal map (x\mapsto -x).

The binary state space has the exact sector decomposition
```math
64=1+7+7+49:
```
((L,R)=(0,0)), (L\ne0,R=0), (L=0,R\ne0), and (L\ne0,R\ne0), respectively. Each nonzero three-bit vector is a point of the corresponding binary Fano plane. This identifies the two seven-element sectors with the left and right Fano point sets and the 49-element sector with their Cartesian product. Fano incidence is binary incidence data; it must not be called an oriented real incidence structure without a separate orientability construction.

**Basis dependence matters.** The labels (X,Y,Z) specify an ordered basis in each $\mathbb F_2^3$. The full action of $GL(3,2)$ changes that basis, so an arbitrary element of $GL(3,2)$ need not preserve the three named coordinate-axis labels individually. Any claimed geometric covariance must state whether it is covariance of the abstract Fano vector space or preservation of the chosen oriented Cartesian frame.

The previously discussed reduction (64\to60), described informally as removing a null-axis contribution, is **OPEN** until the four removed states, the map defining the reduction, and its compatibility with antipodal symmetry and Fano incidence are specified explicitly. The binary zero vector is not automatically a projective point at infinity, and the 60-state set must not be presented as established merely from the count.

Evidence status for this bridge:
- **EXACT**: the vector-space decomposition, the (1+7+7+49) partition, the sign-cube lift, and the antipodal action follow directly from the definitions.
- **CONDITIONAL/OPEN**: interpretation as an oriented projective geometry, the geometric meaning of the two channels, the (64\to60) reduction, and compatibility with the B7/BBGN transport and torsion constructions require additional maps and proofs.

## Dossier index

| ID | Dossier | Status |
|---|---|---|
| D01–D20 | Historical technical dossier series: B7, BGTD/Cartan, Q6 torsion, and associated audits | Imported; see `dossiers/original-series/` |
| D21 | Fano fibration of B7; incidence data associated with D = {0, 1, 3} | Imported; full map remains OPEN |
| BRIDGE-01 | Audit & bridge PR #12 ↔ PR #16 ↔ PR #17 (Freudenthal 240 squares, SE(3;Q) Cartan holonomy, cochain map, Schur complement, `[7,6,6,7]` exact inertia) | `EXACT_CERTIFICATE` (with explicit `OPEN` limits documented) |
| BRIDGE-02 | Antipodal $J$-symmetry ($564\oplus 564$), $(H(\varepsilon), \mathcal{F}_{\text{vec}})$ anisotropy, and $Q_6$/hexagram correspondence | `CONJECTURAL_BRIDGE` (`[J, M_vec]=0` `EXACT_CERTIFICATE`; causal hexagram link `OPEN`) |
| BRIDGE-03 | Diagonal-coherent codes (Kim 2026) on $Q_6$ and $\mathbb{F}_3$ (`EQC-1`): $q=3$ (`[8,5,3]_3`), $d=4$ (`[8,4,4]_2`), $k=3$ (`[9,4,3]_2`) | `CLOSED` (`PROVED` + `EXACT_CERTIFICATE` for $q$-ary $d=3$, $d=4$, $k\ge 3$; $d\ge 5$ `OPEN`) |
| BRIDGE-04 | Exact $J$-odd ($564\times 564$) critical-mode crossing certification (`A_left` `(563,1,0)` $\to$ `A_right` `(564,0,0)`), simplicity & isolation ($\lambda_2 > 0.0263$) | `CLOSED` (`EXACT_CERTIFICATE` + `PROVED` isolation; Hellmann–Feynman `NUMERIC`) |
| T105-REFORM | T105 discrete mixed-gauge coupling on $Q_6$ ($S^1(\mathbb{Q})$, 144 mixed plaquettes, coupled $\mathcal{L}$, Kirchhoff recovery) | `EXACT_CERTIFICATE` + `PROVED` ($\kappa$-inertia link `OPEN`) |
| GEOM-01–06 | Unified architecture: oriented Cartesian projective frame $\to Q_6$ $\to$ connection $\to$ XYZ block Gershgorin $\to$ inertia | `EXACT_CERTIFICATE` (`GEOM-02/03/05/06/07/08/09/10`), `NUMERIC` (`GEOM-04`), `CONDITIONAL`/`OPEN` (`GEOM-01`) |
| GEOM-11 | Foundational synthesis theorems: exact `[7,6,6,7]` = `0 + [6,6,6,6] (J-even) + [1,0,0,1] (J-odd)` decomposition | `CLOSED` (`PROVED` + `EXACT_CERTIFICATE`) |
| GEOM-BB-08 | Q6 Dirichlet/Green–Kubo, spatial/temporal frequency separation, inertia, and B6/B7/B8 bipyramids with stellar/Pachner transformations | Exact finite audit added; continuum/Mosco and physical calibration OPEN |
| GEOM-BB-09 | Three-axis secant geometry, vesicae, octahedral secant mesh and surface FEM | Exact all-secants identity; `PROVED` sectionwise bound; Mosco OPEN |
| GEOM-BB-10 | Frolov charged regular black hole: photon sphere, critical impact parameter, intrinsic sphere spectrum and discrete FEM programme | Analytic orbit identities; NUMERIC root audit; icosahedral gap `EXACT_CERTIFICATE`; FEM/observable bridge OPEN |
| GEOM-BB-11 | Möbiusons, polariton fluids, Berry phase and Lorentzian tetrad transport | Toy-algebra `EXACT_CERTIFICATE`; optical holonomy = PSU–Anti-Twin & unified action OPEN |
| GEOM-BB-12 | Unified Frolov–Poincaré–Celestial–Möbius–PSU–Anti-Twin bridge (Interfaces A–G, `Q6_AT`, neutrino PMNS, Cartan IV $D^{IV}_5$, Rizzo–Pellis–BBGN coordination) | 13-gate `EXACT_CERTIFICATE`/`EXACT_IDENTITY`/`PROVED` (`geom_bb_12_bridge_audit.py`); continuum limits & cap-0/cap-7 $(U_e,E_e)$ OPEN |
| GEOM-12–14 | Anti-diagonal BGN coframe (`192/192`), curved 3-cube Bianchi (`160/160`) & rational non-YM witness, uniform Schur+Sturm inertia (`|kappa|<=1/50`) | `EXACT_CERTIFICATE` + `PROVED` (pure $\mathbb{Q}/\mathbb{Z}$; BGN full operator `OPEN`) |

A dossier receives a stable ID. IDs are not reused when a dossier is split, revised, or superseded.

## Evidence labels

Use these labels consistently:

- **PROVED** — established by a mathematical proof.
- **EXACT_CERTIFICATE** — established by an exact, reproducible symbolic or finite certificate.
- **NUMERIC** — supported by numerical computation, not an exact proof.
- **CONDITIONAL** — valid under explicitly stated assumptions.
- **OPEN** — unresolved or not yet established.

A successful software test is not, by itself, a mathematical proof. Record the tested claim, method, input data, software environment, and complete result.

## Repository organization

```text
.
├── README.md
├── audits/
│   ├── D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md\n│   ├── CRR6_RADIAL_TRANSVERSE_AND_SCHUR_INERTIA.md\n│   └── CRR6_ANALYTIC_DECOMPOSITION_AND_INERTIA_THEOREMS.md
├── certificates/
│   └── README.md
└── dossiers/
    ├── README.md
    ├── original-series/
    │   └── D01–D20 historical files
    └── author-sources/
        ├── Baldi source notes
        ├── Borgi source notes
        └── Guadagnuolo and B7 source notes
```

The `research/q6_poincare_dirichlet_green_kubo/` directory contains the original Q6 Dirichlet/Green–Kubo notes, finite-band and continuum-transfer audits, and imported sampling/energy scripts, with blob-level provenance in `SOURCE_PROVENANCE.md`. The import preserves the source epistemic limits and is not a blanket re-verification.\n\nThe `audits/` directory records the claim-by-claim verification state. The `certificates/` directory is the destination for reproducible scripts, exact input data, outputs, and provenance; a dossier's historical certificate label is not considered revalidated until those artifacts are present and checked.

## Dossier format

Each dossier should contain, where applicable:

1. **Identification** — title, authors, publication/preprint details, stable links.
2. **Source map** — relevant sections, pages, definitions, and theorem numbers.
3. **Mathematical content** — notation, hypotheses, constructions, and claims.
4. **Derivations** — proofs or explicit derivation steps, with dependencies.
5. **Computational audit** — code, exact inputs, outputs, and reproduction instructions.
6. **Evidence status** — one label for each substantive claim.
7. **Open questions** — unresolved points, counterexamples, and required next steps.
8. **Change log** — dated corrections and additions.

## Working principles

- Preserve the distinction between source authors' results and subsequent BBGN developments.
- Never attribute a conjecture, computational observation, or proposed bridge to an original author as a theorem.
- Keep exact and numerical evidence separate.
- Record source locations precisely; do not rely on uncited summaries.
- Do not merge pull requests unless explicitly requested by the repository owner.

## Current status

The historical D01–D20 series and supplementary author/source notes have been imported. The import preserves historical content; it is **not** a blanket re-verification of every claim.

The source-and-certificate audit is tracked in [`audits/D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md`](audits/D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md), with a mathematical claim review for D05–D20 in [`audits/D05-D20_MATHEMATICAL_CLAIM_REVIEW.md`](audits/D05-D20_MATHEMATICAL_CLAIM_REVIEW.md). Its initial inventory found that the historical dossiers refer to scripts and certificate outputs from the previous repository that have not yet been re-imported into this repository. Therefore, claims marked `EXACT_CERTIFICATE` in historical notes remain pending artifact recovery and verification here.

Current audit state:
- D01–D20 inventoried.
- Source comparison: in progress, dossier by dossier.
- Certificate recovery and reproduction: in progress.
- Borgi and Guadagnuolo author-specific dossiers: next phase after the D01–D20 source audit.
- CRR-6: the direct-sum coordinates and conditional four-sector Walsh theorem are formalized; the actual 1720-dimensional action and inertia bridge remain OPEN.
- The focused workflow tests the exact finite Walsh block algebra; it does not certify the 1720-dimensional matrix.

The focused reproducibility workflow includes the CRR-6 finite coordinate and Walsh-block tests. They certify finite Q6 algebra only, not the 1720-dimensional inertia. No pull request is merged unless explicitly requested.

## GEOM-BB-08 — Dirichlet, spectral bands and polygonal bipyramids

The new dossier `dossiers/GEOM-BB-08_DIRICHLET_SPECTRAL_BANDS_POLYGONAL_BIPYRAMIDS.md` consolidates the earlier Q6 Dirichlet/Green–Kubo work with the hexagonal, heptagonal and octagonal bipyramids. Its exact finite audit is `certificates/geom_bb_08_bipyramid_exact_audit.py`; the annotated literature review is `references/GEOM-BB-08_BIBLIOGRAPHY.md`. The dossier separates spatial graph frequencies, temporal response frequency and generalized inertial frequencies. The B6→B7→B8 edge-stellar subdivision is combinatorial and topology-preserving, not a metric isometry. Mosco convergence and physical calibration remain OPEN.


## GEOM-BB-09 — Three-axis secant geometry and vesicae

See `dossiers/GEOM-BB-09_THREE_AXIS_SECANT_VESICA_DISCRETE_CONTINUUM.md`. The dossier parametrises every secant plane by `n·x=t`, with the normal generated in the X–Y–Z frame; it defines polygonal section samples and spherical vesicae, and proves the normalized all-secants identity
[
\mathcal Q_{sec}(f)=\frac{\pi}{16}\int_{S^2}|\nabla_{S^2}f|^2dA.
]
The dossier proves a sectionwise polygon-to-circle energy estimate for H² data, with explicit O(m⁻²) error. It now also defines a global three-axis mesh: start from the coordinate octahedron ±eX, ±eY, ±eZ and recursively refine/project its faces; every mesh edge is a great-circle secant arc. Exact counts are V_l=4·4^l+2, E_l=12·4^l, F_l=8·4^l. `certificates/geom_bb_09_octahedral_secant_mesh_audit.py` checks these counts and computes NUMERIC surface-FEM diagnostics through level 3. The secant-cycle quadrature script tests m=6,7,8,16,32,64 for x,y,z,xy. Uniform geometric estimates, lifted-form Mosco convergence, vesica boundary operators and inertial convergence remain OPEN.
\n\n## GEOM-BB-10 — Frolov regular black holes and photon spheres\n\nSee `dossiers/GEOM-BB-10_FROLOV_PHOTON_SPHERE_OPTICAL_SPECTRUM.md`, with the reproducible numerical root audit in `certificates/geom_bb_10_frolov_photon_sphere_audit.py` and source notes in `references/GEOM-BB-10_FROLOV_BIBLIOGRAPHY.md`. The dossier derives the circular-null-orbit condition `r A'(r) - 2 A(r) = 0`, the critical impact parameter `b_sh = r_ph/sqrt(A(r_ph))`, and the degree-eight polynomial obtained after clearing denominators. It distinguishes the event-horizon quartic from photon-orbit roots and the intrinsic round-sphere Laplacian from optical and four-dimensional perturbation operators. The root script is NUMERIC; interval/Sturm certification, FEM convergence and any link to lensing/QNM/EHT observables remain OPEN.\n

The GEOM-BB-10 dossier also imports the earlier T154/T159/T160 Extended Jitterbug audit (octahedron → icosahedron → cuboctahedron → snub cube → rhombicuboctahedron), while explicitly leaving the global articulated kinematics OPEN. The 600-cell vertex link is the icosahedral graph; `certificates/geom_bb_10_icosahedral_link_gap.py` now exactly certifies its adjacency polynomial and Laplacian gap `5 - sqrt(5)`. The separate previously reported global gap `9 - 3 sqrt(5)` remains pending recovery of its defining operator and original certificate. The icosahedral link can be scaled to the Frolov photon sphere at `r_ph`; this is an intrinsic-sphere mesh construction, not an identification of Jitterbug dynamics with black-hole radial evolution.


## GEOM-BB-11 — Möbiusons, polariton fluids and Lorentzian tetrad transport

See `dossiers/GEOM-BB-11_MOBIUSONS_POLARITON_FLUIDS_LORENTZIAN_TETRADS.md`, the exact toy-algebra audit `certificates/geom_bb_11_mobius_tetrad_audit.py`, and `references/GEOM-BB-11_MOBIUS_POLARITON_TETRAD_BIBLIOGRAPHY.md`. This dossier separates material Möbiusons, optical polarization Möbius strips, Möbius-cavity Berry phases, exciton-polaritons, photon fluids, vacuum-photon four-momentum and Lorentzian tetrad transport. The certificate checks an abstract Möbius line-bundle monodromy, Lorentz norm invariance, a diagonal vierbein and an abstract Anti-Twin sign exchange; it is not a physical field-equation proof. Optical holonomy = PSU–Anti-Twin, a unified Maxwell/polariton/Einstein–Cartan action, and a rotating Frolov solution remain OPEN.


### GEOM-BB-11A — Rizzo and Pellis programme integration

The collaborator programmes are integrated as separate audit tracks, not as established components of a unified theory:
- Rizzo: `collaborations/rizzo/GEOM-BB-11A_RIZZO_GENERAL_SINGULARITY_AUDIT.md` — Riemann–Cartan variables, contorsion bookkeeping, Nieh–Yan term, variational equations, stability and spectral/zeta claims.
- Pellis: `collaborations/pellis/GEOM-BB-11A_PELLIS_GSR_CORRECTED_EQUATIONS.md` — corrected shrinking-radius convention, surface/ball/shell separation, spherical Bessel boundary spectra, Pellis Function/Golden Resonance Operator and Green–Kubo audit.
- Shared map: `dossiers/GEOM-BB-11A_RIZZO_PELLIS_INTEGRATION_MAP.md`.

Tracking issue: #53. The GSR convention adopted for shrinking spheres is `R_n=R_0 phi^{-n}`, with characteristic inverse-radius frequency scaling `omega_n proportional to phi^n/R_0`; the source's inconsistent table/prose must be corrected. The interval formula `q pi / Delta R_n` is only a one-dimensional or thin-shell approximation, not the exact 3D spherical-shell spectrum. Rizzo's claims about unique beta=4/3 stability, quantized Nieh–Yan flux, zeta equality and regular black holes remain independently to be verified. No common action or spectral intertwiner is claimed.


### GEOM-BB-11B — Latest collaborator correspondence (13–27 December 2026)

The latest emails materially refine the work plan. The exact action documents are:
- Rizzo, 13 Dec 2026: collaborations/rizzo/GEOM-BB-11B_RIZZO_EMAIL_2026-12-13_ACTION_ITEMS.md. Priority: affine Q6 transport and fixed-point obstruction; actual cap-0/cap-7 matrices and vectors; affine Bianchi identity; GL(4) holonomy metric reconstruction; independent tetrad/connection variation of the December 2026 General Singularity action; perturbative vacuum torsion; conditional Fibonacci-shell no-go; Vesica throat and Nieh–Yan flux; path-orientation and two-loop correlation observables.
- Pellis, 27 Dec 2026: collaborations/pellis/GEOM-BB-11B_PELLIS_EMAIL_2026-12-27_ACTION_ITEMS.md. Priority: derive the Bergman kernel, metric, invariant measure and rank-two restricted-root density on \(D^{IV}_5\); establish the self-adjoint radial spectral problem; compute the commutator between geometric shell localization and spectral projections; prove Q6 scalar intertwining and settle forward/reverse \(SU(2)\) deck covariance exactly.

The earlier Rizzo 2025 axial-torsion/\(\bar\beta\) material remains in the historical audit, but is no longer the leading current workstream. Rizzo explicitly says the 4 meV value was a calibration and the earlier 2 TeV value is incompatible for the same mode.

The earlier three-dimensional spherical-shell/Bessel analysis is retained as a distinct comparison model. It must not be conflated with Pellis's primary \(D^{IV}_5\) rank-two Bergman spectral programme.

Pellis has welcomed two separate mathematical manuscripts: (1) Cartan IV/Bergman spectral geometry; (2) Q6 operator theory and \(SU(2)\) transport. Preserve original Pellis Functions with provenance and separate all original results, independent corrections and collaborative theorems.

## GEOM-BB-12 — Unified Frolov–Poincaré–Celestial–Möbius–PSU–Anti-Twin bridge

See [`geometry/GEOM-BB-12_FROLOV_POINCARE_CELESTIAL_MOBIUS_BRIDGE.md`](geometry/GEOM-BB-12_FROLOV_POINCARE_CELESTIAL_MOBIUS_BRIDGE.md) and [`certificates/geom_bb_12_bridge_audit.py`](certificates/geom_bb_12_bridge_audit.py). It connects all nine geometric/spectral layers (Interfaces A–G) around the **PSU–Anti-Twin** (`Planck Spherical Unit` / two-sheet $\tau^2=I$, $Q_{6,\mathrm{AT}}=Q_6\times\{\pm 1\}$ 128-state) principle, preserves the Rizzo (13 Dec 2026) and Pellis (27 Dec 2026) correspondence tracks, keeps the neutrino 384-dim PMNS limit separate, and certifies 13 finite/symbolic/Lie-algebraic gates (including the $\mathfrak{so}(5,2)$ restricted-root multiplicities for $D^{IV}_5$ and 160-cube affine Bianchi closure) while flagging missing cap-0/cap-7 $(U_e,E_e)$ data and continuum limits as `OPEN`.

Tracking: Issue #53; all changes remain on the open draft PR #52, unmerged.

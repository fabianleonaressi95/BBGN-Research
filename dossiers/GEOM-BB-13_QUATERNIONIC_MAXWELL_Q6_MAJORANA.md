# GEOM-BB-13 — Quaternionic/spinorial momentum, optical duality, C3 trifase and Q6 Majorana modes

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN)  
**Status:** literature-first synthesis and exact algebraic audit.  
**Depends on:** GEOM-BB-10 (Frolov photon-sphere spectrum), GEOM-BB-11 (Möbiusons, polaritons and Lorentzian tetrads), GEOM-BB-12 (integration architecture), and the Q6–Fano–Vesica results in PRs #113–#114.  
**Epistemic labels:** PROVED / EXACT_CERTIFICATE / NUMERIC / CONDITIONAL / OPEN.

## 0. Objective and non-negotiable separation

The objective is to formulate a mathematically controlled bridge among:

1. Lorentzian four-vectors and four-momentum in the two-spinor/Hermitian-matrix representation;
2. quaternionic internal fibres and their \(Sp(1)\) complex structures;
3. Maxwell electric-magnetic duality and helicity;
4. the already constructed local \(120^\circ\) Fano trifase on Q6;
5. the six-generator Clifford/Majorana algebra, equivalently three complex fermionic modes;
6. optical spectral response, material constitutive laws, and colourimetric projection.

The bridge is **not** an identification of these objects. In particular:
- Lorentz transformations, electromagnetic duality, the cyclic \(C_3\) action, Vesica antipodality, and Majorana exchange are different group actions.
- A photon mode is bosonic; a Majorana mode is fermionic. A correspondence between their mode spaces would require an explicit map preserving the relevant algebra and dynamics.
- Colour complementarity is a relation in a specified colourimetric space; it is not Maxwell duality and is not automatically a \(C_3\) rotation.
- The six real dimensions of two copies of the real regular representation of \(C_3\) do not canonically define the six Q6 axes or six Majorana generators.

The working optical chain is retained in this order:
\[
\boxed{\text{geometry}\longrightarrow\text{material response}
\longrightarrow\text{Maxwell spectral modes}
\longrightarrow\text{colourimetric observation}}
\]
The proposed Q6/Clifford/Majorana bridge is an additional interface to be constructed, not an inserted identification.

## 1. Literature map

### 1.1 Lorentz four-vectors and spinors

A Minkowski vector is represented by a Hermitian \(2\times2\) matrix. The determinant is the Lorentz quadratic form, and \(SL(2,\mathbb C)\) acts by \(X\mapsto AXA^\dagger\). This is the standard Pauli map and the double-cover realization \(SL(2,\mathbb C)\to SO^+(1,3)\).

Useful references:
- R. Penrose and W. Rindler, *Spinors and Space-Time*, Vol. 1, Cambridge University Press (1984), for the two-spinor formalism.
- E. Woit, *Some Notes on Spinors and Vectors*, Columbia University, especially the distinction between Euclidean quaternionic spinors and the Hermitian real form for Minkowski space: https://www.math.columbia.edu/~woit/spinorsandvectors.pdf
- *Lorentz group and its representations*, IOP concise physics chapter: https://doi.org/10.1088/978-0-7503-3607-9

### 1.2 Electromagnetic duality and helicity

For source-free Maxwell equations, electric-magnetic duality is a continuous \(U(1)\) symmetry. In suitable macroscopic media it can persist when the constitutive relations respect the duality transformation; arbitrary anisotropic, dispersive, chiral or lossy media need not have this symmetry.

Primary references:
- I. Fernández-Corbatón, X. Zambrana-Puyalto, N. Tischler, X. Vidal, M. L. Juan and G. Molina-Terriza, “Electromagnetic duality symmetry and helicity conservation for the macroscopic Maxwell’s equations,” *Physical Review Letters* **111**, 060401 (2013), DOI: https://doi.org/10.1103/PhysRevLett.111.060401
- I. Fernández-Corbatón, “Introduction to Helicity and Electromagnetic Duality Transformations in Optics,” in *Fundamentals of Photonics and Physics* (2015), DOI: https://doi.org/10.1002/9781119009719.ch11

### 1.3 Material response and optical spectra

The material is not a passive label attached after the geometry: its constitutive response determines the Maxwell operator and its spectrum. In a general linear medium, the response can be frequency-dependent and spatially nonlocal; anisotropic and bianisotropic media require tensor or block constitutive operators.

Useful references:
- A. Babin and A. Figotin, “Multilinear Spectral Decomposition for Nonlinear Maxwell Equations,” *Translations of the AMS* **206** (2002), for spectral modes and frequency-dependent nonlinear response.
- D. B. Melrose and R. C. McPhedran, *Electromagnetic Processes in Dispersive Media*, Cambridge University Press (1991), especially the response-tensor treatment.
- M. S. Silveirinha, *Advances in Mathematical Methods for Electromagnetics* (2020), for dispersive, bianisotropic and nonreciprocal Maxwell systems.

### 1.4 Colourimetry is a projection, not a spectral symmetry

CIE colourimetry maps a spectral power distribution to tristimulus coordinates using specified colour-matching functions and an observer/illuminant convention. Many distinct spectra can produce the same tristimulus values; the map is therefore many-to-one. Complementary colours are defined relative to a colour space, reference white and mixing convention, not by a universal involution on wavelengths.

Primary standard:
- CIE 015:2018, *Colorimetry*, 4th edition, DOI: https://doi.org/10.25039/TR.015.2018

A useful mathematical discussion of the projection of reflectance spectra into colour space is J. J. Koenderink, “Projection of reflectance spectra on color space,” *JOSA A* **27** (2010), 206 ff.

### 1.5 Six Majorana generators

Six Hermitian Majorana operators satisfying \(\{\gamma_j,\gamma_k\}=2\delta_{jk}\) generate the complex Clifford algebra represented irreducibly on an eight-dimensional Hilbert space, equivalently three qubits/three complex fermionic modes. This algebraic fact does not itself assert the physical existence of six spatially separated Majorana zero modes.

Reference:
- A. A. Md. Irfan, K. Mayer, G. Ortiz and E. Knill, “Certified quantum measurement of Majorana fermions,” *Physical Review A* **101**, 032106 (2020), DOI: https://doi.org/10.1103/PhysRevA.101.032106; open text: https://pmc.ncbi.nlm.nih.gov/articles/PMC7727742/

## 2. Relativistic four-vectors: the Hermitian spinor map

Use signature \((+---)\) in this section. For
\[
x^\mu=(ct,x,y,z),
\]
define
\[
X_H=x^\mu\sigma_\mu=
\begin{pmatrix}
ct+z&x-iy\\
x+iy&ct-z
\end{pmatrix}.
\]
Then
\[
\det X_H=c^2t^2-x^2-y^2-z^2.
\]
For four-momentum \(p^\mu=(E/c,p_x,p_y,p_z)\),
\[
P_H=
\begin{pmatrix}
E/c+p_z&p_x-ip_y\\
p_x+ip_y&E/c-p_z
\end{pmatrix},
\qquad
\det P_H=E^2/c^2-|\mathbf p|^2.
\]
For a massive on-shell particle this is \(m^2c^2\); for a free photon it is zero.

For \(A\in SL(2,\mathbb C)\),
\[
X_H\mapsto AX_HA^\dagger,\qquad
P_H\mapsto AP_HA^\dagger
\]
preserves Hermiticity and determinant. The kernel of the induced Lorentz action is \(\{\pm I\}\), giving the double cover \(SL(2,\mathbb C)\to SO^+(1,3)\).

**Quaternionic caution.** The paravector notation \(ct+x\mathbf i+y\mathbf j+z\mathbf k\) is a useful way to package four real coordinates, but the ordinary quaternion norm is positive definite. The Hermitian \(2\times2\) Pauli map above is a real four-dimensional vector-space identification with an *indefinite determinant form*; it is not an identification of the quaternion division algebra \(\mathbb H\) with Minkowski spacetime as metric algebras.

There is a related but distinct Euclidean identity:
\[
\mathrm{Spin}(4)\simeq Sp(1)_L\times Sp(1)_R,\qquad
v\mapsto q_L\,v\,q_R^{-1}\quad(v\in\mathbb H).
\]
It describes Euclidean four-space. The Lorentzian spin group is \(\mathrm{Spin}^+(1,3)\simeq SL(2,\mathbb C)\). Passing between these real forms requires an explicit complexification/reality condition; one must not replace one by the other silently.

**Status:** the determinant identities and group actions are PROVED standard identities. Any map from the existing Q6 quaternionic fibre to the Lorentzian spinor bundle is OPEN.

## 3. Maxwell duality: a fourth-order action, not an involution

In vacuum, define the Riemann–Silberstein field
\[
\mathcal F=\mathbf E+i c\mathbf B.
\]
With the convention
\[
\mathbf E'=-c\mathbf B,\qquad c\mathbf B'=\mathbf E,
\]
one obtains
\[
\mathcal F'=i\mathcal F.
\]
Thus the quarter-turn duality \(D_{\pi/2}\) satisfies
\[
D_{\pi/2}^2=-I,\qquad D_{\pi/2}^4=I.
\]
It is order four on the real pair \((\mathbf E,c\mathbf B)\), not an involution. More generally, the source-free vacuum equations admit the \(U(1)\) rotation \(\mathcal F\mapsto e^{i\theta}\mathcal F\). The corresponding conserved quantity is optical helicity under the hypotheses of the duality-symmetric Maxwell system.

For a material, the correct starting point is the constitutive law, schematically
\[
\begin{pmatrix}\mathbf D\\ \mathbf B\end{pmatrix}
=\mathsf M(\omega,\mathbf k;\mathbf x)
\begin{pmatrix}\mathbf E\\ \mathbf H\end{pmatrix},
\]
with a block response operator \(\mathsf M\) in the bianisotropic/nonlocal case. Duality is a symmetry only if the Maxwell equations **and** this constitutive response intertwine with the duality action. It cannot be assumed for a generic material.

**Status:** vacuum duality and its order-four quarter-turn are PROVED. Persistence in a chosen material is CONDITIONAL on its constitutive tensor/operator. A Q6 representation of duality is OPEN.

## 4. The C3 regular representation and its two-dimensional ideal

Let \(C_3=\langle r\mid r^3=1\rangle\) and
\[
A=\mathbb R[C_3]\cong\mathbb R[r]/(r^3-1).
\]
Since
\[
r^3-1=(r-1)(r^2+r+1)
\]
and the factors are coprime over \(\mathbb R\), the Chinese remainder theorem gives
\[
A\cong\mathbb R\oplus\mathbb C.
\]
The central idempotents are
\[
e_0=\frac{1+r+r^2}{3},\qquad e_\perp=1-e_0,
\]
and
\[
A=\mathbb R e_0\oplus I,\qquad I=e_\perp A,\qquad I\cong\mathbb C.
\]
The real ideal \(I\) has dimension two. Multiplication by \(r\) on \(I\) obeys
\[
R^2+R+I_2=0,\qquad R^3=I_2,
\]
so it is a rotation through \(120^\circ\). The induced complex structure can be written
\[
J=\frac{2R+I_2}{\sqrt3},\qquad J^2=-I_2.
\]
This is the exact algebraic source of a balanced three-phase plane in the real regular representation.

For two copies,
\[
A\oplus A\cong\mathbb R^2\oplus\mathbb C^2
\]
as real \(C_3\)-modules, of total real dimension six. This decomposition is canonical as a representation decomposition; a choice of basis identifying it with six named Q6 axes is not.

The three unit vectors \(u_0,u_1,u_2\) at mutual angles \(120^\circ\), satisfying \(u_0+u_1+u_2=0\), give the familiar geometric realization of the same two-dimensional real representation. The identification with a particular plane in the oriented Vesica is an additional geometric map and must be proved separately.

**Status:** decomposition, idempotents and complex structure are PROVED / EXACT_CERTIFICATE. The six-dimensional representation is not yet a canonical lift to Q6 or to \(\mathrm{Cl}(6)\).

## 5. Six Majorana generators and three fermionic modes

Let \(\gamma_1,\ldots,\gamma_6\) be Hermitian generators with
\[
\gamma_j^\dagger=\gamma_j,\qquad
\{\gamma_j,\gamma_k\}=2\delta_{jk}I.
\]
Pair them in the already-used Q6 convention:
\[
a_j=\frac{\gamma_j+i\gamma_{j+3}}{2},\qquad j=1,2,3.
\]
Then
\[
\{a_j,a_k^\dagger\}=\delta_{jk}I,\qquad
\{a_j,a_k\}=0,\qquad
\{a_j^\dagger,a_k^\dagger\}=0.
\]
Thus six Majorana generators are equivalent to three complex fermionic modes. The irreducible complex representation has dimension \(2^3=8\).

The pair exchange
\[
S_j:\gamma_j\leftrightarrow\gamma_{j+3}
\]
is an involution on the Majorana generators, but its induced action on the complex mode is
\[
a_j\mapsto i\,a_j^\dagger.
\]
It is therefore not the same operation as Maxwell duality: the latter is an order-four real rotation of \((\mathbf E,c\mathbf B)\), whereas this Majorana pair swap has order two on the generators. Nor is it automatically the Q6 antipodal map.

**Bosonic/fermionic distinction.** A bosonic mode satisfies \([b_j,b_k^\dagger]=\delta_{jk}\); a fermionic mode satisfies the CAR above. There is no algebra isomorphism between the full canonical bosonic and fermionic oscillator algebras. A proposed map must state whether it concerns a finite-dimensional truncation, a parity sector, a mode-space intertwiner, or a dynamical correspondence.

**Status:** CAR construction, three-mode equivalence and pair-swap formula are PROVED / EXACT_CERTIFICATE. Physical Majorana zero modes and their identification with optical or Q6 excitations are OPEN.

## 6. The optical chain: geometry to material response to colour

The correct mathematical order is:

### 6.1 Geometry

Specify the spatial domain, boundary/interface geometry, orientation, and any background metric or tetrad. This is where the existing Vesica, Fano and Q6 geometric data may enter, but only through an explicit embedding or discretization map.

### 6.2 Material response

Specify the constitutive operator. In the simplest local linear case,
\[
\mathbf D(\omega)=\epsilon(\omega)\mathbf E(\omega),\qquad
\mathbf B(\omega)=\mu(\omega)\mathbf H(\omega),
\]
while the general case requires tensorial, magnetoelectric, dispersive and possibly spatially nonlocal response. This step determines which symmetries survive. In particular, electromagnetic duality is not inherited automatically by an arbitrary material.

### 6.3 Maxwell spectral modes

For a fixed frequency and constitutive model, solve the Maxwell eigenproblem with its boundary conditions. The resulting spectrum, eigenfields, polarization and helicity content are properties of the *geometry plus material operator*. In a lossy or driven system the operator may be non-self-adjoint; the spectral analysis must reflect that.

### 6.4 Colourimetric observation

For spectral power distribution \(S(\lambda)\), a standard tristimulus projection has the form
\[
\begin{pmatrix}X\\Y\\Z\end{pmatrix}
=K\int S(\lambda)
\begin{pmatrix}\bar x(\lambda)\\\bar y(\lambda)\\\bar z(\lambda)\end{pmatrix}
\,d\lambda,
\]
with observer, illuminant and normalization fixed. This map loses spectral information: different spectra may yield the same \(XYZ\). Complementarity is defined after specifying the colour space and reference white; it is not a universal operation on the electromagnetic spectrum.

Consequently, a “complementary colour” operation cannot be identified with the electric-magnetic duality rotation without a derived map that preserves the relevant observables. A colour-complement map may be an involution in a chosen chromaticity construction; Maxwell's quarter-turn duality is order four. Their orders alone already rule out identifying these operations as the same transformation.

## 7. Existing Q6 data and the precise missing maps

The Q6 programme already contains:
- the 64-state \(Q_6=(\mathbb Z_2)^6\) carrier and its two ordered three-bit channels;
- the Fano point/line incidence structure and Singer action;
- an exact local equilateral \(120^\circ\) frame on each Fano line;
- a 3-edge-colouring / 1-factorization of the 21 Heawood flags into three perfect matchings;
- six Majorana generators and three fermionic modes as the intended Clifford layer;
- quaternionic internal fibres \(\mathbb R^{64}\cong\mathbb H^{16}\) with an \(Sp(1)\) family of internal complex structures.

The relevant Q6–Fano trifase results are in:
- PR #113, “Exact spectrum and local trifase for Q6–Fano–vesica”: https://github.com/fabianleonaressi95/BBGN-Research/pull/113
- PR #114, “Heawood transport, holonomy and vesica embedding obstruction”: https://github.com/fabianleonaressi95/BBGN-Research/pull/114

These results make the local three-phase representation a genuine existing object, not a new ansatz. They do **not** yet provide a canonical equivariant map from the local Fano phase plane to:
1. the \(I\cong\mathbb C\) ideal in the regular \(C_3\)-representation;
2. a Maxwell helicity eigenspace or duality representation;
3. the \(Sp(1)\) quaternionic fibre and its selected complex structure;
4. the six Q6 Clifford generators;
5. the three fermionic modes or a bosonic optical mode space.

The first useful theorem target is an equivariant diagram, not a numerical matching of dimensions:
\[
\begin{array}{ccc}
I\oplus I & \xrightarrow{\ \Phi\ } & V_{Q6}^{\mathrm{phase}}\\
\downarrow \rho_{C_3} && \downarrow \rho_{\mathrm{Fano}}\\
I\oplus I & \xrightarrow{\ \Phi\ } & V_{Q6}^{\mathrm{phase}}
\end{array}
\]
with a declared group, inner product, and exact action on both sides. A second map from this phase carrier to a Clifford module must then preserve the quadratic form and Clifford relations. The Maxwell map is a separate representation-intertwining problem.

## 8. Exact audit and acceptance gates

The accompanying standard-library audit checks:
1. exact determinant identities for the Hermitian four-vector and four-momentum;
2. the order-four Maxwell duality matrix;
3. the \(C_3\) regular-representation ideal relation \(R^2+R+I=0\) on the balanced plane;
4. the six Majorana CAR in an explicit \(8\times8\) Jordan–Wigner representation;
5. the three-mode CAR for \(a_j=(\gamma_j+i\gamma_{j+3})/2\);
6. the involutive Majorana pair swap and \(a_j\mapsto i a_j^\dagger\).

The audit is an exact finite algebra check. It does not prove a physical optical realization, a continuum limit, a canonical Fano-to-Clifford map, or a common physical symmetry group.

### Acceptance gates

- **G1 — Literature/convention freeze:** sources and signatures recorded; no quaternion/Minkowski conflation.
- **G2 — Algebraic audit:** all exact finite checks pass.
- **G3 — Fano/\(C_3\) intertwiner:** explicit map and equivariance certificate; currently OPEN.
- **G4 — Maxwell/material compatibility:** explicit constitutive operator and duality intertwining; material-dependent and OPEN.
- **G5 — Optical/colour map:** fixed observer, illuminant, colour space and spectral data; no claim of a universal complement operator.
- **G6 — Clifford/Majorana lift:** explicit isometric map preserving the Clifford form and CAR; currently OPEN.
- **G7 — Unified physical interpretation:** only after G3–G6; no inference from matching dimensions alone.

## 9. Claim ledger

| Claim | Status | Reason |
|---|---|---|
| Hermitian Pauli map gives Minkowski norm by determinant | PROVED | Standard \(SL(2,\mathbb C)\) spinor representation |
| Four-momentum determinant is \(m^2c^2\) on shell | PROVED | Mass-shell identity |
| Vacuum Maxwell duality is \(U(1)\) | PROVED | Source-free Maxwell equations |
| Quarter-turn duality has order four | EXACT_CERTIFICATE | \(D^2=-I,\ D^4=I\) |
| Generic material preserves duality | OPEN / generally false | Depends on constitutive response |
| \(\mathbb R[C_3]\cong\mathbb R\oplus\mathbb C\) | PROVED | Real factorization / CRT |
| Two copies have real dimension six | PROVED | \(\mathbb R^2\oplus\mathbb C^2\) |
| Six Majoranas give three complex fermionic modes | PROVED | CAR construction |
| Pair exchange is identical to Maxwell duality | REFUTED | Different order/action |
| Fano local trifase exists on Q6 | EXACT_CERTIFICATE | PR #113 |
| Canonical Fano–\(C_3\)–Cl(6) intertwiner | OPEN | Map and equivariance not yet constructed |
| Optical spectral response determines a unique colour spectrum | REFUTED | Colourimetric projection is many-to-one |
| Full geometry–material–spectrum–colour–Majorana bridge | OPEN | Requires G3–G7 |

## 10. Change log

- 2027-01-01: first literature-first synthesis; preserves the pre-existing quaternionic, four-momentum, Fano-triphase and Majorana work. Adds an exact finite audit specification without claiming a unified physical model.


## 11. Follow-up exact result: local Fano–C3 intertwiner

The first map in the proposed bridge is now treated precisely in **GEOM-BB-13A**:
`dossiers/GEOM-BB-13A_FANO_C3_AUGMENTATION_IDEAL.md`.

For each Fano line \(L\), the intrinsic phase plane is the augmentation ideal
\[
E_L=\{(x_p)_{p\in L}:\sum_{p\in L}x_p=0\}.
\]
After choosing one of the two cyclic orientations on \(L\), the augmentation ideal \(I\) of \(\mathbb R[C_3]\) maps isometrically and \(C_3\)-equivariantly to \(E_L\). The full \(GL(3,2)\) transports the family of fibres, but the line stabilizer induces the full \(S_3\), so no globally \(GL(3,2)\)-equivariant choice of cyclic generator/orientation exists.

This reconciles PR #113 (equivariant unoriented local equilateral frame) with PR #114 (obstruction to globally coherent cyclic orientations). The exact audit and standard-library test are in `certificates/geom_bb_13_fano_c3_intertwiner.py` and `tests/test_geom_bb_13_fano_c3_intertwiner.py`.

**Status:** local Fano–C3 module map EXACT_CERTIFICATE after a local orientation; global orientation IMPOSSIBLE; transport between different fibres OPEN.


## 12. Binocular observer and the Q6 doublet — GEOM-BB-13G

The binocular extension is recorded in `dossiers/GEOM-BB-13G_BINOCULAR_Q6_MAJORANA_VIERBEIN.md`. It starts from the already existing split \((\gamma_1,\gamma_2,\gamma_3)\oplus(\gamma_4,\gamma_5,\gamma_6)\) and the diagonal \(SO(3)\) action; it does not introduce a new six-dimensional carrier.

For camera frames \(R_L,R_R\in SO(3)\), the relative orientation \(Q_{\rm bin}=R_L^{-1}R_R\) is invariant under a common change of world frame. This relative variable is not supplied by the diagonal Majorana action itself. The two-block decomposition permits an algebraic \(SO(3)_L\times SO(3)_R\) extension, but its physical interpretation as independent eye rotations remains OPEN. The multiplicity-space commutant \(M_2(\mathbb R)\) (orthogonal part \(O(2)\)) is distinct from the relative spatial rotation in \(SO(3)\).

The dossier adds the baseline \(b=r_R-r_L\), calibrated ray triangulation, the conditional rectified pinhole law \(Z=fB/d\), and the relative tetrad \(\Lambda_{\rm bin}=E_L^{-1}E_R\). Only when the tetrads share a timelike leg does the relative Lorentz transformation reduce to a spatial rotation; otherwise boosts must be retained.

**Status:** diagonal Q6 action and relative-frame invariance PROVED / EXACT_CERTIFICATE; calibrated stereo geometry PROVED under stated camera assumptions; physical Q6-eye identification and Lorentzian Q6 lift OPEN.

The exact finite audit is `certificates/geom_bb_13g_binocular_q6_audit.py`; test: `tests/test_geom_bb_13g_binocular_q6_audit.py`.

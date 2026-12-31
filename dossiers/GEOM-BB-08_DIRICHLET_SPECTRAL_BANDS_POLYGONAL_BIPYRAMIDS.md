# GEOM-BB-08 — Dirichlet energies, spectral bands, inertia and polygonal bipyramids

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN)  
**Status:** research dossier; exact finite combinatorics and symbolic identities are separated from numerical and continuum claims.  
**Scope:** recover the Q6 Dirichlet/Green–Kubo work and connect it to the hexagon, heptagon, octagon, their bipyramids, and topology-preserving transformations.

## 1. Research objective and provenance

This dossier consolidates work previously developed in fabianleonaressi95/theorem, especially:

- PR #1981, Poincaré–Dirichlet–Green–Kubo bridge on Q6;
- PR #647, two-factor Walsh decomposition and reversible OU/Green–Kubo benchmark;
- PR #419 and #422, Neumann–Dirichlet response, Jitterbug, microscopic stress and conditional Green–Kubo/Stokes bridge;
- PR #1678 (T295), Fano–Dirichlet and Heawood audits;
- PR #1498 (T144), Vesica–Q6 Dirichlet energy and Laplacian commutator;
- PR #1500 (T145), Vesica-compressed Q6 Laplacian.

These are provenance links, not a claim that every historical computation has been independently rerun in this repository. Their epistemic labels remain those of the source records until artifacts are imported and reproduced here.

The new geometric comparison is the family of right n-gonal bipyramids for n=6,7,8:
- B6: hexagonal bipyramid;
- B7: heptagonal bipyramid, the existing BBGN B7 carrier;
- B8: octagonal bipyramid.

The intention is to compare one coherent family rather than treat the three polyhedra as unrelated pictures.

## 2. Regular polygon bounds: Archimedean lower and upper geometry

Let a circle have radius R. For a regular n-gon:

P_in(n)=2nR sin(pi/n),  P_out(n)=2nR tan(pi/n).

The first is the perimeter of the inscribed polygon; the second is the perimeter of the circumscribed polygon. Thus

2nR sin(pi/n) < 2piR < 2nR tan(pi/n).

For the three cases:

| Base | Inscribed perimeter | Circumscribed perimeter |
|---|---|---|
| n=6 | 6R | 4 sqrt(3) R |
| n=7 | 14R sin(pi/7) | 14R tan(pi/7) |
| n=8 | 8R sqrt(2-sqrt(2)) | 16R(sqrt(2)-1) |

For n=6, this recovers 3 < pi < 2 sqrt(3). For n=7,8, the exact expressions give corresponding two-sided bounds after division by 2R.

**Important logical boundary:** a geometric perimeter sandwich does not by itself imply an energy sandwich. To obtain E_n^- <= E <= E_n^+, one must define compatible function spaces, measures, interpolation maps, and conductances, then prove the inequalities. This is the point where the Archimedean construction meets (but does not automatically establish) Mosco convergence.

## 3. The polygonal bipyramid family

Let B_n have equatorial vertices v_0,...,v_(n-1), north apex N, and south apex S. Indices on the equator are taken modulo n. Its faces are

[N,v_i,v_(i+1)], [S,v_(i+1),v_i],  i in Z/nZ.

Its exact counts are

V=n+2, E=3n, F=2n, V-E+F=2.

| Carrier | Vertices | Edges | Triangular faces | Euler characteristic |
|---|---:|---:|---:|---:|
| B6 | 8 | 18 | 12 | 2 |
| B7 | 9 | 21 | 14 | 2 |
| B8 | 10 | 24 | 16 | 2 |

Each is a triangulated 2-sphere. With rational simplicial boundary maps, the expected homology ranks are beta_0=1, beta_1=0, beta_2=1. The accompanying certificate constructs the oriented boundary matrices and checks these ranks exactly.

A geometric realization may be chosen with a regular equatorial n-gon of circumradius R and apices at heights +h and -h. Equatorial edges have length 2R sin(pi/n); apex-to-equator edges have length sqrt(R^2+h^2). Unless a specific relation between h and R is imposed, the triangular faces are isosceles, not equilateral. In particular, do not call B7 a regular deltahedron.

The right regular bipyramid has dihedral symmetry in the equatorial plane and an apex-exchange symmetry. The abstract simplicial model is independent of the chosen embedding; metric claims require the coordinates and metric to be stated.

## 4. Exact graph Dirichlet form and spectral decomposition of B_n

The 1-skeleton has the equatorial cycle and two apex stars. Let L_n=D_n-A_n be its positive combinatorial graph Laplacian. For f:V(B_n)->R,

E_n(f)=<f,L_n f>=sum_{ {u,v} in E(B_n) } (f(u)-f(v))^2.

Writing f_i=f(v_i), this is

E_n(f)=sum_i(f_i-f_(i+1))^2 + sum_i(f_i-f_N)^2 + sum_i(f_i-f_S)^2.

The equatorial Fourier modes exp(2 pi i j i/n), j=1,...,n-1, are orthogonal to the constant equatorial vector and have eigenvalues

lambda_j=4-2 cos(2 pi j/n)=2+4 sin^2(pi j/n).

The two-dimensional subspace spanned by the constant equatorial vector and the symmetric apex vector has eigenvalues 0 and n+2. The antisymmetric apex vector has eigenvalue n. Hence

Spec(L_n)={0,n,n+2} union {2+4 sin^2(pi j/n):1<=j<=n-1},

with multiplicities understood as a multiset. The characteristic polynomial identity is

det(lambda I-L_n)=lambda(lambda-n)(lambda-n-2) * 2(-1)^n [T_n((4-lambda)/2)-1]/(lambda-2),

where T_n is the Chebyshev polynomial of the first kind. The quotient is a polynomial.

The zero mode is constant. On the mean-zero space, L_n is positive and its Moore–Penrose inverse L_n^dagger is the finite Green operator. In the spectral basis:

E_n(f)=sum_(lambda>0) lambda |fhat_lambda|^2,
<f,L_n^dagger f>=sum_(lambda>0) lambda^(-1)|fhat_lambda|^2.

Thus high spatial graph frequencies are expensive in the direct Dirichlet energy and suppressed in the inverse Green energy; low nonzero graph frequencies are cheap in the direct energy and amplified by the inverse. This is an exact finite-graph statement.

## 5. Q6: six-dimensional cube, Walsh bands and two-channel sectors

For Q6=(Z_2)^6, with L_Q6=6I-A(Q6),

E_Q6(f)=1/2 sum_(x in F_2^6) sum_(i=1)^6 (f(x xor e_i)-f(x))^2
=<f,L_Q6 f>.

Walsh characters chi_S(x)=(-1)^(sum_(i in S)x_i) satisfy
L_Q6 chi_S=2|S| chi_S.
The eigenvalues 2k have multiplicities binomial(6,k), k=0,...,6. The constant mode is the one-dimensional kernel.

The product representation Q6=Q3^(L) square Q3^(R) gives the exact sector dimensions 64=1+7+7+49. These are constant, left-only, right-only, and mixed Walsh sectors. They are combinatorial sectors; physical phonon/phason or material labels require an independently justified material map.

The earlier T144 commutator identity must retain its own normalization convention. In this dossier the Dirichlet form is always defined by E(f)=<f,Lf>. If the Frobenius commutator identity is written with a factor 2, that factor must be stated explicitly rather than absorbed into the definition of E. Recheck the source certificate before importing the identity as a new local certificate.

## 6. Spatial frequency, temporal frequency and inertia are different variables

Three notions must not be conflated:

1. **Spatial spectral frequency:** eigenvalues lambda_j of a graph or continuum Laplacian.
2. **External temporal frequency:** a forcing frequency Omega, or Laplace variable s, in a dynamical response.
3. **Inertial spectrum:** generalized eigenfrequencies determined by stiffness and mass operators.

For a finite mechanical network with positive mass matrix M, damping matrix C, and stiffness matrix K, the frequency-domain dynamic stiffness is

K-Omega^2 M+i Omega C.

Equivalently, in Laplace variable s, it is K+sC+s^2M. On the mean-zero subspace, the static limit is governed by K^dagger when the stiffness kernel consists only of rigid constants and the relevant boundary conditions have been fixed. At high |Omega|, the inertial term can dominate if M is positive definite and the forcing/coupling does not annihilate the modes.

For undamped systems the modal frequencies solve K phi=omega^2 M phi. This is the appropriate place to introduce a mathematically defined inertia comparison. A graph Laplacian eigenvalue is not itself a physical angular frequency; the mass scale and time units are required.

For Q6 Green–Kubo, the established formula uses the full dynamical generator:
L_QJ(a)=(1/(Vk_BT)) lim_(s downarrow 0) <delta I_Q,(s-L_a)^(-1)delta I_J>_eq,a.
It reduces to an inverse Dirichlet operator only in a specified reversible special case, e.g. L=-gamma A on a centered space with spectral gap. In the general coupled or non-self-adjoint case, do not replace L_a by a graph Laplacian.

## 7. Neumann–Dirichlet, Green operators and Green–Kubo: recovered bridge

The existing Q6/Jitterbug work establishes a structural sequence:

discrete gradient/incidence -> positive Laplacian / Dirichlet form -> Green or boundary-response operator -> time-correlation / Green–Kubo response.

The operators remain distinct:
- graph Green operator;
- magnetic Neumann mutual-inductance form;
- scalar Dirichlet-to-Neumann map;
- Stokes traction Dirichlet-to-Neumann map;
- full dynamical Green–Kubo resolvent.

PR #419 and #422 give the conditional bridge between microscopic stress, Green–Kubo and Stokes response. The physical stress derivation, material calibration, hydrodynamic limit, and unconditional equality of Green–Kubo and Stokes transport coefficients remain open.

## 8. Fano, Heawood and the B7 carrier

The existing B7 is the n=7 member of this polygonal bipyramid family. Its triangulated-sphere counts are V=9,E=21,F=14. The Fano/Heawood structure is additional incidence data and must not be confused with the equatorial cycle C7: Fano has seven points and seven lines; Heawood is its 14-vertex incidence graph with 21 incidences.

The T295 Fano–Dirichlet work provides an independent incidence-Laplacian strand. A valid coupling to B7 must specify the map from the equatorial vertices/faces to Fano points/lines and verify incidence preservation. Matching the number seven is not a map, and Singer's order-seven action is not automatically the same as a chosen geometric rotation until equivariance is proved.

## 9. Canonical transformations in the bipyramid family

### 9.1 Edge stellar subdivision: B_n -> B_(n+1)

Choose an equatorial edge (v_(n-1),v_0), insert a new equatorial vertex w, replace the edge by (v_(n-1),w) and (w,v_0), and connect w to both apices. The two incident triangles are replaced by four triangles. The count changes are

Delta V=1, Delta E=3, Delta F=2.

This gives the next abstract bipyramid B_(n+1) and preserves the underlying PL 2-sphere. The certificate checks this combinatorial construction for the 6->7 and 7->8 steps.

The operation is a topological/combinatorial refinement, not a metric isometry. To obtain a regular n+1-gon, the new vertex and all equatorial vertices must be repositioned on the target circle; the associated edge lengths and Dirichlet conductances change.

### 9.2 Bistellar edge flip (2–2 move)

Two adjacent triangles sharing an edge can be retriangulated using the other diagonal of their quadrilateral, provided the new diagonal is not already present and the local link conditions hold. This preserves the PL surface and the vertex count, but changes the graph Laplacian and its spectrum.

### 9.3 Stellar face subdivision (1–3 move)

Insert a vertex inside a triangular face and connect it to its three vertices. This adds one vertex, three edges and two faces. It preserves the PL surface but changes the carrier and its energy form.

### 9.4 Duality, prism and antiprism

The n-gonal bipyramid is combinatorially dual to the n-gonal prism. Duality exchanges vertices and faces and should be tracked separately from a primal graph Laplacian: the dual graph and primal graph are not the same operator.

An n-gonal antiprism is a different carrier, with two offset n-gonal rings and triangular lateral faces. It is not obtained from a bipyramid merely by relabelling. Its dual is a trapezohedron. A bipyramid-to-antiprism comparison therefore needs an explicit map or a sequence of allowed polyhedral operations, with metric and incidence preservation checked separately.

Truncation, rectification/ambo, dualization and snub operations may be recorded as further transformations, but each changes vertex/edge/face data in its own way. Do not claim that these preserve the Dirichlet spectrum or the physical inertia.

## 10. Mosco convergence and the Archimedean energy question

For closed nonnegative quadratic forms E_n on compatible Hilbert spaces, Mosco convergence to E requires:

- **liminf:** weakly convergent u_n -> u implies E(u)<=liminf E_n(u_n);
- **recovery:** for each u, there exists u_n -> u strongly with E(u)>=limsup E_n(u_n).

For varying discrete spaces, the Hilbert-space identifications and meanings of weak/strong convergence must be specified. Under the appropriate hypotheses, Mosco convergence is equivalent to strong resolvent convergence and semigroup convergence (Kuwae–Shioya framework).

A genuine continuum programme needs:
1. a sequence of meshes with mesh size h_n->0;
2. vertex measures and edge conductances with declared scaling;
3. interpolation/reconstruction maps into a common L2 space;
4. uniform coercivity/Poincare control on mean-zero spaces;
5. liminf and recovery proofs;
6. for inertial dynamics, convergence of mass and damping forms as well as stiffness forms;
7. for Green–Kubo, convergence of full generators, currents, equilibrium inner products and control near zero temporal frequency.

The three objects B6,B7,B8 are a useful finite comparison, but are not by themselves a refining sequence. Even B_n with n->infinity is not a shape-regular refinement of a two-dimensional sphere: the two apices remain connected to the whole equator, so the maximum triangle diameter does not tend to zero. A separate global subdivision/refinement scheme is required for a sphere Mosco limit.

The perimeter inequalities of Section 2 provide geometric lower/upper bounds. They do not prove energy lower/upper bounds. The intended theorem is a future result: identify hypotheses under which a compatible pair of inner/outer discretizations yields energy bounds and a Mosco limit.

## 11. Exact audit targets and epistemic ledger

The companion Python/SymPy certificate checks exactly for n=6,7,8:
- vertex, edge and face counts;
- oriented boundary composition partial_1 partial_2=0;
- exact ranks of boundary maps and Betti numbers (1,0,1);
- graph Laplacian characteristic polynomial against the Chebyshev formula;
- edge-stellar subdivision B6->B7->B8, including the local count changes.

Labels:
- **PROVED / EXACT_CERTIFICATE (once script is run):** finite incidence, boundary ranks, Euler counts, characteristic-polynomial identities and the stated edge-subdivision combinatorics.
- **PROVED (analytic derivation):** the spectral formula for the unweighted graph Laplacian of B_n, and the Walsh spectrum of Q6.
- **EXACT_WITH_HYPOTHESES:** Green–Kubo resolvent reducing to an inverse Dirichlet operator for a reversible generator of the specified form.
- **NUMERIC:** the earlier finite-band Q6-to-sphere generalized eigenvalue comparison (source PR #1981 reports condition ratio about 7199.36; it is not an interval-certified inequality).
- **OPEN:** energy equivalence with a spherical continuum form; Mosco convergence; physical calibration of mass, damping, time and stress; B7/Fano incidence map; spectral or inertial invariance under the transformations; bipyramid-to-antiprism geometric equivalence.

No CI result or execution of the new certificate is claimed by this document alone.

## 12. Immediate research tasks

1. Re-run the exact certificate in the BBGN repository and retain full output/environment.
2. Import the original Q6 energy, harmonic sampling and Green–Kubo scripts from theorem with immutable provenance.
3. Correct and freeze the T144 normalization convention before reusing its commutator identity.
4. Construct explicit coordinates and weighted edge forms for B6,B7,B8; compare unweighted and metric-weighted spectra.
5. Define mass and damping matrices and compute generalized modal frequencies; distinguish spatial from temporal frequency.
6. Specify the B7–Fano–Heawood incidence map and test Singer equivariance.
7. Design a globally refining triangulation family (not just increasing the equatorial polygon) for a sphere Mosco programme.
8. Compare bipyramid, prism, antiprism and dual transformations at the level of chain maps, Dirichlet forms, Laplacians and inertia.

## 13. References and source map

See ../references/GEOM-BB-08_BIBLIOGRAPHY.md for the annotated bibliography. Key references include Archimedes' Measurement of a Circle and On the Sphere and Cylinder; Mosco's variational convergence; Kuwae–Shioya's spectral structures; Hinz–Teplyaev's graph approximation of Dirichlet forms; Calder–García Trillos on graph Laplacian convergence; Bungert–Slepčev (2026) on graph Dirichlet energies on intersecting manifolds; and Pachner/bistellar moves for triangulations.

### Repository provenance
- theorem PR #1981: https://github.com/fabianleonaressi95/theorem/pull/1981
- theorem PR #647: https://github.com/fabianleonaressi95/theorem/pull/647
- theorem PR #419: https://github.com/fabianleonaressi95/theorem/pull/419
- theorem PR #422: https://github.com/fabianleonaressi95/theorem/pull/422
- theorem PR #1678: https://github.com/fabianleonaressi95/theorem/pull/1678
- theorem PR #1498: https://github.com/fabianleonaressi95/theorem/pull/1498
- theorem PR #1500: https://github.com/fabianleonaressi95/theorem/pull/1500

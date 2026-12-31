# GEOM-BB-09 — Three-Axis Secant Geometry, Vesicae and Discrete-to-Continuum Dirichlet Theory

**Status:** research dossier; exact identities are distinguished from convergence programmes.  
**Framework:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN).  
**Coordinates:** X = East–West, Y = North–South, Z = Zenith–Nadir.  
**Related dossier:** GEOM-BB-08 (B6/B7/B8, graph spectra, Dirichlet bands and inertia).

## 1. Objective

The continuum object is the unit sphere
\[
S^2=\{x=(x_X,x_Y,x_Z)\in\mathbb R^3:|x|=1\}.
\]
The discrete objects are not merely three isolated bipyramids. They are polygonal samples of the complete family of plane sections of the sphere. The intended bridge is

\[
(X,Y,Z)\to \text{secant planes}\to \text{section circles}
\to \text{vesicae and polygons}\to \text{weighted discrete energies}
\to \text{the spherical Dirichlet form}.
\]

The three axes fix a Cartesian frame and provide canonical reference sections. Rotating the normal through the whole unit sphere, rather than retaining only the three coordinate normals, restores rotationally invariant geometry.

## 2. Three-axis parametrisation of every secant plane

Let
\[
n=(n_X,n_Y,n_Z)\in S^2,\qquad -1<t<1.
\]
The plane and its spherical section are
\[
\Pi(n,t)=\{x:n\cdot x=t\},\qquad
C(n,t)=S^2\cap\Pi(n,t).
\]
The section is a circle with Euclidean radius
\[
\rho(t)=\sqrt{1-t^2}
\]
and centre (in the ambient Euclidean space) \(tn\). Its spherical/geodesic radius is \(\arccos t\) from the pole \(n\).

Use spherical coordinates for the normal:
\[
n(\vartheta,\varphi)=
(\sin\vartheta\cos\varphi,\,
 \sin\vartheta\sin\varphi,\,
 \cos\vartheta).
\]
Thus X,Y,Z are not three privileged directions in the final answer; they are the frame from which every orientation is generated.

The same unoriented plane is represented by \((n,t)\) and \((-n,-t)\). One may either quotient by this equivalence or work on \(S^2\times(-1,1)\) and keep the harmless double counting with a stated normalization.

### 2.1 Coordinate reference sections

The three central coordinate planes give
\[
\Pi(e_X,0):x=0,\quad
\Pi(e_Y,0):y=0,\quad
\Pi(e_Z,0):z=0.
\]
Their intersections with the sphere are the YZ, XZ and XY great circles. Parallel offsets
\[
x=t,\quad y=t,\quad z=t
\]
give three one-parameter pencils of small circles. These are calibration families, not a substitute for all normals \(n\).

### 2.2 Secant, tangent and limiting cases

- \(|t|<1\): genuine secant plane and nondegenerate circular section.
- \(t=0\): central secant, hence a great circle.
- \(|t|\uparrow1\): the circle contracts to a pole.
- \(|t|=1\): tangent plane, a degenerate limiting section.

This separates secant geometry from tangent geometry without losing the latter as a boundary case.

## 3. Circle parametrisation and polygonal samples

Choose an orthonormal frame \((u,v)\) in \(n^\perp\). For phase \(\alpha\), the regular m-gon on \(C(n,t)\) has vertices
\[
x_j=tn+\sqrt{1-t^2}\left[
u\cos(\alpha+2\pi j/m)+
v\sin(\alpha+2\pi j/m)\right],
\quad j=0,\ldots,m-1.
\]
The chord length is
\[
\ell_m(t)=2\sqrt{1-t^2}\sin(\pi/m),
\]
and the arc step is
\[
h_m(t)=\frac{2\pi\sqrt{1-t^2}}m.
\]
The three initial polygon families are m=6,7,8; m is then allowed to increase. For a fixed nondegenerate section, \(m\to\infty\) makes the polygonal cycle dense in its circle.

A cycle energy consistent with the one-dimensional continuum energy is
\[
E_{n,t,m}(f)=
\sum_{j=0}^{m-1}
\frac{(f(x_{j+1})-f(x_j))^2}{h_m(t)},
\qquad x_m=x_0.
\]
For smooth f and fixed \((n,t)\), this is a standard periodic finite-difference/Riemann approximation to
\[
E_{C(n,t)}(f)=\int_{C(n,t)}|\partial_s f|^2\,ds.
\]
At \(|t|\to1\), the section degenerates; uniform estimates must therefore either exclude a shrinking polar collar or control it separately.



### 3.1 A quantitative polygon-to-circle energy lemma

Fix one nondegenerate section circle C of length L=2πρ, and let h=L/m. Parametrize it by arc length s∈[0,L], periodically, and sample f at s_j=jh. Define
[
E_m(f)=sum_{j=0}^{m-1}rac{(f(s_{j+1})-f(s_j))^2}{h},
qquad
E_C(f)=int_0^L|f'(s)|^2,ds.
]
For f∈H²(C), the following estimate is exact:
[
oxed{
0le E_C(f)-E_m(f)
le rac{h^2}{pi^2}int_0^L|f''(s)|^2,ds
=rac{4ho^2}{m^2}int_C|f''|^2,ds.
}
]

**Proof.** On each interval I_j=[s_j,s_{j+1}], let
[
g_j=rac1hint_{I_j}f'(s),ds
=rac{f(s_{j+1})-f(s_j)}h.
]
Then
[
E_C(f)-E_m(f)
=sum_jint_{I_j}|f'(s)-g_j|^2,dsge0.
]
The sharp mean-zero Neumann Poincaré inequality on an interval of length h gives
[
int_{I_j}|f'-g_j|^2ds
le rac{h^2}{pi^2}int_{I_j}|f''|^2ds.
]
Summing over j proves the estimate.

Thus, for every fixed nondegenerate section, the polygonal cycle energy converges from below at rate O(m^{-2}) for H² data. This is stronger than pointwise convergence and supplies an explicit sectionwise error bound.

For the all-secant average, the same estimate gives
[
0le mathcal Q_{sec}(f)-mathcal Q_{sec,m}(f)
le rac4{m^2}
int_{S^2}int_{-1}^1
ho(t)^2left(int_{C(n,t)}|partial_s^2f|^2dsight)d
u(n,t),
]
provided the weighted second-derivative integral on the right is finite. For smooth ambient f this finiteness must be justified with a uniform estimate near the tangent limit |t|=1; it is not silently assumed. This bound concerns the polygonal approximation inside each section. It does not control the separate finite quadrature error in (n,t), nor does it produce a globally assembled graph or a Mosco theorem.

## 4. Exact continuum identity using all secant planes

Let \(d\sigma(n)\) be ordinary area measure on the normal sphere (total mass \(4\pi\)). Define the probability measure on oriented secant parameters by
\[
d\nu(n,t)=\frac{d\sigma(n)}{4\pi}\,\frac{dt}{2},
\qquad (n,t)\in S^2\times[-1,1].
\]
For \(f\in C^1(S^2)\), define
\[
\mathcal Q_{\rm sec}(f)=
\int_{S^2}\int_{-1}^1
\left(\int_{C(n,t)}|\partial_s f|^2\,ds\right)
\frac{dt}{2}\frac{d\sigma(n)}{4\pi}.
\]
Then
\[
\boxed{
\mathcal Q_{\rm sec}(f)=
\frac{\pi}{16}
\int_{S^2}|\nabla_{S^2}f|^2\,dA.
}
\]
This is an exact identity for the stated normalization, not a numerical conjecture.

**Proof.** Write \(x\in C(n,t)\), so \(t=n\cdot x\). The coarea formula on the sphere gives
\[
dA(x)=\frac{ds\,dt}{|\nabla_{S^2}(n\cdot x)|}
=\frac{ds\,dt}{\sqrt{1-t^2}},
\]
hence \(ds\,dt=\sqrt{1-t^2}\,dA\). The unit tangent to the section is
\[
\tau(n,x)=\frac{n\times x}{\sqrt{1-(n\cdot x)^2}}.
\]
For fixed x, write \(n=tx+\sqrt{1-t^2}\,q(\phi)\), where q runs around the unit tangent circle. Then \(\tau\) is uniformly distributed among unit tangent directions and
\[
\int_0^{2\pi}|\langle\nabla f,\tau(\phi)\rangle|^2d\phi
=\pi|\nabla f|^2,
\qquad
\int_{-1}^1\sqrt{1-t^2}\,dt=\frac\pi2.
\]
Including the factors \(1/(4\pi)\) and \(1/2\) in \(d\nu\) gives \(\pi/16\). QED.

For central sections only (t=0), with probability measure \(d\sigma(n)/(4\pi)\), the corresponding identity is
\[
\int_{S^2}\int_{C(n,0)}|\partial_s f|^2ds\,
\frac{d\sigma(n)}{4\pi}
=\frac14\int_{S^2}|\nabla f|^2dA.
\]
The all-secants formula is a different averaging procedure and must not be conflated with the great-circle-only formula.

## 5. Vesicae generated by pairs of secant sections

For p in \(S^2\) and geodesic radius r, define the spherical cap
\[
D(p,r)=\{x\in S^2:d_{S^2}(x,p)\le r\}.
\]
For two centres p,q and a common radius r, define the spherical vesica/lens
\[
V(p,q;r)=D(p,r)\cap D(q,r).
\]
Its boundary consists of arcs of the two small circles
\[
p\cdot x=\cos r,\qquad q\cdot x=\cos r,
\]
which are plane sections of the sphere. Thus vesicae are domains assembled from secant-circle boundaries.

The three axis-opposed pairs are
\[
(e_X,-e_X),\quad(e_Y,-e_Y),\quad(e_Z,-e_Z).
\]
For a nontrivial vesica, use non-antipodal centres with separation \(0<d(p,q)<2r\) and \(r<\pi\); antipodal axis pairs are useful as reference axes but require care because equal caps centred at antipodes have special overlap geometry. Oblique pairs are obtained by rotating the axis pairs.

A second useful construction is the lens between two caps whose centres are selected from different axes, e.g. \(e_X,e_Y\), and then rotated by SO(3). The intersection points of their boundary circles are obtained by solving the two plane equations together with \(|x|=1\). This gives an exact algebraic construction when the data are rational/algebraic.

## 6. Bipyramids as section carriers, not continuum approximants by themselves

For each polygonal section, one may adjoin the two axis poles \(+n,-n\) and cone the polygon to both poles. At t=0 this is the symmetric bipyramid B_m. At t≠0 the two apex-to-ring distances differ:
\[
|n-x|=\sqrt{2(1-t)},\qquad
|-n-x|=\sqrt{2(1+t)}.
\]
The resulting object is an asymmetric secant bipyramid. Its combinatorics remains that of a bipyramid, but its metric is no longer symmetric.

The cases m=6,7,8 recover B6/B7/B8 as central-section carriers. These finite objects are useful local models. A genuine approximation of the whole sphere requires a growing, overlapping family of sections and a compatible global discretisation; one bipyramid per m is not enough.

## 7. Discrete-to-continuum programme

Choose finite secant quadrature sets \((n_i,t_i,w_i)_{i=1}^{N_h}\), and on each section choose m_i polygon samples. Define
\[
\mathcal Q_h(f_h)=
\sum_{i=1}^{N_h}w_i
\sum_{j=0}^{m_i-1}
\frac{(f_h(x_{i,j+1})-f_h(x_{i,j}))^2}{h_{i}},
\]
with weights approximating \(d\nu\). Avoid counting the same geometric edge repeatedly without compensating weights. The discrete data must be assembled into a common global vertex set or related to a common interpolation space; otherwise the sum of independent cycles is only a collection of probes, not yet a graph approximation of \(S^2\).

The proof programme is:

1. **Angular/offset quadrature:** prove convergence of weighted samples \((n_i,t_i)\) to \(d\nu\). Spherical designs can control angular moments, but offset quadrature in t is also required.
2. **Within-section limit:** prove polygon cycle energies converge to \(E_{C(n,t)}\), uniformly away from the polar degeneracy, with a controlled polar remainder.
3. **Integrated limit:** combine the two limits and prove \(\mathcal Q_h\to(\pi/16)\mathcal E_{S^2}\) on a core such as \(C^1(S^2)\).
4. **Common Hilbert spaces:** specify vertex measures, interpolation/restriction maps and convergence to \(L^2(S^2,dA)\).
5. **Mosco convergence:** establish liminf and recovery sequence for the global forms, not merely pointwise convergence on smooth test functions.
6. **Operator consequences:** infer strong resolvent and semigroup convergence under the appropriate closed-form hypotheses.
7. **Boundary and vesica modules:** define discrete Dirichlet-to-Neumann maps on vesica boundaries and prove trace/flux convergence separately.

A key design decision is whether the final discrete object is (a) a weighted family of cycle probes, (b) the union graph of their vertices and edges, or (c) a triangulation/mesh reconstructed from their intersections. These are different models and require different convergence proofs.

## 8. Funk–Radon, secant Radon and integral geometry

The central-circle subfamily t=0 is the classical Funk/spherical Radon transform: it maps a function to its integrals/means over great circles. It is not identical to the energy transform above, which integrates squared tangential derivatives. The energy identity in §4 is proved directly by incidence geometry and coarea.

All secant sections \(C(n,t)\) form a larger family than great circles. Related literature studies:
- Funk's transform and spherical Radon transforms on great circles;
- generalized Funk–Radon transforms over hyperplane sections through a common point;
- spherical Radon transforms and inversion;
- Crofton/integral-geometric formulas for measures of intersections with families of planes.

These references motivate the geometry but do not by themselves prove the discrete Mosco limit proposed here.

## 9. Spectral, Green and inertial consequences

The limiting form is a constant multiple of the spherical Dirichlet form. Its associated operator is correspondingly a constant multiple of the nonnegative Laplace–Beltrami operator (depending on the sign convention). On the unit sphere the eigenvalues of \(-\Delta_{S^2}\) are \(\ell(\ell+1)\), with multiplicity \(2\ell+1\). The constant \(\pi/16\) scales the operator if the form is used without renormalisation.

Green operators require a zero-mean condition or a Dirichlet boundary condition on a domain; the full sphere Laplacian has constants in its kernel. Vesica domains supply natural test domains for Dirichlet and Neumann boundary-response problems.

Inertia is not determined by the Dirichlet form alone. A mechanical/spectral limit also needs discrete mass forms \(M_h\), and possibly damping forms \(C_h\), with their own convergence. The generalized eigenproblem
\[
K_h\phi_h=\omega_h^2M_h\phi_h
\]
must be studied separately. Do not identify spatial Laplace frequency with temporal frequency or generalized inertial frequency.

## 10. Exact / conditional / open status

- **EXACT:** parametrisation of all sphere-plane sections; radius formula; polygon chord/arc formulas; coarea identity in §4 with the stated normalization; central-section identity.
- **EXACT finite geometry:** for each fixed m, the cycle and central bipyramid combinatorics are finite and explicit.
- **PROVED:** for each fixed nondegenerate section and f∈H²(C), the polygonal cycle energy is bounded above by the circle energy, with explicit error at most (h²/π²)∫|f''|² = (4ρ²/m²)∫|f''|² (Section 3.1).
- **CONDITIONAL:** integrating this estimate uniformly over all secant sections requires finiteness/control of the weighted second-derivative integral near |t|=1; finite angular/offset quadrature has a separate error.
- **OPEN:** a chosen finite secant quadrature and assembled global graph/mesh satisfy Mosco convergence to the spherical Dirichlet form.
- **OPEN:** vesica Dirichlet-to-Neumann and trace/flux convergence.
- **OPEN:** mass/damping calibration and generalized inertial spectral convergence.
- **OPEN:** a geometrically canonical bridge from the secant sampling family to the Q6 finite structures; this requires explicit maps and equivariance, not analogy.

## 10.1 Reproducible polygonal secant quadrature experiment

The numerical script `certificates/geom_bb_09_secant_quadrature_audit.py` approximates the all-secants functional using:
- Gauss–Legendre nodes for the normal latitude and the section offset;
- uniform angular sampling for the normal longitude;
- regular m-gons on each section circle;
- arc-length normalization of each polygonal cycle energy.

It tests `f=x,y,z`, whose exact continuum target is `π²/6), and `f=xy`, whose target is `π²/10). The latter follows from
`∫_{S²}|∇_{S²}(xy)|²dA=8π/5).

With quadrature parameters `n_mu=16, n_phi=32, n_offset=16`, the results include:

| m | approximation for x | absolute error | approximation for xy | absolute error |
|---:|---:|---:|---:|---:|
| 6 | 1.500175697126 | 1.44758e-1 | 0.731355732702 | 2.55605e-1 |
| 7 | 1.537596722200 | 1.07337e-1 | 0.792316340948 | 1.94644e-1 |
| 8 | 1.562280137660 | 8.26539e-2 | 0.834424549256 | 1.52536e-1 |
| 16 | 1.624093516522 | 2.08406e-2 | 0.946643398996 | 4.03170e-2 |
| 32 | 1.639848127497 | 5.08594e-3 | 0.976820145082 | 1.01403e-2 |
| 64 | 1.643805814645 | 1.12825e-3 | 0.984502741470 | 2.45770e-3 |

The x/y/z values at m=32 have spread `5.55e-15` for this product quadrature. This is a useful numerical axis-covariance check. The errors decrease as m increases in these tested cases, consistent with polygonal cycle energies approaching their circle energies.

**Epistemic label: NUMERIC.** These data do not prove a uniform estimate for all sections, do not certify the offset/angular quadrature error independently, do not assemble the cycles into a global graph, and do not establish Mosco convergence. In particular, this experiment tests the polygonal section probes only; the global discrete-to-continuum theorem remains OPEN.



## 10.2 A global three-axis mesh: octahedron, great-circle arcs and surface FEM

The independent secant cycles are now supplemented by a genuine global mesh. The canonical macro-mesh is the coordinate octahedron
[
V_0=\{\pm e_X,\pm e_Y,\pm e_Z\}\subset S^2,
]
with its eight triangular faces
[
(\epsilon_Xe_X,\epsilon_Ye_Y,\epsilon_Ze_Z),
\qquad \epsilon_X,\epsilon_Y,\epsilon_Z\in\{\pm1\}.
]
It is the three-axis analogue of the six-vertex/eight-triangle spherical macro-triangulation used in the surface finite-element literature.

### 10.2.1 Refine and project

For every edge with endpoints u,v on the unit sphere, introduce its normalized midpoint
[
m(u,v)=\frac{u+v}{\lVert u+v\rVert}.
]
Split each planar triangular face into four triangles using its three edge midpoints, then project each new midpoint radially onto S². Repeat.

Every edge joins two points of S² and its radial image is the shorter great-circle arc between them. The edge therefore lies on a central secant plane
[
\Pi(n,0)=\{x:n\cdot x=0\},
\qquad n=\frac{u\times v}{\lVert u\times v\rVert}.
]
Thus the global mesh is assembled entirely from arcs belonging to the central-secant family. The three coordinate axes determine the initial six vertices; oblique great circles arise automatically under refinement. Offset sections n·x=t remain available for the all-secants energy probes and for vesica boundaries.

The exact combinatorial counts at refinement level l are
[
F_l=8\,4^l,\qquad E_l=12\,4^l,\qquad V_l=4\,4^l+2,
\qquad V_l-E_l+F_l=2.
]
Indeed each triangular face produces four children, each old edge receives one new midpoint, and Euler's relation is preserved. These counts are **EXACT**.

### 10.2.2 Discrete energy and mass

Let P_l be the inscribed polyhedral surface and S_l its triangulation. Let X_l be the continuous, facewise affine finite-element space. For v_l∈X_l define
[
\mathcal E_l(v_l)=\sum_{T\in S_l}\int_T
|\nabla_{P_l}v_l|^2\,dA_l,
\qquad
\mathcal M_l(v_l)=\sum_{T\in S_l}\int_T|v_l|^2\,dA_l.
]
The stiffness matrix is the usual surface-FEM matrix
[
K^{(l)}_{ij}=\sum_{T\in S_l}\int_T
\nabla_{P_l}\phi_i\cdot\nabla_{P_l}\phi_j\,dA_l,
]
and the mass matrix is
[
M^{(l)}_{ij}=\sum_{T\in S_l}\int_T\phi_i\phi_j\,dA_l.
]
A lumped diagonal mass is useful computationally, but the consistent mass above is the variational reference. The nonnegative discrete Laplacian is defined by
[
K^{(l)}u=\lambda_l M^{(l)}u.
]

Use radial projection p_l:P_l→S² to lift functions and compare all levels in the common space L²(S²,dA). Extend the lifted form by +∞ outside the lifted finite-element space. This is the correct framework in which to formulate Mosco convergence; comparing raw matrices of different sizes is not.

### 10.2.3 What is established and what remains

The refinement rule and the counts above are exact. The new script
`certificates/geom_bb_09_octahedral_secant_mesh_audit.py` constructs levels 0–3 and checks:
- exact counts and Euler characteristic;
- nondegeneracy of every planar triangle;
- maximum geodesic edge length and minimum/maximum face areas;
- surface-FEM energies of the coordinate functions x,y,z;
- the first eight positive generalized eigenvalues using a lumped mass diagnostic.

The continuum targets on the unit sphere are
[
\int_{S^2}|\nabla_{S^2}x|^2dA
=\int_{S^2}|\nabla_{S^2}y|^2dA
=\int_{S^2}|\nabla_{S^2}z|^2dA=\frac{8\pi}{3},
]
and
[
\operatorname{Spec}(-\Delta_{S^2})
=0,\ 2\ (\text{multiplicity }3),\ 6\ (\text{multiplicity }5),\ldots
]
The script's computed values are **NUMERIC**, not interval-certified.

For a Mosco theorem one must still give a uniform shape-regularity proof for this projected refinement, establish the radial-lift metric/measure estimates, and prove the liminf and recovery-sequence statements for the lifted forms. The surface-FEM theory of Dziuk and Elliott supplies the established analytic framework for triangulated-surface PDEs and refine-and-project constructions; it does not remove the need to verify the hypotheses for this exact BBGN mesh and to state the Mosco transfer carefully. Once those geometric estimates are in place, standard surface-FEM convergence results can be invoked for resolvents and elliptic problems. The dossier therefore labels the global Mosco conclusion **OPEN / CONDITIONAL**, not PROVED.

### 10.2.4 Vesicae on the global mesh

A spherical vesica V(p,q;r)=D(p,r)∩D(q,r) is now a subdomain of the same global sphere mesh, not a separate graph. Its boundary arcs lie on offset secant circles p·x=cos r and q·x=cos r. For a boundary-fitted discretisation, refine/intersect the mesh with these two small circles and triangulate the clipped cells. Alternatively, use an unfitted cut-surface FEM with a consistent treatment of cut cells and boundary traces. The convergence of the resulting Dirichlet-to-Neumann maps remains a separate **OPEN** task; it is not implied by the closed-sphere mesh convergence.

## 11. Annotated bibliography

1. **P. Funk (1916),** *Über Flächen mit lauter geschlossenen geodätischen Linien*, Math. Ann. 74, 278–300. Classical origin of the great-circle transform (historical reference; consult original/modern expositions).
2. **A. Kurusa (1993),** “The Radon transform on half sphere,” Acta Sci. Math. (Szeged) 58, 143–158. Spherical Radon and dual Radon transforms, inversion, range and null spaces. https://acta.hu/download.phtml?id=2136
3. **X. Guo-Ming (1988),** “Spherical Radon Transform,” Geophysical Journal International 95(2), 361–370. Reconstruction from integrals along great circles. https://doi.org/10.1111/j.1365-246X.1988.tb00474.x
4. **M. Quellmalz (2020),** “The Funk–Radon transform for hyperplane sections through a common point,” Analysis and Mathematical Physics 10, article 38. Generalizes great-circle data to sphere sections by hyperplanes through a fixed interior point; especially relevant to pencils of secants through the origin. https://doi.org/10.1007/s13324-020-00383-2
5. **A. Markoe (2006),** *Analytic Tomography*, Cambridge University Press, chapter “Generalizations and Variants of the Radon Transform.” Background on Funk transform, weighted transforms and integration over submanifolds. https://doi.org/10.1017/CBO9780511530012
6. **D. Hug and R. Schneider (2020),** “Integral geometry of pairs of hyperplanes or lines,” Archiv der Mathematik 115, 339–351. Crofton-type motion-invariant measures for plane/line families. https://doi.org/10.1007/s00013-020-01465-0
7. **D. Schiefeneder and M. Haltmeier (2017),** “The Radon Transform over Cones with Vertices on the Sphere and Orthogonal Axes,” SIAM J. Appl. Math. Relevant to transforms with spherical vertices and orthogonal axes. https://doi.org/10.1137/16M1079476
8. **R. Hielscher, D. Potts and M. Quellmalz,** “An SVD in Spherical Surface Wave Tomography.” Discusses Funk–Radon transforms, spherical harmonics and great-circle arcs. https://www-user.tu-chemnitz.de/~potts/paper/SVDSphericalWave.pdf
9. **G. Dziuk (1988),** “Finite Elements for the Beltrami Operator on Arbitrary Surfaces,” in *Partial Differential Equations and Calculus of Variations*, Lecture Notes in Mathematics 1357, 142–155. Foundational surface finite-element method for triangulated approximations of smooth surfaces. https://www.cs.jhu.edu/~misha/ReadingSeminar/Papers/Dziuk88.pdf
10. **G. Dziuk and C. M. Elliott (2013),** “Finite Element Methods for Surface PDEs,” *Acta Numerica* 22, 289–396. Review of surface FEM, triangulated surfaces, geometric lifts and refine-and-project constructions; includes the six-vertex/eight-triangle macro-mesh for the sphere. https://doi.org/10.1017/S0962492913000056
11. **A. Demlow (2009),** “Higher-Order Finite Element Methods and Pointwise Error Estimates for Elliptic Problems on Surfaces,” *SIAM Journal on Numerical Analysis* 47(2), 805–827. Establishes a priori estimates separating PDE discretisation error from geometric approximation error. https://doi.org/10.1137/070708135

### Bibliography boundary

The cited Funk/Radon and integral-geometry literature establishes the right transform families and inversion context. It does not automatically establish the specific discrete energy convergence, the vesica boundary operator limit, or the BBGN/Q6 identification. Those remain separate proof obligations.

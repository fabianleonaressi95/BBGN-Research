# GEOM-BB-13G — Oriented Cartesian projective geometry, cut-and-project, and celestial/Poincaré/Frolov spheres

**Repository:** \`fabianleonaressi95/BBGN-Research\`  
**Branch:** \`geom/mobiusons-polariton-fluids-lorentzian-tetrads\`  
**Status:** **STRUCTURAL COMPATIBILITY ESTABLISHED / IDENTIFICATIONS CONDITIONAL / PHYSICAL BRIDGE OPEN**  
**Depends on:** GEOM-BB-12F and GEOM-BB-13A.

## 1. Question and conclusion

Does the cut-and-project construction with three common oriented axes and two hemispheric visions belong to the programme of *oriented Cartesian projective geometry*, and can it be related to the Frolov/Kerr, celestial and Poincaré spheres?

**Answer:** yes, at the level of a coherent geometric architecture. It is not yet a theorem that all these spheres are one geometric object. They are distinct realizations with different ambient spaces, metrics, equivalence relations and symmetry groups. The bridge must be expressed by explicit maps and commuting actions.

The proposed architecture has four layers:

1. an oriented Cartesian 3-space with common axes \(X\) (East–West), \(Y\) (North–South), \(Z\) (Zenith–Nadir), seen in two hemispheric visions \(L,R\);
2. a rank-six cut-and-project superspace, with physical and internal 3-spaces;
3. an oriented projective compactification of the Cartesian space;
4. a Lorentzian null-direction sphere at an observer, together with the separate Poincaré sphere of polarization states and the Kerr/Frolov ray dynamics.

The \(L/R\) labels must remain the two views of the same three axes. They are not six unrelated axes, and they are not automatically identical to the physical/internal cut-and-project decomposition.

## 2. Oriented Cartesian projective completion

Use homogeneous coordinates \([X:Y:Z:W]_+\), where equivalence is by positive scale only:
\[
(X,Y,Z,W)\sim \lambda(X,Y,Z,W),\qquad \lambda>0.
\]
The oriented projective 3-space is
\[
\mathbf T_3=(\mathbb R^4\setminus\{0\})/\mathbb R_{>0}.
\]
Its spherical model is \(S^3\), with antipodal points kept distinct. The affine chart \(W>0\) gives one oriented copy of \(\mathbb R^3\); \(W<0\) gives the opposite/back chart; \(W=0\) is the oriented plane at infinity, an \(S^2\).

This is a strong formal match to the project's insistence on preserving orientation and two-sidedness. It is also a warning: the antipode in \(\mathbf T_3\) is not identified with the original point. Passing to ordinary unoriented \(\mathbb{RP}^3\) would quotient by \(Z\sim-Z\), losing precisely the sign distinction the oriented construction is meant to preserve.

**Candidate interpretation, not yet identified:** the two BBGN visions \(L,R\) may be represented as two oriented affine charts or two hemispheric readings of a common projective completion. This requires an explicit coordinate map from the existing \(L/R\) variables to \([X:Y:Z:W]_+\). It must not be imposed merely because both constructions use two sides.

Reference: Jorge Stolfi, *Oriented Projective Geometry: A Framework for Geometric Computations*, Academic Press (1991), especially the two-sided/spherical model and the distinction between antipodal oriented points.

## 3. Cut-and-project is a different 3+3 split

The superspace decomposition
\[
\mathbb R^6=E_\parallel\oplus E_\perp,\qquad
\dim E_\parallel=\dim E_\perp=3
\]
is not the same as the projective affine chart plus its \(S^2\) boundary. The first is a decomposition of a six-dimensional covering space; the second compactifies a three-dimensional oriented affine geometry.

The correct bridge is a map, not an identification:
\[
\mathbb Z^6\overset{(\pi_\parallel,\pi_\perp)}{\longrightarrow}
E_\parallel\oplus E_\perp
\overset{\text{window}}{\longrightarrow}\Lambda(W)\subset E_\parallel
\overset{\iota}{\longrightarrow}\mathbf T_3.
\]
Here \(\iota\) is a chosen oriented projective chart/compactification of the physical 3-space. The internal coordinate controls selection and decoration; it is not itself a second physical hemisphere.

For the pairwise golden candidate in GEOM-BB-13A, the exchange \(L\leftrightarrow R\) mixes the parallel and internal coordinates. Thus the induced action must be carried through the window and then through \(\iota\). A window invariant under naive internal inversion is not sufficient.

## 4. Celestial sphere: null directions at an observer

At an event \(p\) in a Lorentzian spacetime, let \(u\) be a future-directed unit timelike observer and let \(k\) be a future null vector. The observer measures its spatial direction by projecting \(k\) orthogonally to \(u\) and normalizing:
\[
n=\frac{k}{-g(k,u)}-u,\qquad g(n,u)=0,\quad g(n,n)=1
\]
for signature \((-+++)\). The set of such directions is a unit \(S^2\) in the observer's rest space. Equivalently, it is the future null cone modulo positive rescaling.

Lorentz transformations act conformally on this celestial sphere. Under stereographic coordinates, the proper orthochronous Lorentz group acts through Möbius transformations, with the spin cover \(SL(2,\mathbb C)\) acting on \(\mathbb{CP}^1\).

This is the most direct relativistic target for the three oriented spatial axes: the observer's tetrad gives an oriented Cartesian frame on the celestial \(S^2\). The three axes determine directional coordinates; the null cone determines which directions are physically lightlike. The celestial sphere is not the whole spacetime and not the same as the \(S^3\) compactification of \(\mathbf T_3\).

## 5. Poincaré sphere: polarization, not spacetime direction

The optical Poincaré sphere represents normalized Stokes polarization states:
\[
S_1^2+S_2^2+S_3^2=1
\]
for fully polarized light. Its pure states are equivalently points of \(\mathbb{CP}^1\), and its two hemispheres distinguish opposite signs of circular polarization under a fixed convention. The equator represents linear polarization; the poles represent opposite circular polarizations.

It is topologically another \(S^2\), but its coordinates are Stokes parameters, not the observer's spatial direction cosines. Its natural unitary action is related to \(SU(2)\); more general optical transformations can act through Mueller/Stokes transformations. The fact that both the celestial sphere and Poincaré sphere can be represented by \(\mathbb{CP}^1\) does not identify their physical observables.

**Potential BBGN bridge:** use the celestial direction \(n\in S^2\) as the base and the polarization state \(s\in S^2_{\rm P}\) as a fibre or associated bundle. A ray then carries both a direction and a polarization state. The \(L/R\) hemispheric bookkeeping may encode directional orientation, polarization helicity, or both only if separate representation maps are supplied. Do not equate the two signs.

## 6. Frolov/Kerr: observer sky, null geodesics and polarization transport

There is no single universally standard mathematical object called “the Frolov sphere” established by the references checked here. The defensible interpretation in this project is the **celestial sphere of an observer in Kerr spacetime**, used to parameterize incoming/outgoing null directions and black-hole shadows, together with Frolov–Shoom's polarization-dependent geometric-optics corrections.

Frolov and Shoom, “Scattering of circularly polarized light by a rotating black hole,” *Physical Review D* 86, 024010 (2012), DOI 10.1103/PhysRevD.86.024010, study helicity-dependent corrections to photon trajectories in Kerr. In their approximation, the polarization sign distinguishes right/left circular polarization; in the zero-correction limit the ray approaches a null geodesic. This supports a coupling between ray direction, helicity and Kerr geometry, but it does not identify the celestial sphere with the Poincaré sphere.

A Kerr observer's celestial sphere is partitioned by the capture/scattering/trapping behavior of null geodesics; the shadow boundary is a curve on that sphere. Stereographic or gnomonic projection maps the observed directions to a screen. Möbius/conformal methods are relevant to the celestial directional sphere, while the detailed Kerr ray dynamics depend on the metric, observer tetrad and conserved quantities.

Therefore the project should use the phrase **Frolov–Kerr celestial-sphere construction** rather than postulate a separate “Frolov sphere”, unless a different specific Frolov construction is identified in the project's source dossier.

## 7. A precise candidate diagram

The intended bridge is a diagram of maps:
\[
\begin{array}{ccc}
\mathbb Z^6 & \xrightarrow{(\pi_\parallel,\pi_\perp),\,W} & \Lambda(W)\subset E_\parallel\\
&&\downarrow\iota_{\rm proj}\\
&&\mathbf T_3\cong S^3\\
&&\downarrow\text{observer/tetrad + null-direction map}\\
&&S^2_{\rm cel}\cong\mathbb{CP}^1\\
&&\downarrow\text{polarization-state map (separate data)}\\
&&S^2_{\rm P}\cong\mathbb{CP}^1.
\end{array}
\]
The final arrow is not a canonical map from direction to polarization. It means that a ray bundle can be augmented with a polarization state, with transport determined by the optical/spacetime equations.

The maps must be accompanied by group actions:
- oriented projective transformations on \(\mathbf T_3\);
- lattice automorphisms preserving the cut-and-project scheme and its window;
- Lorentz/Möbius action on \(S^2_{\rm cel}\);
- polarization/Jones \(SU(2)\) action and induced Stokes action on \(S^2_{\rm P}\);
- Kerr null-geodesic and polarization transport dynamics.

A valid bridge must show equivariance of each map under the relevant subgroup. Similar-looking spheres or matching dimensions are not proofs.

## 8. Where the three shared axes enter

Fix the observer's oriented orthonormal spatial triad \(e_X,e_Y,e_Z\), with the project's conventions:
- \(e_X\): Est–Ovest;
- \(e_Y\): Nord–Sud;
- \(e_Z\): Zenit–Nadir.

For a celestial direction \(n\), its directional coordinates are
\[
(n_X,n_Y,n_Z)=(g(n,e_X),g(n,e_Y),g(n,e_Z)),\qquad
n_X^2+n_Y^2+n_Z^2=1.
\]
The two hemispheric visions \(L,R\) are additional view/channel labels on these same components. Their exact action must be stated: observer reversal, orientation reversal, parity, time reversal, and helicity reversal are different operations.

This gives a direct place for the oriented Cartesian axes on the celestial sphere without selecting an arbitrary one of the six Q6 bits as time.

## 9. Falsifiable compatibility tests

1. **Projective orientation:** verify that the map to \(\mathbf T_3\) preserves positive-scale equivalence and does not quotient antipodes.
2. **Chart gluing:** identify exactly what \(L\) and \(R\) mean at \(W=0\); specify transition functions and orientation.
3. **Cut-and-project equivariance:** carry hemispheric exchange and each axis reversal through \(\pi_\parallel,\pi_\perp\), the window and the projective map.
4. **Celestial map:** from a Lorentzian metric and observer tetrad, derive the null-direction \(S^2\) and show how the three Cartesian axes give its coordinates.
5. **Möbius covariance:** verify the induced \(PSL(2,\mathbb C)\) action in stereographic coordinates.
6. **Polarization:** define Jones/Stokes variables independently of direction, then derive polarization transport along the ray; check the helicity sign convention against Frolov–Shoom.
7. **Kerr limit:** recover ordinary null geodesics when the polarization-dependent correction tends to zero; only then compare helicity-dependent corrections.
8. **Q6 lift:** define how the six parity labels decorate lattice points/rays and how the 64-to-60 operation acts. No modulo-two shortcut is accepted as a geometric equivalence.

## 10. Status ledger

| Claim | Status |
|---|---|
| Oriented projective 3-space has a two-sided spherical model \(S^3\) with antipodes distinct | **ESTABLISHED IN LITERATURE** |
| Its affine part has two oriented charts separated by an \(S^2\) at infinity | **ESTABLISHED IN THE ORIENTED PROJECTIVE MODEL** |
| A Lorentz observer's future null directions form \(S^2\) | **STANDARD LORENTZIAN GEOMETRY** |
| Lorentz transformations act conformally/Möbius on the celestial sphere | **STANDARD; LITERATURE SUPPORTED** |
| The optical Poincaré sphere is the sphere of normalized Stokes states | **STANDARD OPTICS** |
| Celestial and Poincaré spheres are the same physical sphere | **FALSE WITHOUT AN EXTRA IDENTIFICATION** |
| Frolov–Shoom supply Kerr helicity-dependent ray corrections | **LITERATURE ESTABLISHED** |
| There is a canonical separate object “Frolov sphere” | **NOT ESTABLISHED BY THE SOURCES CHECKED** |
| BBGN \(L/R\) are exactly the two oriented projective charts | **OPEN** |
| The Q6 cut-and-project model maps equivariantly to the Kerr celestial sphere | **OPEN** |
| The full Cartesian/projective/celestial/polarization bridge is established | **OPEN** |

## 11. Literature

- J. Stolfi, *Oriented Projective Geometry: A Framework for Geometric Computations*, Academic Press, 1991. Publisher record: https://shop.elsevier.com/books/oriented-projective-geometry/stolfi/978-0-12-672025-9. A freely accessible Stolfi report with the spherical two-sided model: https://graphics.stanford.edu/courses/cs348a-21-winter/Papers/Stolfi_Primitives_DECSRC_Report.pdf.
- V. P. Frolov and A. A. Shoom, “Scattering of circularly polarized light by a rotating black hole,” *Phys. Rev. D* 86, 024010 (2012), https://doi.org/10.1103/PhysRevD.86.024010 ; arXiv:1205.4479 https://arxiv.org/abs/1205.4479.
- “From the Lorentz Group to the Celestial Sphere,” https://www.researchgate.net/publication/280773544_From_the_Lorentz_Group_to_the_Celestial_Sphere; see also the celestial-sphere/null-cone and Möbius discussion in https://www.sciencedirect.com/topics/physics-and-astronomy/celestial-sphere.
- “Symmetries Shared by the Poincaré Group and the Poincaré Sphere,” *Symmetry* 5 (2013), https://www.mdpi.com/2073-8994/5/3/233.
- “Swings and roundabouts: optical Poincaré spheres for polarization and Gaussian beams,” https://pmc.ncbi.nlm.nih.gov/articles/PMC5247485/.

## 12. Decision

The cut-and-project programme **does belong** in the oriented Cartesian projective geometry project. Its natural role is to generate/organize a three-dimensional physical point set from a six-dimensional lifted lattice while preserving the two-view, three-axis convention. Oriented projective geometry supplies the two-sided compactification and oriented incidence framework. The celestial sphere supplies the observer's null directions; the Poincaré sphere supplies polarization states; Frolov–Kerr supplies the curved-spacetime ray and polarization dynamics.

These are compatible layers, not one already-proven identical sphere. The next dossier must construct the actual transition maps and test their equivariance. No physical unification, Maxwell derivation, or Q6 equivalence is claimed here.

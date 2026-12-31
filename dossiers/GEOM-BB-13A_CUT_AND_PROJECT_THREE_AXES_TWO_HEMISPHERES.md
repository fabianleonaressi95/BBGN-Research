# GEOM-BB-13A — Cut-and-project with three shared axes and two hemispheric visions

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Branch:** `geom/mobiusons-polariton-fluids-lorentzian-tetrads`  
**Status:** **MATHEMATICAL SETUP / COMPARISON SPECIFIED / BBGN IDENTIFICATION OPEN**  
**Depends on:** GEOM-BB-12F.

## 1. Purpose and geometric convention

The construction starts from three common oriented axes, each represented in two hemispheric visions:

- (X): Est–Ovest;
- (Y): Nord–Sud;
- (Z): Zenit–Nadir;
- (L,R): left and right representations of those same axes.

The six coordinates are ordered by axis-pairs,
[
q=(x_L,x_R; y_L,y_R; z_L,z_R)inmathbb Z^6,
]
when working on the covering lattice, and by the corresponding residues in ((mathbb Z_2)^6) for Q6. This pairwise ordering is deliberate: it prevents the two visions from being mistaken for six unrelated directions.

The purpose of this dossier is to compare candidate cut-and-project schemes, not to assume that the hemispheres are themselves physical and internal spaces.

## 2. Candidate A: pairwise golden/Fibonacci projection

Let (	au=(1+sqrt5)/2) and (s=sqrt{1+	au^2}). For each shared axis (iin{X,Y,Z}), define
[
p_i={q_{i,L}+	au q_{i,R}over s},qquad
w_i={-	au q_{i,L}+q_{i,R}over s}.
]
The two rows are orthonormal, so this is an orthogonal change of coordinates on each real coordinate pair. Collecting the three axes gives (E_parallelcongmathbb R^3) and (E_perpcongmathbb R^3).

For integer coordinates, if (p_i=0), then (q_{i,L}+	au q_{i,R}=0); irrationality of (	au) forces both integers to vanish. Thus the physical projection is injective on (mathbb Z^6). The internal projection is dense in (mathbb R^3), since each coordinate pair contains the irrational ratio (	au) and the three pairs are independent.

With a compact window (Wsubset E_perp) having nonempty interior and boundary of measure zero, the selected set is
[
Lambda_A(W)={pi_parallel(n):ninmathbb Z^6, pi_perp(n)in W}.
]
This is a valid rank-six cut-and-project scheme. In its simplest product-window form it gives a Cartesian product of three one-dimensional Fibonacci/Sturmian model sets (up to scale and window convention). It is therefore a useful **axis-respecting control model**, but it does not have full icosahedral symmetry: its construction singles out the three shared axes and factorizes over them.

### Exact action of hemispheric exchange

For one pair, write (u=(L,R)^T), (v=(p,w)^T), and
[
v={1over s}egin{pmatrix}1&	au\-	au&1end{pmatrix}u.
]
The exchange (S(L,R)=(R,L)) induces
[
S_{(p,w)}={1over 1+	au^2}
egin{pmatrix}
2	au&-	au\
-	au&-2	au
end{pmatrix}.
]
This matrix is an involution with eigenvalues (+1,-1), but it is not simply ((p,w)mapsto(p,-w)). It mixes the physical and internal coordinates. Consequently, a generic cut window is not automatically invariant under hemispheric exchange. Equivariance must be imposed and checked for the chosen window and the induced action.

This calculation is an important correction to any informal claim that swapping hemispheres merely reverses internal space.

## 3. Candidate B: canonical icosahedral six-dimensional projection

A genuinely icosahedral quasicrystal uses a rank-six lattice equipped with a specific icosahedrally compatible embedding into two three-dimensional invariant subspaces. The physical and perpendicular projections are related by the algebraic conjugation of the golden field, and the window is chosen in the perpendicular space with the appropriate icosahedral symmetry.

This construction is not obtained by independently applying the preceding 2-by-2 transform to X, Y, and Z. The icosahedral group acts irreducibly on the relevant three-dimensional representations and mixes the coordinate directions. A canonical construction must therefore specify:

1. the six generating vectors (or an equivalent explicit (6	imes6) projection matrix);
2. the lattice and its metric;
3. the physical and perpendicular projectors;
4. the icosahedral group action on the lattice;
5. the acceptance window and boundary convention.

The icosahedral scheme is the correct comparator if the target is icosahedral symmetry. It must not be called BBGN-canonical until its group action has been conjugated to the shared-axis/two-vision convention and shown to preserve the intended hemispheric operations.

## 4. Candidate C: symmetry-adapted BBGN projection

The third candidate is not a new guessed matrix. It is a constrained classification problem.

Seek a rank-six lattice (L), a decomposition (mathbb R^6=E_paralleloplus E_perp) with both dimensions three, and exact actions of:
- the three shared-axis reversals;
- hemispheric exchange (Lleftrightarrow R);
- the separately defined antipodal map;
- any intended Fano/Singer subgroup.

The decomposition must be invariant (or have explicitly stated covariance) under these actions. The physical projection must be injective on (L), and the internal projection must have dense image. A compact, regular window must then be chosen with the required symmetry. The resulting model set must be compared with Candidates A and B using the same observables.

This is the candidate that could become BBGN-specific. Until the lattice, representation and window are fixed, it remains a research specification, not a constructed BBGN model.

## 5. What the modulo-two map does and does not do

The reduction
[
ho_2:mathbb Z^6longrightarrow(mathbb Z_2)^6
]
is a surjective group homomorphism with kernel (2mathbb Z^6). It labels lattice points by six parity bits. It does **not** by itself transfer the cut-and-project geometry to Q6: infinitely many lattice points share each parity class, and the irrational projections and window selection are not determined by the residue class.

The correct data object is at least the lifted set
[
{(n,ho_2(n),pi_parallel(n),pi_perp(n)):ninmathbb Z^6, pi_perp(n)in W}.
]
Any finite Q6 model must specify whether it records parity classes represented in a finite patch, multiplicities, adjacency, or a quotient of a lifted graph/cell complex. These choices are mathematically different.

The 64 Q6 states therefore remain a finite binary state space; they are not yet proven to be the 64 vertices of a canonical finite cut-and-project patch. The proposed 64-to-60 null-axis reduction remains a separate operation and must be specified by its own subset/map.

## 6. Required comparison

| Criterion | A: pairwise golden | B: icosahedral 6D | C: BBGN-adapted |
|---|---|---|---|
| Preserves shared X,Y,Z labels visibly | Yes | Not in its standard coordinates; requires conjugacy/map | Required by design |
| Exact cut-and-project conditions | Yes, for regular compact window | Yes, for standard construction | To prove |
| Full icosahedral symmetry | No, not for the factorized product construction | Yes, by construction | Open requirement, if desired |
| Hemispheric exchange equivariance | Not automatic; induced action mixes p,w | Must compute in chosen basis | Required and tested |
| Direct Q6 identification | No | No | Open |
| 64-to-60 reduction | Not supplied | Not supplied | Must be separately defined |

Candidate A is a useful exact baseline and control. Candidate B is the appropriate standard for icosahedral symmetry. Candidate C is the only route to a genuinely BBGN-adapted construction, but it must be derived rather than fitted.

## 7. Geometric operations that must remain distinct

Do not identify any two of the following without an explicit proof:
1. hemispheric exchange;
2. reversal of one or more shared axes;
3. the antipodal map;
4. selection by the internal window;
5. modulo-two reduction;
6. deletion/quotient giving 64-to-60.

For each operation, record its action on lattice points, physical/internal projections, selected model-set points, Q6 labels, and oriented cells.

## 8. Next exact work packages

- **13B:** choose and define a regular window for Candidate A; compute its boundary convention, point acceptance rule and exchange action. In parallel, specify the standard icosahedral window for Candidate B with exact algebraic coordinates.
- **13C:** define the lifted parity-labelled model set and test what finite patches induce on the 64 Q6 labels; do not identify the result with Q6 until adjacency and multiplicities are addressed.
- **13D:** define the four separate operations (axis reversals, hemispheric exchange, antipodal map, null reduction) and test equivariance.
- **13E:** only after the symmetry groups are explicit, test Fano/Singer, bipyramid and polygonal decorations.
- **13F:** construct the induced cell complex and its dual before attempting any discrete Hodge operator.

## 9. Status ledger

| Statement | Status |
|---|---|
| Candidate A defines an orthogonal 3+3 decomposition | **PROVED** |
| Candidate A physical projection is injective on (mathbb Z^6) | **PROVED** |
| Candidate A internal projection is dense | **PROVED** |
| Candidate A gives a product-type 3D Fibonacci model set for a product regular window | **PROVED under the stated window hypotheses** |
| Candidate A is fully icosahedrally symmetric | **FALSE for the factorized axis-pair construction** |
| Hemispheric exchange acts by ( (p,w)mapsto(p,-w) ) in Candidate A | **FALSE**; exact matrix given above |
| Standard icosahedral 6D projection is automatically the BBGN projection | **NOT ESTABLISHED** |
| Modulo-two reduction alone derives Q6 cut-and-project geometry | **FALSE** |
| A BBGN-adapted symmetry-compatible cut-and-project scheme exists with the intended Q6 actions | **OPEN** |
| The 64-to-60 reduction is induced by the acceptance window | **NOT ESTABLISHED** |

## 10. Decision

Do not select the golden pairwise transform as the final BBGN geometry merely because it uses (	au). Retain it as the exact axis-paired control; compare it with the canonical icosahedral 6D scheme; derive a third scheme from the actual BBGN symmetry actions. No numerical certificate, Q6 equivalence, or physical interpretation is claimed in this dossier.

## 11. Literature basis checked for this comparison

1. **General cut-and-project/model-set definition.** A cut-and-project scheme requires a lattice in physical × internal space, injectivity of the physical projection on the lattice, density of the internal projection, and a compact window (regular when its boundary has measure zero). See *Tilings Encyclopedia*, “Cut and Project”: https://tilings.math.uni-bielefeld.de/glossary/cut-and-project/ ; and the formal definition in the *Cut-and-project sets* lecture notes: https://combgeo.org/wp-content/uploads/2020/12/CGD-III-Alexey-Garber.pdf (definition around p. 15). These are the criteria used in Candidate A.

2. **Six-dimensional icosahedral crystallography.** S. van Smaalen, J. L. de Boer and Y. Shen, “Six-dimensional structure model for the icosahedral quasicrystal Al6CuLi3,” *Physical Review B* **43** (1991), 929–937, DOI: https://doi.org/10.1103/PhysRevB.43.929. The paper describes icosahedral structures through a periodic 6D density and 3D physical sections, and discusses perpendicular-space shapes; importantly, it reports that a perpendicular-space shape can have lower internal symmetry than the icosahedral point group. This cautions against assuming every acceptance window inherits full icosahedral symmetry.

3. **Choice of 6D lattice and occupation domain.** “How to design an icosahedral quasicrystal through directional bonding,” *Nature* (2021), https://www.nature.com/articles/s41586-021-03700-2, describes ideal icosahedral models generated by cut-and-project, including projection of a 6D body-centred hypercubic lattice with a dodecahedral occupation domain. The later methods account also notes primitive, body-centred and face-centred hypercubic choices: https://pubs.acs.org/ancac3/article-split/19/14/13714/3754932/A-One-Component-Patchy-Particle-Icosahedral.

4. **Superspace/occupation-domain description in crystallography.** The review/article on i-YbCd5.7 describes the six-dimensional periodic structure with three-dimensional occupation domains in perpendicular space: https://pmc.ncbi.nlm.nih.gov/articles/PMC5744414/.

These references support the general scheme and the existence of standard 6D icosahedral constructions. They do **not** establish that the standard icosahedral embedding is equivalent to the BBGN paired-axis convention. That conjugacy, the exact projectors in the chosen lattice basis, and the window's transformation under the BBGN hemispheric exchange remain to be computed.

This dossier is a mathematical comparison and work specification, not a claim that all implementation tests or the BBGN identification have been completed.

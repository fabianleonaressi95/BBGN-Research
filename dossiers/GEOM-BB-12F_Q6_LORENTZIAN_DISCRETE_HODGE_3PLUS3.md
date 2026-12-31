# GEOM-BB-12F — Q6 Lorentzian discrete Hodge: 3+3 split, dual cells, and exact obligations

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Branch:** `geom/mobiusons-polariton-fluids-lorentzian-tetrads`  
**Status:** **FORMAL SETUP / OPEN IMPLEMENTATION**  
**Depends on:** GEOM-BB-12D, GEOM-BB-12E, issue #58.

## 1. Purpose and epistemic boundary

This dossier specifies the mathematically correct target for transferring a Lorentzian Hodge operator to the Q6 cubical setting. It does **not** claim that the transfer has already been constructed or certified.

The existing Q6 object used by the repository is the 3-skeleton of the 6-cube:
[
(f_0,f_1,f_2,f_3)=(64,192,240,160).
]
It contains 240 primal square 2-cells, but no primal 4-cells. Consequently, the existing 3-skeleton alone does not provide a codomain of 240 dual 4-cells. A dual cell complex, boundary treatment, and incidence pairing must be supplied before a discrete Hodge map can be defined.

## 2. Continuum sign check

Let (V) be an oriented six-dimensional real vector space with Lorentzian signature ((1,5)), using one timelike direction and five spacelike directions. For the Hodge operator on (k)-forms,
[
star^2ig|_{Lambda^k V^*}=(-1)^{k(6-k)+1}I.
]
At degree (k=2),
[
star:Lambda^2V^*longrightarrowLambda^4V^*,
qquad
star:Lambda^4V^*longrightarrowLambda^2V^*,
qquad
star_4star_2=-I_{Lambda^2}.
]
Thus the six-dimensional Lorentzian Hodge operator is **not** a (6\times6) matrix on a 3-vector channel, nor a square operator on (Lambda^2) alone: it exchanges degrees 2 and 4. The sign is (-1).

This is distinct from the physical four-dimensional Maxwell Hodge star, which maps 2-forms to 2-forms and satisfies (star_4^2=-I) for Lorentzian signature.

## 3. Explicit 3+3 splitting: a choice, not an invariant of Q6

Choose an ordered orthonormal coframe
[
(e^0,e^1,e^2,e^3,e^4,e^5)
]
with (e^0) timelike and (e^1,ldots,e^5) spacelike. This is a declared tetrad/coframe choice. The cubical Q6 data by themselves have six combinatorial axes but do not distinguish one of them as time.

For a channel-oriented 3+3 bookkeeping, one may further choose
[
L=\operatorname{span}(e^1,e^2,e^3),\qquad
R=\operatorname{span}(e^4,e^5,e^0),
]
or another explicitly stated partition. Such a split is additional structure; it must not be presented as canonical under the full hyperoctahedral symmetry (B_6). The Lorentzian metric and orientation reduce the allowed symmetry to the subgroup preserving the chosen time axis, metric, and orientation.

The induced decomposition of 2-forms is
[
\Lambda^2V^*=
\Lambda^2L^*\oplus(L^*\wedge R^*)\oplus\Lambda^2R^*,
]
with dimensions (3+9+3=15). This is not a six-dimensional real 3+3 representation. In particular, the physical electromagnetic (3+3) split belongs to (Lambda^2(\mathbb R^{1,3})^*), of dimension six, and requires a separate four-dimensional subspace/tetrad.

## 4. Required discrete duality data

Let (K) be a finite, oriented, six-dimensional cell complex with a specified dual cell complex (K^*), and assume a genuine primal/dual cell correspondence. A discrete degree-two Hodge map has type
[
H_2:C^2(K;\mathbb R)\longrightarrow C^4(K^*;\mathbb R).
]
The reverse-degree map has type
[
H_4:C^4(K^*;\mathbb R)\longrightarrow C^2(K;\mathbb R).
]
For a Lorentzian metric and compatible orientations, the target identity is
[
H_4H_2=-I_{C^2(K)}.
]
If both spaces have dimension 240, the matrices are (240\times240), but their equality of dimensions is a consequence of the chosen dual cell correspondence, not of the existing Q6 3-skeleton alone.

A metric-dependent discrete Hodge generally includes primal/dual cell measures (or a circumcentric/barycentric dual prescription), orientation signs, and Lorentzian causal/signature weights. A bare permutation or an arbitrary (240\times240) matrix is not a geometric Hodge operator.

## 5. What the current Q6 complex does and does not provide

The repository's Q6 3-skeleton supplies the primal coboundaries
[
D_0:C^0\to C^1,quad D_1:C^1\to C^2,quad D_2:C^2\to C^3
]
with dimensions (192\times64), (240\times192), and (160\times240), respectively. These are incidence/coboundary operators. They do not by themselves define a six-dimensional dual complex or a degree-two Hodge map.

The 60 ordinary primal 4-faces of the single 6-cube are not the 240 dual 4-cells required to pair with its 240 square 2-cells. Confusing these counts would be a category error. A proposed doubling, boundary completion, or other closed-manifold construction must be specified at the level of cells, orientations, and incidence matrices before any Hodge matrix is computed.

## 6. Exact obligations for a future certificate

A complete implementation must provide, in order:

1. **Geometric input:** the finite oriented 6D primal complex, its dual complex, boundary conditions or closed completion, and the primal/dual correspondence.
2. **Metric input:** an explicit Lorentzian metric, orientation, and a declared timelike axis; document the symmetry subgroup preserved by these choices.
3. **Discrete Hodge:** construct (H_2) and (H_4) from cell measures and orientation/causal signs, not by fitting the desired identity.
4. **Type and dimension checks:** verify that (H_2) and (H_4) have the declared domains/codomains and that both dimensions are 240 if that is the chosen model.
5. **Exact involution check:** over rational or exact algebraic coefficients where possible, verify (H_4H_2=-I_{240}). Also report the reverse composition on the dual 4-cochains.
6. **Compatibility checks:** state and test the discrete Stokes/duality identities linking primal coboundaries to dual boundary operators. Do not infer Maxwell's (d\star F=0) from (dF=0).
7. **BBGN coupling:** only after the geometric Hodge is fixed, define how the BBGN coframe/torsion modifies the metric or constitutive operator. Keep the unmodified Hodge certificate separate from any torsion-deformed operator.

## 7. Literature basis and implementation conventions

The standard discrete-exterior-calculus construction distinguishes primal cochains from dual cochains and uses a metric-dependent primal-to-dual Hodge map. The Lorentzian case requires causal/signature information; the Euclidean circumcentric formula cannot simply be copied with all-positive weights. Relevant starting references include:

- M. Desbrun, A. N. Hirani, M. Leok, J. E. Marsden, *Discrete Exterior Calculus* (2003), including the Lorentzian prismal-complex discussion and causal factor.
- The DEC literature on circumcentric duals and primal-to-dual discrete Hodge stars (including the IOP discrete-exterior-calculus treatment and the DGtal DEC overview).

Bibliographic metadata and precise page/equation extraction should be completed in the central literature register before publication. This dossier records the mathematical requirements, not a claim that those sources have been exhaustively audited.

## 8. Status ledger

| Claim | Status | Reason |
|---|---|---|
| Continuum Lorentzian 6D identity \(\star_4\star_2=-I\) | **PROVED (standard sign formula)** | (k=2,n=6,q=1) gives exponent (9). |
| Q6 3-skeleton has 64, 192, 240, 160 cells in degrees 0–3 | **EXACT DATA IN REPOSITORY** | Existing Q6 enumeration. |
| Existing Q6 3-skeleton alone defines (C^4(K^*)) with 240 dual cells | **NOT ESTABLISHED** | No dual cell complex supplied by these data. |
| A canonical timelike axis is selected by Q6 | **OPEN / NOT ASSUMED** | The six combinatorial axes are symmetric absent extra structure. |
| A geometrically derived (H_2,H_4) pair with (H_4H_2=-I_{240}) exists for the chosen Q6 completion | **OPEN** | Requires construction and exact tests. |
| BBGN torsion-deformed Lorentzian Hodge is geometrically canonical | **OPEN** | Must follow, not precede, the metric/dual construction. |

## 9. Decision

GEOM-BB-12F is a specification and a guard against false identification. It deliberately does not report a PASS, numerical spectrum, or exact certificate for a discrete Lorentzian Hodge operator. The next valid milestone is a fully specified closed/relative six-dimensional primal-dual cell model; only then can code and exact tests certify the 240-dimensional maps.

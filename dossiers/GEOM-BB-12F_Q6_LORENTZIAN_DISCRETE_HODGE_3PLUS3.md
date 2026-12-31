# GEOM-BB-12F — Q6: three common axes, two hemispheric visions, and Lorentzian discrete Hodge

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Branch:** `geom/mobiusons-polariton-fluids-lorentzian-tetrads`  
**Status:** **GEOMETRIC MODEL CORRECTED / DISCRETE HODGE IMPLEMENTATION OPEN**  
**Depends on:** GEOM-BB-12D, GEOM-BB-12E, issue #58.

## 1. Geometric starting point: three axes seen from two hemispheres

The Q6 construction is not six unrelated spatial directions to be partitioned arbitrarily into two triples. It is built from **three common geometric axes, each represented in two hemispheric visions/channels**:

- (X): Est–Ovest;
- (Y): Nord–Sud;
- (Z): Zenit–Nadir;
- (L) and (R): the two hemispheric visions (left/right), each carrying its representation of the same three axes.

Accordingly, the six binary coordinates are ordered as
[
q=(x_L,y_L,z_Lmid x_R,y_R,z_R)in(mathbb Z_2)^6,
]
and the 64 Q6 states are the paired states of the two three-axis visions. The two triples are not two independently invented sets of axes: they are the left/right representations of one shared tri-axial geometry.

This is the geometric meaning of the (3+3) organization. It is **not** a declaration that one of six coordinates is time and the other five are space. Nor does it license an arbitrary choice such as (L=\{e^1,e^2,e^3\}), (R=\{e^4,e^5,e^0\}).

The common axes, their orientation conventions, and the map relating the two hemispheric visions must be explicit in every subsequent construction. The hemispheric exchange (L\leftrightarrow R), axis reversals, and any antipodal identification are distinct operations and must not be conflated.

## 2. Q6 combinatorics and the null-axis issue

The binary state space is
[
Q_6=T\times T=(\mathbb Z_2)^3\times(\mathbb Z_2)^3,
]
with 64 states. The three coordinates in each factor encode the same three axis labels as seen in the corresponding hemisphere.

The previously used geometric picture also distinguishes the two hemispheric channels from a **removed null-axis state/direction** (the 64-to-60 construction). That deletion must be represented by its actual declared subset and incidence effect; it must not be silently interpreted as deleting a time coordinate or as a generic boundary condition. The 64-state cubical complex and any 60-state reduced object must be kept separate until an explicit chain map or quotient is supplied.

The current cubical 3-skeleton has cell counts
[
(f_0,f_1,f_2,f_3)=(64,192,240,160).
]
It contains 240 primal square 2-cells, but no primal 4-cells. Thus it does not, by itself, provide a 240-dimensional dual 4-cell cochain space.

## 3. What Lorentzian structure is actually being requested

The Lorentzian metric must be introduced on the **shared geometric three-axis structure together with the hemispheric relation**, not by choosing one of the six binary coordinates as an arbitrary time bit.

A physical Maxwell (3+3) decomposition in four dimensions is the split of the six-dimensional real space of bivectors into electric and magnetic three-vectors relative to a chosen observer/timelike direction:
[
\Lambda^2(\mathbb R^{1,3})^*\cong\mathbb R^3_E\oplus\mathbb R^3_B.
]
This six-component bivector space is not identical, without a specified representation map, to the six binary Q6 coordinates ((x_L,y_L,z_L\mid x_R,y_R,z_R)). The model must state how the two hemispheric visions encode or represent the electric/magnetic or chiral channels, if that is the intended physical identification. It must not assume the identification.

For an oriented Lorentzian four-dimensional spacetime, the Maxwell Hodge star maps 2-forms to 2-forms and obeys
[
\star_4^2=-I_{\Lambda^2}.
]
In six-dimensional Lorentzian geometry, by contrast,
[
\star_6:\Lambda^2\to\Lambda^4,\qquad
\star_6:\Lambda^4\to\Lambda^2,qquad
\star_6^{(4)}\star_6^{(2)}=-I
]
for signature with one timelike direction. The two constructions are not interchangeable.

## 4. Correct Q6 dual-Hodge typing

For a six-dimensional oriented primal cell complex (K) and a specified dual complex (K^*), the degree-two discrete Hodge map has type
[
H_2:C^2(K;\mathbb R)\longrightarrow C^4(K^*;\mathbb R),
]
and its reverse-degree partner has type
[
H_4:C^4(K^*;\mathbb R)\longrightarrow C^2(K;\mathbb R).
]
The Lorentzian target identity is
[
H_4H_2=-I_{C^2(K)}.
]
A 240-by-240 realization is possible only after the 240 primal squares have been paired with 240 actual dual 4-cells in a geometrically defined dual complex. Equal matrix dimensions alone do not make a map a Hodge star.

The existing Q6 3-skeleton supplies
[
D_0:C^0\to C^1,quad D_1:C^1\to C^2,quad D_2:C^2\to C^3
]
with dimensions (192\times64), (240\times192), and (160\times240). These are primal incidence/coboundary maps. They do not define (C^4(K^*)), its dual boundary maps, or the metric-dependent Hodge pairing.

The 60 ordinary primal 4-faces of one 6-cube are not the 240 dual 4-cells needed to pair with the 240 square 2-cells. A closed/relative completion or other dual construction must be specified cell by cell, with orientations and boundary treatment.

## 5. Hemispheric exchange and antipodal structure

The model must retain separate maps for:

1. **Axis reversal:** reversal of one of the shared (X,Y,Z) directions, with its induced action in both hemispheres.
2. **Hemispheric exchange:** (L\leftrightarrow R), swapping the two visions while preserving the common axis labels.
3. **Antipodal map:** the explicitly defined transformation taking a state to its antipode; it is not automatically identical to hemispheric exchange.
4. **Null-axis removal/reduction:** the separately specified 64-to-60 operation, with its own induced chain/cochain maps.

Before building the Hodge operator, the implementation must record the action of these maps on vertices, oriented edges, square faces, and the proposed dual cells. It must test whether the chosen metric, orientation, and dualization are equivariant under each map or only under a subgroup. No full (B_6)-equivariance should be claimed after extra geometric structure has been chosen unless verified.

## 6. Exact obligations for a future certificate

A complete implementation must provide, in order:

1. **Shared tri-axial geometry:** explicit oriented (X,Y,Z) axes and the two hemispheric coordinate charts/visions ((X_L,Y_L,Z_L)) and ((X_R,Y_R,Z_R)).
2. **Inter-hemisphere maps:** exact definitions of hemispheric exchange, antipodal action, axis reversals, and the removed-null-axis reduction; include induced signed actions on cells.
3. **Spacetime/metric data:** specify whether the target is (a) the physical four-dimensional Maxwell Hodge on a 3+3 bivector space, or (b) a six-dimensional Lorentzian Hodge exchanging degrees 2 and 4. State the metric, orientation, and observer/timelike direction in the shared geometry. Do not select one of the six Q6 bits as time by fiat.
4. **Dual complex:** construct the oriented dual cells and boundary prescription, with a genuine pairing between the 240 primal squares and 240 dual 4-cells if that is the chosen model.
5. **Discrete Hodge:** derive (H_2,H_4) from cell measures, metric, orientations, and Lorentzian causal/signature factors. No fitted matrix or arbitrary identification.
6. **Exact checks:** verify dimensions, incidence/duality identities, and (H_4H_2=-I_{240}) over exact coefficients; also test the reverse composition on dual 4-cochains.
7. **BBGN coupling:** only after the geometric Hodge is fixed, introduce the BBGN coframe/torsion modification and test its covariance under the two-hemisphere and antipodal actions.

## 7. Literature basis

Discrete exterior calculus distinguishes primal cochains from dual cochains and defines a metric-dependent primal-to-dual Hodge map. In Lorentzian settings, causal/signature information must be included; a Euclidean circumcentric formula cannot simply be reused with all-positive weights.

Starting references for the literature audit:

- M. Desbrun, A. N. Hirani, M. Leok, J. E. Marsden, *Discrete Exterior Calculus* (2003), including the Lorentzian prismal-complex discussion and causal factor.
- DEC literature on circumcentric duals and primal-to-dual discrete Hodge stars, including the IOP discrete-exterior-calculus treatment and the DGtal DEC overview.

The exact bibliographic metadata, page references, and equation-level comparison remain to be completed in the central literature register. This dossier records the mathematical requirements, not an exhaustive literature review.

## 8. Status ledger

| Claim | Status | Reason |
|---|---|---|
| Q6 has two three-coordinate hemispheric visions over the shared (X,Y,Z) axes | **GEOMETRIC MODEL / ESTABLISHED PROJECT CONVENTION** | Coordinates are ordered ((x_L,y_L,z_L\mid x_R,y_R,z_R)). |
| The two triples are six unrelated axes, or one arbitrary triple contains time | **REJECTED** | This loses the common-axis/two-vision construction. |
| Continuum 6D Lorentzian identity \(\star_6^{(4)}\star_6^{(2)}=-I\) | **PROVED (standard sign formula)** | (k=2,n=6,q=1) gives exponent (9). |
| Continuum 4D Lorentzian Maxwell identity \(\star_4^2=-I\) on 2-forms | **PROVED (standard sign formula)** | Four-dimensional Lorentzian 2-form Hodge star. |
| Existing Q6 3-skeleton has 64, 192, 240, 160 primal cells in degrees 0–3 | **EXACT DATA IN REPOSITORY** | Existing cubical enumeration. |
| Existing Q6 3-skeleton alone defines 240 dual 4-cells | **NOT ESTABLISHED** | No dual cell complex is supplied by the primal 3-skeleton. |
| The 64-to-60 null-axis reduction is identical to a time-coordinate deletion | **REJECTED / NOT ASSUMED** | It is a distinct geometric reduction requiring its own map. |
| A geometrically derived dual Hodge pair with (H_4H_2=-I_{240}) exists for the intended hemispheric Q6 completion | **OPEN** | Requires explicit dual cells, metric, orientation, and exact tests. |
| BBGN torsion-deformed Hodge is canonical and equivariant under all hemispheric/antipodal maps | **OPEN** | Must be derived and tested after the base Hodge construction. |

## 9. Decision

This corrected dossier restores the intended geometric starting point: **three common axes, two hemispheric visions, and their explicitly distinguished exchange/antipodal operations**. The earlier arbitrary 3+3 assignment and arbitrary time-bit interpretation are withdrawn.

The next valid milestone is not to guess a Hodge matrix. It is to formalize the hemispheric charts and their exact maps on the Q6 cell structure, then choose and construct the appropriate four- or six-dimensional Lorentzian duality model. Until those steps are implemented and tested, the discrete Hodge identity remains **OPEN**; no computational PASS is claimed.

# PART XVII-E — The B7 fundamental class bounds in the full halved-Q6 clique complex

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Branch:** `research/master-q6-majorana-psu-mobius-integration`  
**Status:** `EXACT_CERTIFICATE` for the displayed integral chain identity; no claim of homology injection.

## Result

The Part XVII-C/D map sends the nine vertices of the heptagonal bipyramid (B_7) to nine distinct even-parity vertices of (Q_6), preserving its 21 edges and 14 triangular faces. Thus it gives an injective simplicial/chain inclusion into the selected image subcomplex of the halved-cube clique complex.

However, the fundamental 2-cycle of (B_7) is **null-homologous in the full clique complex** of the halved (Q_6) graph. This is stronger and more informative than leaving the survival question open: the inclusion is injective on the displayed chain groups, but it does not induce an injection on (H_2).

## Exact filling chain

Use integer labels for six-bit binary states. The nine image vertices are
[
A=0,quad B=48,quad
(E_0,ldots,E_6)=(40,36,34,18,17,20,24).
]
The following integral 3-chain is supported on seven tetrahedra:
[
egin{aligned}
T={}&[0,17,18,48]-[0,17,20,48]\
&+[0,18,34,48]-[0,20,24,48]\
&-[0,24,40,48]+[0,34,36,48]\
&+[0,36,40,48].
end{aligned}
]
Every listed tetrahedron is a 4-clique in the halved (Q_6) graph: all its vertices have even parity and every pair has Hamming distance two.

Let (z) be the oriented fundamental 2-cycle of the bipyramid, mapped by the Part XVII-C/D vertex map. With the convention that the apex-(A) cone is oriented by ((A,E_i,E_{i+1})) and the apex-(B) cone oppositely by ((B,E_{i+1},E_i)), the certificate checks the integral identity
[
oxed{partial_3 T=z.}
]
Consequently ([z]=0) in (H_2(mathrm{Cl}(H(Q_6^{\mathrm{even}}));\mathbb Z)).

## Reproducible certificate

`certificates/PART_XVII_E_B7_FUNDAMENTAL_CYCLE_FILLING_AUDIT.py` uses only the Python standard library. It:
1. constructs the mapped B7 fundamental cycle with orientation signs;
2. checks that each of the seven tetrahedra is a 4-clique in the halved cube;
3. computes the simplicial boundary of the 3-chain over (mathbb Z);
4. compares every triangle coefficient with the mapped B7 cycle.

The assertion is coefficient-by-coefficient, not a floating-point rank test.

## Interpretation and boundaries

- **EXACT_CERTIFICATE:** the explicit B7 2-cycle bounds in the full halved-Q6 clique complex, provided the audit passes.
- **Still exact:** the nine-vertex map remains injective and preserves the B7 simplices in the selected image subcomplex.
- **Not implied:** this does not invalidate the chain-level embedding. It shows that the ambient complex has additional 3-simplices that kill the source fundamental class.
- **Not proved:** no general statement about all B7 embeddings, other carriers, other coefficient rings, or a Singer-equivariant construction follows.
- **RESOLVED IN PART XVII-F:** the seven tetrahedra form the join 3-ball `[0,48]*C7`; the B7 cycle is its boundary and represents the image of the relative fundamental class in `H_3(B,∂B;Z)`. See `geometry/master_integration/PART_XVII_F_RELATIVE_B7_BALL_CARRIER.md`.
- **OPEN:** Singer-equivariance, compatibility with the Fano incidence model as a morphism, and any physical transport interpretation.

## Consequence for Part XVII-D

The previous statement “whether the image fundamental class remains nonzero in the full halved-Q6 clique complex is OPEN” is superseded by this explicit filling. The correct conclusion is: the class is zero in ambient (H_2), with a seven-tetrahedron integral witness.


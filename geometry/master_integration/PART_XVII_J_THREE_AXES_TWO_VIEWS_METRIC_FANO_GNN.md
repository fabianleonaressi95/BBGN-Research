# PART XVII-J — Three Cartesian axes, two channel views, Q6 metric and Fano incidence

**Status:** `EXACT_CERTIFICATE` for the finite metric/incidence counts and the stated symmetry tests. The proposed hybrid neural architecture is a mathematically specified design, not a trained or benchmarked model. The geometric interpretation beyond the finite carrier remains conditional/open.

## 1. Fixed state space and coordinate convention

Write
[
Q_6=V\oplus V^*,\qquad V=\mathbb F_2^3,\quad V^*=\operatorname{Hom}(V,\mathbb F_2).
]
A state is
[
q=(v,\varphi)=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z),
]
where the left channel is the vector view and the right channel is the covector view. The three paired coordinate directions are named (X,Y,Z). The six one-bit directions are (L_X,L_Y,L_Z,R_X,R_Y,R_Z).

This is a finite two-channel coordinate model. Calling the channels two *hemispheric views* is an interpretation of the left/right organization; it is not, by itself, a claim that the state space is a pair of physical hemispheres or two geometric spheres.

The canonical pairing is
[
\langle\varphi,v\rangle=\varphi(v)
= l_Xr_X+l_Yr_Y+l_Zr_Z\pmod2.
]

## 1a. Exact adapter to the existing Q6 neural-network encoding

The existing `neural_network/q6_geometry.py` stores bits in interleaved order
[
(x_L,x_R,y_L,y_R,z_L,z_R).
]
The present (V\oplus V^*) convention is channel-major:
[
(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z).
]
The coordinate permutation
[
\pi(x_L,x_R,y_L,y_R,z_L,z_R)
=(x_L,y_L,z_L\mid x_R,y_R,z_R)
]
is an exact bijection and a Hamming isometry. It also intertwines the existing binocular exchange with the basis-dependent channel swap (\tau), and it carries the existing antipode to six-bit complement.

The adapter is implemented in `neural_network/q6_fano_bridge.py`. Its standard-library audit verifies all 64 round trips, all 192 cube edges, the (1+7+7+21+28) Fano sector partition, the Singer pairing action, and the explicit failure of Singer to preserve Hamming adjacency.

This is the discrete coordinate bridge to the existing anisotropic Q6 prototype. It does **not** certify the golden-coordinate projection in `q6_geometry.py` as a canonical cut-and-project construction or define an acceptance window.

## 2. Metric layer: the six-axis cube

The standard metric is Hamming distance
[
d_H(q,q')=\sum_{a\in\{X,Y,Z\}}|l_a-l'_a|
+\sum_{a\in\{X,Y,Z\}}|r_a-r'_a|.
]
Its unit graph has 64 vertices and 192 edges. The edge set splits into six direction classes, each containing 32 edges:
[
E=E_{L_X}\sqcup E_{L_Y}\sqcup E_{L_Z}
\sqcup E_{R_X}\sqcup E_{R_Y}\sqcup E_{R_Z}.
]
Thus the six coordinate directions are not an informal picture: they are six explicitly typed perfect matchings of the 6-cube.

The antipodal involution is
[
a(q)=q\oplus(1,1,1\mid1,1,1).
]
It has 32 two-element orbits and commutes with channel exchange.

The channel-exchange map
[
\tau(v,\varphi)=(\varphi,v)
]
is an isometry of the Hamming cube and an involution. In the fixed coordinate identification (V\cong V^*), it has eight fixed states. Its interpretation as a literal left/right or hemispheric exchange is **basis-dependent**: (V) and (V^*) are intrinsically different modules.

## 3. Fano layer: incidence is not Hamming adjacency

For nonzero (v\in V) and nonzero (\varphi\in V^*), define
[
N_{v,\varphi}=1\iff\varphi(v)=0.
]
This is the Fano point-line incidence matrix, with seven rows and seven columns. The exact identities are
[
N\mathbf1=3\mathbf1,\qquad N^T\mathbf1=3\mathbf1,
\qquad NN^T=N^TN=2I+J,\qquad\lvert\det N\rvert=24.
]
Consequently the 49 mixed states split into 21 incident flags and 28 nonincident pairs:
[
64=1+7+7+21+28.
]
The 14 pure states (seven point-only and seven covector-only) form the two vertex classes of the Heawood incidence graph, with 21 incidence edges.

The Heawood adjacency matrix is
[
A_F=\begin{pmatrix}0&N\\N^T&0\end{pmatrix}.
]
Since (NN^T=2I+J), its exact spectrum is (+3,-3) (multiplicity one each) and (+\sqrt2,-\sqrt2) (multiplicity six each). This gives a natural Fano message-passing operator without pretending that Heawood edges are edges of the cube.

## 4. The symmetry split — the key compatibility result

There are two different symmetry requirements.

**Metric symmetries.** The cube metric is preserved by Hamming isometries. In particular, simultaneous permutations of the three named axes preserve both Hamming distance and the coordinate pairing. The six edge types transform by the corresponding axis permutation.

**Fano symmetries.** The full contragredient action
[
(v,\varphi)\longmapsto(gv,g^{-T}\varphi),
\qquad g\in GL(3,2),
]
preserves the pairing and hence Fano incidence.

These two structures do not have the same full symmetry group. For the explicit Singer generator
[
S=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},
]
the cube edge (000000\!-!000100) is sent to (000000\!-!000011), whose Hamming length is two. Therefore Singer preserves Fano incidence but is **not** an automorphism of the standard Q6 Hamming graph.

The channel exchange (\tau) is also not (GL(3,2))-equivariant in general under the fixed basis identification (V\cong V^*). It is a useful metric/view symmetry, but it must not be silently promoted to a canonical symmetry of the vector-dual representation.

**Exact conclusion:** the natural common symmetry visible to both the named-axis metric and the Fano pairing includes the simultaneous axis-permutation subgroup (S_3). The full Singer/GL(3,2) symmetry belongs to the incidence layer, not to the standard six-axis Hamming metric. Any architecture claiming both full cube-locality and full Singer equivariance needs an additional intertwiner or a changed metric/carrier; neither is supplied here.

## 5. A defensible hybrid geometric neural network

Use three typed computational components rather than one falsely unified adjacency:

1. **Q6 metric encoder (64 states).** Six direction-specific adjacency operators (A_{L_X},A_{L_Y},A_{L_Z},A_{R_X},A_{R_Y},A_{R_Z}). A layer can be written
   [
   h_q^{t+1}=\sigma\!\left(W_0h_q^t+
   \sum_{c}W_c\sum_{q':(q,q')\in E_c}h_{q'}^t\right).
   ]
   Tie the three axis weights within each channel to obtain simultaneous (S_3) covariance. Tie left/right weights only if the intended model also imposes the basis-dependent channel-exchange symmetry.

2. **Fano incidence encoder (14 pure states).** Use (A_F), or the two typed messages (Nh_{V^*}) and (N^Th_V). This module is naturally compatible with the contragredient (GL(3,2)) action when its node features transform with the corresponding point and covector permutation representations.

3. **Mixed-state relation encoder (49 states).** Keep incident and nonincident pairs as distinct relation types, using the invariant bit (\varphi(v)\in\{0,1\}). The two classes have sizes 21 and 28 and are preserved by the contragredient action.

The modules may be fused by typed cross-attention or invariant pooling, but the symmetry contract must be stated. A hybrid that retains the standard Hamming metric is guaranteed only the common subgroup for which both branches and the fusion map are equivariant (at least the simultaneous coordinate-permutation subgroup under the stated tying). Full (GL(3,2))-equivariance of the entire metric network is **OPEN**, not implied by the Fano branch alone.

This architecture is a concrete implementation target for the Q6 anisotropic geometric neural network. It is not yet a performance claim: held-out patch generalization, leakage-controlled splits, ablations against isotropic/GNN/sheaf baselines, and parameter-matched comparisons still have to be run.

## 6. What this does not solve

- It does not derive a continuous Euclidean metric or a physical celestial sphere from the 64 states.
- It does not prove a B7-to-Q6 simplicial or chain map compatible with Fano incidence.
- It does not solve the (64\to60) reduction. No four states are removed here; in particular, the zero state is not reinterpreted as a point at infinity.
- It does not construct a Singer-invariant subcomplex of the standard halved-Q6 Hamming clique complex.
- It does not establish a unified Majorana/PSU/Möbius/Cartan transport law or a physical neural model.

## 7. Exact audit and epistemic registry

Audit: `certificates/PART_XVII_J_METRIC_FANO_THREE_AXIS_AUDIT.py`.

The standard-library audit checks:
- 64 states, 192 Hamming edges, and six direction classes of 32;
- channel exchange and antipodal involutions, including their commutation;
- the 7-by-7 incidence matrix, row/column degree 3, (NN^T=2I+J), and absolute determinant 24;
- the 21/28 mixed-state split;
- all six simultaneous axis permutations;
- exact Singer preservation of the pairing and an explicit failure of Hamming-edge preservation;
- failure of general (GL(3,2))-equivariance of the basis-dependent channel swap.

**EXACT_CERTIFICATE:** all finite identities and counterexamples checked by the audit.

**PROVED:** the displayed algebraic consequences of (NN^T=2I+J), including the stated Heawood spectrum.

**CONDITIONAL:** interpreting the two channels as hemispheric views and the axis labels as physical Cartesian directions.

**OPEN:** a single larger symmetry group preserving both the chosen Hamming metric and full Fano/Singer incidence; a canonical metric realization; B7 compatibility; the 64-to-60 quotient; and trained-network performance.

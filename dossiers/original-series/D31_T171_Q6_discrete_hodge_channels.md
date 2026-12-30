# D31 — T171 barycentric response as a Q6 exact field with cancelling L/R curl

**Date:** 2026-12-30  
**Status:** exact finite Q6 certificate; Hodge projection consequences PROVED for the standard Euclidean cochain inner product. This is a new, explicit bridge from T171 to the cubical coboundary d0. It is not a Singer chain symmetry and not a covariant-gauge construction.

## 1. The finite landmark model

Identify the 64 vertices of the standard cubical six-cube with

    x=(x0,x1,x2 | x3,x4,x5) in {0,1}^6.

The left and right coordinate directions are L={0,1,2}, R={3,4,5}. Use the vertex itself as its landmark v_x=x in R^6. Choose positive baseline weights and an affine tilt

    a_x=1+x3,    phi_x=x0.

At tau=0, the partition function is Z=96, the mean potential is 1/2, and

    p_x=(1+x3)/96,    p_dot_x=p_x(x0-1/2).

This is exactly the normalized-weight derivative in T171. The barycentre response is

    c_dot = sum_x p_dot_x v_x = (1/4,0,0,0,0,0) = Sigma e0.

All entries are rational; no numerical approximation is involved.

## 2. The discrete-gradient intertwiner

Orient every cubical edge from x to x+e_i when x_i=0. Define

    F=d0 p_dot,    F(x,i)=p_dot_(x+e_i)-p_dot_x.

Thus the T171 probability tangent is a 0-cochain and its spatial response is its canonical cubical coboundary. This identifies the landmark probability response with the input to d0; it does not identify the Euclidean vector c_dot itself with an edge cochain.

Let P_L,P_R be the coordinate-direction projections on edge cochains, and put F_L=P_L F, F_R=P_R F, F=F_L+F_R. These are directional projections, not independent subcomplexes. The 2-cells include mixed L/R squares.

## 3. Exact theorem: global exactness and opposite directional curls

**Theorem.** For any finite vertex probability family p_x(tau) and scalar tilt phi_x, define

    p_dot_x=p_x(phi_x-E_p phi),    F=d0 p_dot.

For any partition of the coordinate directions into L and R, let F_L=P_L F and F_R=P_R F. Then:

1. F is exact and d1 F=0.
2. On every square, d1 F_L=-d1 F_R.
3. Under the standard Euclidean inner product on cochains, the Hodge coexact projections satisfy

       Pi_coex F_L = - Pi_coex F_R.

4. If d1 F_L is nonzero on at least one face, both directional fields have nonzero coexact components, although their sum has zero coexact component.

**Proof.** By construction F=d0 p_dot, hence d1 F=d1 d0 p_dot=0. Since P_L+P_R=I on edge coordinates, F_L+F_R=F, so linearity gives d1 F_L+d1 F_R=0. In the finite-dimensional Hodge decomposition

    C1 = im d0  orthogonal-sum  im d1^T  orthogonal-sum  H1,

the three summands are orthogonal. The coexact orthogonal projector annihilates F in im d0. Applying it to F_L+F_R=F proves the opposite-projection identity. If d1 F_L is nonzero, F_L is not closed, whereas its exact and harmonic components are closed; therefore its coexact component is nonzero. The same holds for F_R. QED.

This theorem does not require either directional edge family to be a subcomplex. In fact, the mixed faces are precisely where the two directional curls cancel.

## 4. Exact Q6 witness

For the concrete weights and tilt in section 1, the audit uses all 64 vertices, 192 edges and 240 squares. The only nonzero directional curls occur on the 16 mixed squares with coordinate directions (0,3):

    (d1 F_L)(x;0,3) = -1/96,    (d1 F_R)(x;0,3) = +1/96.

Every other directional square curl vanishes in this witness. Hence d1 F_L=-d1 F_R is nonzero, while d1(F_L+F_R)=0. The left and right directional fields therefore each carry a nonzero coexact Hodge component, equal and opposite; the complete T171-induced field is purely exact.

## 5. Interpretation and limits

This gives a precise mathematical meaning to gradient–rotor separation in the two sectors:
- the full probability-response field is a discrete gradient;
- its left- and right-directional restrictions need not be closed separately;
- mixed L/R squares carry opposite sector curls;
- the total curl and total coexact component cancel.

It does not say that the left and right edge families are separate cochain complexes, nor that the two sector curls are independent physical fields. It is an exact coupling identity.

The construction uses the standard scalar coboundary d0. A covariant-gauge version would require an explicitly specified bundle, edge transports U_xy, and covariant differential D_A; that extension remains OPEN. Singer equivariance on standard cubical Q6 also remains OPEN because the T253 Singer matrix does not preserve Hamming weight and is not a cubical graph automorphism.

## 6. Reproduction

    python scripts/audits/q6_t171_discrete_hodge_channels.py
    python -m pytest -q tests/test_q6_t171_discrete_hodge_channels.py

The audit uses only Python's standard library and fractions.Fraction.

## 7. Epistemic status

| Claim | Status |
|---|---|
| T171 probability tangent and barycentre covariance identity in this 64-landmark model | EXACT_CERTIFICATE |
| Intertwiner F=d0 p_dot | PROVED by definition of the discrete response field |
| Global closure d1 F=0 | PROVED / EXACT_CERTIFICATE |
| Opposite L/R square curls | PROVED generally; exact 16-face witness |
| Opposite Hodge coexact projections | PROVED by orthogonal Hodge decomposition |
| Nonzero coexact component in each directional field in the witness | PROVED from the nonzero mixed curls |
| Identification with covariant gauge gradient D_A Psi | OPEN |
| Singer-equivariant Hodge intertwining on standard cubical Q6 | OPEN |
| Physical interpretation as binocular transport or BBGN torsion | OPEN |

## 8. Provenance

This dossier extends, without replacing, T171, T173, T253 and D30. It is a new bridge theorem on the standard Q6 two-skeleton, not a claim that the earlier T171 or T173 results already contained this particular coupling.
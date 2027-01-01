# Algebraic anisotropy on the Csaszar torus: Adiprasito–Hou–Kiyohara–Koizumi–Stephenson framework

**Purpose.** Determine exactly which anisotropy theorem from the face-ring literature applies to the seven-vertex torus triangulation used as the primal map dual to Heawood, and define a reproducible first audit. This dossier separates a theorem application from computations not yet performed.

## 1. The combinatorial complex

Let K have vertices Z/7Z and oriented facets
\[
A_i=(i,i+1,i+3),\qquad B_i=(i,i+3,i+2),\quad i\pmod 7.
\]
The underlying simplicial complex is the seven-vertex Csaszar triangulation of the torus. Its f-vector is
\[
(f_0,f_1,f_2)=(7,21,14),\qquad \chi(K)=7-21+14=0.
\]
Every vertex link is a six-cycle C_6. Every edge link is S^0. Thus K is a closed orientable simplicial 2-manifold, hence a homology manifold over every field.

## 2. The relevant literature and exact theorem

Karim Adiprasito, Kaiying Hou, Daishi Kiyohara, Daniel Koizumi and Monroe Stephenson, *p-Anisotropy on the Moment Curve for Homology Manifolds and Cycles*, Combinatorica 45 (2025), article 65, DOI 10.1007/s00493-025-00192-w; arXiv:2502.05681.

Their Theorem 1.1 states: for a simplicial cycle of dimension d-1 over a field of characteristic p satisfying the stated link-homology condition, there is an Artinian reduction whose Gorensteinification is p^m-anisotropic in degrees k <= d/(pm), and the linear system of parameters can be chosen from a realization on the moment curve. Remark 1.2 explicitly says the condition is satisfied for homology manifolds, since links have the homology of spheres.

For K, d=3. In particular, for p=2 and m=1, every nonzero class u in degree k=1 of the associated Gorensteinification satisfies
\[
u^2\ne0.
\]
This is a theorem-level consequence, subject to using the theorem's precise definitions of Artinian reduction and Gorensteinification. It is **not** a claim that an arbitrary quadratic form on the seven vertices is anisotropic, nor that the ordinary face ring before reduction has this property.

The theorem is stronger than the local C_6 observation: it applies to the global oriented torus cycle. The seven vertex links are useful local checks, but they are not seven independent proofs of the global statement.

## 3. Moment-curve parameters for this exact triangulation

Choose seven pairwise distinct indeterminates t_0,...,t_6 and assign to vertex i the point
\[
v_i=(1,t_i,t_i^2)\in k(t_0,\ldots,t_6)^3.
\]
The three linear parameters are
\[
\theta_r=\sum_{i=0}^6 t_i^r x_i,\qquad r=0,1,2.
\]
For each triangular facet {i,j,k}, the corresponding 3x3 minor is the Vandermonde determinant
\[
\det(v_i,v_j,v_k)=(t_j-t_i)(t_k-t_i)(t_k-t_j)
\]
up to the sign determined by ordering. It is nonzero in the rational function field when the t_i are distinct. This verifies the required facetwise general-position condition for the moment-curve realization.

The field extension and the Gorensteinification are part of the theorem's construction; one must not replace them with a numerical specialization without checking that all required minors remain nonzero.

## 4. What this does and does not say about geometric anisotropy

The algebraic conclusion u^2 != 0 is Adiprasito-style anisotropy. It is not the same as unequal metric coefficients, unequal edge weights, or a direction-dependent spectrum.

To test geometric/spectral anisotropy independently, define positive weights w_e on the 21 edges and the weighted graph Laplacian
\[
L(w)=B_1\,\mathrm{diag}(w_e)\,B_1^T.
\]
A direction split requires an independently specified geometric classification of edges (for example by a chosen torus drawing or a chosen rotation system). The abstract Csaszar triangulation alone does not canonically provide three Cartesian directions. Any such assignment must be declared and its stabilizer/gauge dependence audited.

The anisotropy theorem does not automatically imply a non-isotropic spectrum for L(w), and a non-isotropic spectrum does not prove face-ring anisotropy.

## 5. Relation to Fano–Heawood–Q6 and BBGN

The torus triangulation has a dual cell map whose 1-skeleton is the Heawood graph. Separately, Fano incidence is represented on 14 selected Q6 states by
\[
P_x=(x,0),\quad L_y=(0,y),\quad x^Ty=0\pmod2.
\]
These are complementary descriptions, not an asserted simplicial isomorphism between the torus primal complex and the Q6 cube.

No implication has yet been established from the face-ring anisotropy theorem to the BBGN torsion operator
\[
K_T=\varepsilon(H_\tau)+\varepsilon(H_\tau)^*.
\]
The next meaningful bridge would require an explicitly defined chain/cochain map and an intertwining identity, not merely a comparison of spectra.

## 6. Status

| Statement | Status |
|---|---|
| K is the seven-vertex torus triangulation; f=(7,21,14) | EXACT_COMBINATORIAL |
| Each vertex link is C6; edge links are S0 | EXACT_COMBINATORIAL |
| Moment-curve facet minors are nonzero over k(t_0,...,t_6) | EXACT |
| Theorem 1.1 applies to K as a homology manifold | THEOREM_APPLICATION |
| For p=2,m=1, nonzero degree-one classes in the specified Gorensteinification have nonzero square | THEOREM_APPLICATION |
| A numerical Artinian quotient / multiplication matrices have been computed | NOT YET |
| A three-direction geometric anisotropy is canonical on K | OPEN |
| Face-ring anisotropy intertwines with BBGN torsion or Cartan transport | OPEN |

## 7. Reproduction

Run `python scripts/audits/q6_torus_face_ring_anisotropy.py`. The script checks the facet list, all edges, oriented edge cancellations, all vertex links, Euler characteristic, and the symbolic Vandermonde criterion. It is a combinatorial and parameter-validity audit; it does not claim to implement the full Artinian/Gorenstein algebra or independently prove the published anisotropy theorem.

## 8. References

- K. A. Adiprasito, K. Hou, D. Kiyohara, D. Koizumi, M. Stephenson, *p-Anisotropy on the Moment Curve for Homology Manifolds and Cycles*, Combinatorica 45 (2025), article 65, DOI 10.1007/s00493-025-00192-w, arXiv:2502.05681.
- K. Adiprasito, S. A. Papadakis, V. Petrotou, *Anisotropy, biased pairings, and the Lefschetz property for pseudomanifolds and cycles*, 2021, arXiv:2101.07245.

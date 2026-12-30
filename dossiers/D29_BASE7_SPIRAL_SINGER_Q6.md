# D29 — Base-7 spiral, Singer–Fano incidence, and the oriented six-bit Q6 frame

**Scope update (2026-12-30):** this dossier now distinguishes the full six-bit state space, its exact Fano-sector decomposition, and a *provisional* four-state axis/centre exclusion. The latter is audited as a candidate, not asserted as an established geometric reduction.

## 1. Six-bit state space and the established decomposition

Use the ordered frame X = East–West, Y = North–South, Z = Zenith–Nadir, with two channels:
\[
Q_6=\mathbb F_2^3\oplus\mathbb F_2^3,\qquad
q=(L\mid R)=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z).
\]
Thus |Q6|=64. The exact sector partition is
\[
64=1+7+7+49,
\]
namely (0,0), (L≠0,R=0), (L=0,R≠0), and (L≠0,R≠0). The two seven-element sectors are the nonzero points in the left and right binary Fano vector spaces; the 49-element sector is their Cartesian product. This is a finite vector-space/Fano encoding, not by itself a real oriented-incidence construction.

The sign lift b↦(-1)^b gives two signed triples. Global bit complement is the antipodal map on the sign cube. The coordinate labels X,Y,Z specify a chosen ordered basis: a general GL(3,2) transformation need not preserve those named axes.

## 2. Candidate rotational-axis states and centre

A previous working proposal singled out the three diagonal basis states
\[
A_{\rm cand}=\{(e_X,e_X),(e_Y,e_Y),(e_Z,e_Z)\}
=\{(1,1),(2,2),(4,4)\},
\]
where each three-bit vector is encoded by its integer bit mask in X,Y,Z order, and the centre candidate
\[
N_{\rm cand}=\{(0,0)\}.
\]
This gives a set-theoretic complement of size 60:
\[
V_{\rm cand}=Q_6\setminus(A_{\rm cand}\cup N_{\rm cand}),\qquad
64=3+1+60.
\]

**Interpretation status: CONDITIONAL/OPEN.** These three paired basis states are a precise candidate subset. Their identification with physical rotational axes, and the identification of (0,0) with a radial axis/origin in the intended projective geometry, require an independently specified geometric map. In particular, a point/state is not itself an axis (a one-dimensional family), and the zero vector is not automatically a projective point at infinity. The 60-state complement is therefore a well-defined finite set for this candidate choice, but not yet an established geometric quotient or reduction.

## 3. Exact stability audit for the candidate 3+1+60 partition

Let A be multiplication by α in F8=F2[α]/(α³+α+1), in basis (1,α,α²):
\[
A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}.
\]
It has order 7. Its diagonal action on Q6 is Â(L,R)=(AL,AR).

In the ordered coordinate basis, A sends
\[
e_X\mapsto e_Y,\quad e_Y\mapsto e_Z,\quad
e_Z\mapsto e_X+e_Y.
\]
Consequently,
\[
A_{\rm cand}\mapsto
\{(e_Y,e_Y),(e_Z,e_Z),(e_X+e_Y,e_X+e_Y)\}
\ne A_{\rm cand}.
\]
The centre candidate (0,0) is fixed. Therefore the four-state removed set is not Singer-invariant, and neither is its 60-state complement. This is an exact obstruction to claiming that the proposed 3+1+60 partition is preserved by the full diagonal Singer cycle.

The block swap (L,R)↦(R,L), in contrast, fixes each of the three diagonal candidate states and the centre, so it preserves all three candidate subsets.

The full Singer action remains valid on the underlying vector space and on each abstract Fano point set. It simply does not preserve this particular chosen coordinate-axis subset. This is basis dependence, not a contradiction in the Singer/Fano construction.

## 4. Base-7 spiral and the Singer cycle

For the proposed a-spiral construction of Khyzhniak, the turn n has (a−1)aⁿ positions. At a=7:
\[
m_n=6\cdot7^n,\qquad
\text{turn }n=\{7^n,\ldots,7^{n+1}-1\}.
\]
The first turn sizes are 6, 42, 294, 2058, ... . The source leaves the radial spacing between turns arbitrary; it does not specify a unique radial embedding or imply a regular heptagonal curve.

Set F8=F2[α]/(α³+α+1). The seven nonzero elements α^k, k∈Z/7Z, label the seven Fano points, and k↦k+1 corresponds exactly to multiplication by α. The seven Fano lines are the cyclic translates of D={0,1,3}. This is an exact finite cyclic labeling and incidence construction. It is not an identification of Z/7Z with F8 as fields, nor does it identify digit successor with angular successor on the continuous spiral.

## 5. Q6 Singer action and the cubical obstruction

The diagonal action Â=A⊕A has order 7 and commutes with channel swap. It acts on the two Fano vector spaces. It is not an automorphism of the standard Hamming graph Q6: a weight-one coordinate vector is mapped to a weight-two vector. Thus vector-space/Fano covariance must not be conflated with cubical-edge covariance.

## 6. Reproducible audits

- Base-7/Singer/Fano/Q6 audit: `scripts/audits/base7_singer_q6_audit.py`.
- Candidate oriented-axis stability audit: `scripts/audits/q6_oriented_axes_stability_audit.py`.
- Exact candidate certificate: `certificates/q6_oriented_axes_stability_audit.json`.
- Regression: `tests/test_q6_oriented_axes_stability_audit.py`.

Run:
```bash
python3 scripts/audits/q6_oriented_axes_stability_audit.py
python3 -m pytest -q tests/test_q6_oriented_axes_stability_audit.py
```

The audit enumerates all 64 states, checks the 3+1+60 partition, computes the exact Singer images of the candidate axes, verifies that the centre is fixed, verifies that the candidate axis set and residual set are not Singer-invariant, and verifies that channel swap preserves the candidate partition.

## 7. Evidence status and open bridges

| Claim | Status |
|---|---|
| Q6 has 64 states and exact 1+7+7+49 sector partition | EXACT |
| Base-7 shell cardinality 6·7ⁿ in the cited proposed spiral | EXACT COUNT / SOURCE-DEFINED |
| Singer C7 acts on the seven nonzero vectors of each Fano block | EXACT |
| D={0,1,3} generates the seven Fano lines | EXACT |
| Candidate sets have cardinalities 3, 1, 60 | EXACT SET COUNT |
| Candidate axis/centre interpretation as physical geometry | CONDITIONAL / OPEN |
| Candidate 3+1+60 partition is invariant under diagonal Singer | FALSIFIED |
| Candidate partition is invariant under channel swap | EXACT |
| Â is an automorphism of standard cubical Q6 | FALSIFIED |
| Continuous radial/rotational realization of the number spiral | OPEN |
| Compatibility with B7 sheaf transport, BGTD/Cartan connection, and BBGN torsion | OPEN |

No B7/Cartan/torsion compatibility is claimed. The next valid step is to supply the intended geometric map that turns the six-bit states into radial/rotational objects, then audit its incidence, orientation, metric, and transport properties. Do not silently replace the established 1+7+7+49 partition by 3+1+60: the latter is only the complement of the explicitly named candidate subset.

## 8. Exact stabilizer of the candidate oriented-axis set

For the candidate diagonal triad A_cand={(e_X,e_X),(e_Y,e_Y),(e_Z,e_Z)}, enumerate GL(3,2) exactly (168 matrices). Under the diagonal action (B,B), preservation of A_cand forces B to permute the three coordinate basis vectors. Therefore the stabilizer is precisely the six permutation matrices, isomorphic to S3. Under independent left/right actions (B_L,B_R), preserving the paired diagonal triad forces B_L=B_R=P with P a coordinate permutation, again giving six elements. Adjoining channel swap doubles the stabilizer to order 12 because swap commutes with diagonal actions and fixes every paired state (e_i,e_i).

The Singer subgroup C7 has trivial intersection with this S3 stabilizer: its order is prime 7 and it is not contained in S3 (indeed its generator does not preserve A_cand). Thus the exact symmetry of this candidate axis triad is smaller than the full Singer symmetry. This is the finite-group stabilizer of the candidate subset, not yet a physical rotational symmetry theorem.

Reproduce with scripts/audits/q6_oriented_axes_stability_audit.py; the JSON certificate records |GL(3,2)|=168, |Stab_diag(A_cand)|=6, and order 12 after adjoining channel swap. The test checks the certificate against a fresh enumeration.

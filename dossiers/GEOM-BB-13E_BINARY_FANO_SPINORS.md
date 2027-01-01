# GEOM-BB-13E — The binary Fano group and the two chiral Q6 spinors

## Purpose

Continue GEOM-BB-13D without attempting the impossible homomorphic lift from GL(3,2) itself. Identify the pulled-back Spin(6) group, determine its two chiral four-dimensional representations, and test their exterior-square vector representation against the Fano six-space.

## 1. Identify the double cover

The group in GEOM-BB-13D is the full inverse image of the faithful Fano subgroup GL(3,2) in Spin(6). It has order 336 and is the non-split central extension
`2.GL(3,2)`. The standard identification is
[
\widehat G\cong SL(2,\mathbb F_7),\qquad
Z(\widehat G)=\{\pm I\},\qquad
\widehat G/Z\cong GL(3,2)\cong PSL(2,7).
]
The identification is supported by the group data and character table for SL(2,7); the central quotient and order alone should not be used as a proof of uniqueness without the perfectness/Schur-multiplier input.

## 2. Chiral spinor characters

Under the compact isomorphism
[
Spin(6)\cong SU(4),
]
the two half-spin modules are the defining four-dimensional complex module and its dual:
[
S^+\cong\mathbb C^4,\qquad S^-\cong(S^+)^*\cong\overline{\mathbb C^4}.
]
Restricted to \widehat G\cong SL(2,7), these are the two faithful irreducible characters of degree four, conventionally denoted here by \chi_+ and \chi_- (the pair labelled \rho_4,\rho_5 in the GroupNames table). Their character fields are \mathbb Q(\sqrt{-7}) and they are complex conjugates. The central element -I has character -4, so it acts as -I_4 on each spinor.

This is the correct group-theoretic replacement for a nonexistent GL(3,2) spin lift.

## 3. Exterior-square test: recover the real six-space

For a four-dimensional representation with character \chi, the character of its exterior square is
[
\chi_{\Lambda^2}(g)=\frac{\chi(g)^2-\chi(g^2)}2.
]
For the faithful degree-four character \chi_+, the exact class data are:

| Class in SL(2,7) | Size | \chi_+ | Class of g² | \chi_{\Lambda² S⁺} |
|---|---:|---:|---|---:|
| 1 | 1 | 4 | 1 | 6 |
| 2 (central -I) | 1 | -4 | 1 | 6 |
| 3 | 56 | 1 | 3 | 0 |
| 4 | 42 | 0 | 2 | 2 |
| 6 | 56 | -1 | 3 | 0 |
| 7A | 24 | (1+√-7)/2 | 7A | -1 |
| 7B | 24 | (1-√-7)/2 | 7B | -1 |
| 8A | 42 | 0 | 4 | 0 |
| 8B | 42 | 0 | 4 | 0 |
| 14A | 24 | (-1-√-7)/2 | 7A | -1 |
| 14B | 24 | (-1+√-7)/2 | 7B | -1 |

The resulting character is
[
(6,6,0,2,0,-1,-1,0,0,-1,-1),
]
which is precisely the six-dimensional irreducible character inflated from the quotient GL(3,2). Thus
[
\boxed{\Lambda^2 S^+\cong V_6^{\mathbb C}},\qquad
\boxed{\Lambda^2 S^-\cong V_6^{\mathbb C}}.
]
The invariant real form of this six-dimensional module is the Fano point-augmentation space V6 already constructed in GEOM-BB-13B/13C. The two chiral spinors are exchanged by complex conjugation; their exterior-square vector representations agree.

This is the key compatibility statement: the spinor representation of the binary group induces the known Fano SO(6) representation on bivectors. It is not a splitting of the double cover and does not restore a GL(3,2) action on an individual spinor.

## 4. Six Majorana operators and Fock chirality

Let six Hermitian Majorana generators satisfy
[
\{\gamma_a,\gamma_b\}=2\delta_{ab},\qquad a,b=1,\ldots,6.
]
Choose a complex polarization (equivalently, a pairing of the six real directions) and define
[
a_j=\frac{\gamma_j+i\gamma_{j+3}}2,\qquad j=1,2,3.
]
Then \{a_j,a_k^\dagger\}=\delta_{jk}; the complex Fock space has dimension 2³=8 and splits by fermion parity:
[
\mathcal F=\mathcal F^{\rm even}\oplus\mathcal F^{\rm odd},
\qquad \dim_\mathbb C\mathcal F^{\rm even}
=\dim_\mathbb C\mathcal F^{\rm odd}=4.
]
Under Spin(6) these are the two half-spin modules (up to the convention assigning + and - to even/odd). Therefore the 336-element binary Fano group acts on the two parity sectors as S+ and S−. Its central element acts by -1 on both sectors, while it acts trivially on the six-dimensional vector/bivector representation.

Important qualification: the polarization used to define the three annihilation operators is additional data. The Fano SO(6) representation determines the Clifford automorphism and its Spin pullback, but it does not by itself select a preferred complex polarization or a preferred identification of the two chiral sectors with a physical particle/antiparticle or helicity label.

## 5. What this establishes — and what remains open

- **PROVED (standard representation theory):** the two half-spin modules of Spin(6) have complex dimension four and their exterior square is the vector six.
- **LITERATURE-IDENTIFIED:** the non-split double cover is SL(2,7), with two conjugate faithful degree-four characters.
- **EXACT_CERTIFICATE:** the companion audit checks the complete published class data using rational arithmetic in Q(√-7), and verifies the exterior-square character equals the inflated six-dimensional character on every class.
- **CONDITIONAL:** identifying these restricted modules with the concrete embedded subgroup in Spin(6) uses the GEOM-BB-13D pullback and the standard Spin(6)≅SU(4) identification.
- **OPEN:** construct explicit 4×4 matrices for generators of the embedded 336-element group directly from the existing 6×6 Fano matrices and a fixed Clifford convention.
- **OPEN:** determine whether the Q6 quaternionic Sp(1) fibre structure selects a canonical polarization, and relate the two chiral sectors to Maxwell helicity without conflating the Spin(6) chirality with electromagnetic duality.

## References

- GroupNames, *SL(2,7)*: group order, centre, quotient GL(3,2), and full character table: https://people.maths.bris.ac.uk/~matyd/GroupNames/321/SL%282%2C7%29.html
- Nebe, *The orthogonal character table of SL₂(q)*, especially the discussion of faithful irreducible characters and Schur indices: https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/sl2.pdf
- Spin(6)≅SU(4), half-spin representations and the six-dimensional vector representation: https://citeseerx.ist.psu.edu/document?doi=e35cd5589017d5b55a2566096976f0753b51bf57&repid=rep1&type=pdf
- GEOM-BB-13C and GEOM-BB-13D in this dossier series.

## Reproducibility

Run:
`python certificates/geom_bb_13e_binary_spinor_characters.py`
and
`python -m unittest tests.test_geom_bb_13e_binary_spinor_characters -v`.

The audit is a finite exact check of the cited character data, not a derivation of the character table from generators and not a numerical matrix construction of Spin(6).

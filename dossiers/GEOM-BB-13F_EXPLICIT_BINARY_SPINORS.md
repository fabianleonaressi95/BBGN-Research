# GEOM-BB-13F — Explicit 4×4 binary Fano spinors from the Weil representation

## Aim

Make the chiral spinor modules concrete. Use the published four-dimensional unitary representation of SL(2,7), then compare its exterior-square character with the six-dimensional Fano point-augmentation representation already fixed in GEOM-BB-13B/13C.

This is a literature-based realization of the two chiral modules, not yet a matrix-by-matrix conjugacy intertwiner with the particular ordered Q6 frame.

## 1. Explicit matrices

Let
[
\eta=e^{2\pi i/7},\qquad \eta^7=1.
]
Floratos–Leontaris give the following irreducible four-dimensional representation of SL(2,7):
[
A=\frac{i}{\sqrt7}
\begin{pmatrix}
1&\sqrt2&\sqrt2&\sqrt2\\
\sqrt2&\eta+\eta^6&\eta^2+\eta^5&\eta^3+\eta^4\\
\sqrt2&\eta^2+\eta^5&\eta^3+\eta^4&\eta+\eta^6\\
\sqrt2&\eta^3+\eta^4&\eta+\eta^6&\eta^2+\eta^5
\end{pmatrix},
]
[
B=\frac{i}{\sqrt7}
\begin{pmatrix}
1&\sqrt2\eta^3&\sqrt2\eta^5&\sqrt2\eta^6\\
\sqrt2&\eta^2+\eta^4&1+\eta^3&\eta^2+\eta^3\\
\sqrt2&\eta+\eta^5&\eta+\eta^2&1+\eta^5\\
\sqrt2&1+\eta^6&\eta^4+\eta^6&\eta+\eta^4
\end{pmatrix}.
]
The conjugate representation \,\bar A,\bar B\, is the other chiral four-dimensional module. The central element -I acts as -I_4.

The source gives these as the four-dimensional Weil/metaplectic representation arising from the odd/even decomposition of the seven-dimensional finite Heisenberg representation. For p=7, the 4-dimensional summand is the faithful SL(2,7) representation; the 3-dimensional summand factors through PSL(2,7).

## 2. Relation check and a source discrepancy

The matrices are unitary and direct high-precision evaluation confirms
[
A^2=B^3=(AB)^7=-I_4.
]
For the commutator convention
[
C=[A,B]=A^{-1}B^{-1}AB,
]
the matrices satisfy
[
oxed{C^4=-I_4,qquad C^8=I_4.}
]
The arXiv text as extracted/printed at its equation (6.17)–(6.18) appears to state \, [A,B]^{14}=-I \, (the superscript may be a typographical/typesetting issue). That literal exponent-14 identity is not supported by direct evaluation of the displayed matrices. We therefore do **not** encode it as a defining relation. The audit checks the displayed matrices and reports both the verified fourth-power relation and the failed literal fourteenth-power relation.

The relations above are consistent with the binary lift: the quotient commutator has order four, while its lift has order eight.

## 3. Recovering the Fano six-representation

For any 4-dimensional character \chi, the exterior-square character is
[
\chi_{\Lambda^2}(g)=\frac{\chi(g)^2-\chi(g^2)}2.
]
GEOM-BB-13E checks this formula exactly on all eleven conjugacy classes of SL(2,7), for both conjugate degree-four characters, and obtains the inflated six-dimensional character
[
(6,6,0,2,0,-1,-1,0,0,-1,-1).
]
This is the unique six-dimensional irreducible character of PSL(2,7) inflated to SL(2,7), hence it is the complexification of the real Fano point-augmentation module V6 from GEOM-BB-13B/13C.

Consequently the exterior-square representation of these explicit 4×4 matrices is equivalent, as a complex representation, to the complexification of the Fano six-space action. This proves representation equivalence, but does not yet output the concrete 6×6 change-of-basis matrix for the exact ordered Q6 frame.

## 4. Majorana/Fock interpretation

With six Majorana generators and a chosen polarization,
[
a_j=\frac{\gamma_j+i\gamma_{j+3}}2,\quad j=1,2,3,
]
the complex Fock space has dimension eight and splits into two four-dimensional parity sectors. Under Spin(6)≅SU(4), these are the two half-spin modules. The matrices (A,B) and their conjugates give explicit models for these two sectors after choosing an equivalence of the embedded binary group with SL(2,7).

The polarization is extra structure. No claim is made that Fano incidence alone chooses it, or that the two chiralities are automatically Maxwell helicities.

## 5. Status ledger

- **LITERATURE-IDENTIFIED:** explicit 4×4 unitary generators for the faithful degree-four representation of SL(2,7).
- **NUMERIC (high precision):** unitarity and the displayed power relations are checked to 70 decimal digits by the companion audit.
- **EXACT_CERTIFICATE (character level):** GEOM-BB-13E verifies the exterior-square character over Q(√−7) on all eleven classes.
- **PROVED (representation theory):** the exterior-square representation is equivalent to the Fano six-dimensional irreducible representation, by equality of irreducible characters.
- **OPEN:** exact algebraic verification of the 4×4 matrix identities in a cyclotomic number field; explicit 6×6 intertwining matrix between Λ²(A,B) and the existing Q6 matrices; canonical polarization from the quaternionic Sp(1) fibres; physical identification with Maxwell helicity.

## References

- E. G. Floratos and G. K. Leontaris, *Discrete Flavour Symmetries from the Heisenberg Group*, arXiv:1511.01875, §6.3, equations (6.16)–(6.20): https://arxiv.org/abs/1511.01875
- The paper constructs the Weil representation from finite Heisenberg magnetic translations; see §§4–5.
- GEOM-BB-13C, GEOM-BB-13D, GEOM-BB-13E in this PR.

## Reproducibility

Run `python certificates/geom_bb_13f_explicit_binary_spinors.py` and `python -m unittest tests.test_geom_bb_13f_explicit_binary_spinors -v`.

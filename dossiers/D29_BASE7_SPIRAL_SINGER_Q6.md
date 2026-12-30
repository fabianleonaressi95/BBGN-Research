# D29 — Base-7 number spiral, Singer cycle, Fano incidence, and Q6

**Status:** exact finite-algebraic audit added; geometric and BBGN bridges remain OPEN.

## 1. Base-7 number spiral

Khyzhniak's proposed a-spiral is defined for integers a>1. Its main axis contains a^n; its n-th turn contains
\[
m_n=a^{n+1}-a^n=(a-1)a^n
\]
successive natural numbers, and each turn represents numbers with n+1 digits in base a. The radial distance between turns is arbitrary, so the source does not specify a unique radial embedding. Source: Khyzhniak, *Number Spirals*, DOI [10.5281/zenodo.15024975](https://doi.org/10.5281/zenodo.15024975), *Norwegian Journal of Development of the International Science* 152 (2025), pp. 24–36; see also [Number spirals and numeral systems](https://www.mathforblondes.com/2024/03/number-spirals-and-numeral-systems.html).

For a=7:
\[
m_n=6\cdot7^n,\qquad \text{turn }n=\{7^n,\ldots,7^{n+1}-1\}.
\]
The first turn sizes are 6, 42, 294, 2058, ...; the main-axis values are 1, 7, 49, 343, ... . This is the numerical construction defined by that source, not automatically a regular heptagonal spiral or a curve with specified C7 symmetry.

## 2. Singer cycle from F_8

Let
\[
\mathbb F_8=\mathbb F_2[\alpha]/(\alpha^3+\alpha+1),\qquad
\alpha^3=\alpha+1.
\]
The element alpha has multiplicative order 7. In the ordered basis (1, alpha, alpha^2), multiplication by alpha is
\[
A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},
\qquad A^7=I,\quad A\ne I.
\]
The seven nonzero field elements alpha^k identify with the seven nonzero vectors of F_2^3. Thus
\[
\phi:\mathbb Z/7\mathbb Z\to\mathbb F_8^\times,\quad
\phi(k)=\alpha^k,\qquad \phi(k+1)=\alpha\phi(k).
\]
This is an exact intertwining of cyclic label shift with the Singer action. It is not a field isomorphism: Z/7Z and F_8 have different characteristics and addition laws.

The coordinate list in basis (1, alpha, alpha^2) is:
\[
\begin{array}{c|c}
k&\alpha^k\\\hline
0&(1,0,0)\\1&(0,1,0)\\2&(0,0,1)\\3&(1,1,0)\\
4&(0,1,1)\\5&(1,1,1)\\6&(1,0,1)
\end{array}
\]

## 3. Fano lines as a cyclic difference set

The triple {1, alpha, alpha^3} is a line because 1+alpha=alpha^3. Multiplication by alpha^j generates
\[
L_j=\{j,j+1,j+3\}\pmod7,\quad j=0,\ldots,6.
\]
Hence the cyclic difference set D={0,1,3} generates all seven Fano lines.

For point-row / line-column incidence matrix
\[
N_{ij}=1\iff i-j\pmod7\in\{0,1,3\},
\]
the exact audit verifies
\[
NN^T=2I_7+J_7,\qquad |\det N|=24.
\]
The cyclic permutation P e_j=e_(j+1) satisfies P^7=I and PN=NP.

## 4. What the base-7 correspondence preserves

A number on turn n has digits
\[
(d_n,d_{n-1},\ldots,d_0),\quad
d_n\in\{1,\ldots,6\},\quad d_j\in\mathbb Z/7\mathbb Z.
\]
Label each trailing digit by alpha^(d_j). Translating all trailing digits by r modulo 7,
\[
(d_n,d_{n-1},\ldots,d_0)\mapsto
(d_n,d_{n-1}+r,\ldots,d_0+r),
\]
corresponds exactly to multiplying each encoded trailing coordinate by alpha^r. The leading digit is fixed because it must remain nonzero; its six allowed values are not invariant under the full seven-cycle.

This is an order-7 action on each shell (trivial on the zero-th shell, which has no trailing digits). It is **not** the operation of moving to the next integer around the turn, and it does not preserve numerical order or the angular successor relation. It is a finite combinatorial equivariance, not a geometric realization of the continuous spiral.

## 5. Extension to Q6: vector-space symmetry, cubical obstruction

Write the vertices of Q6 as F_2^6=F_2^3 direct-sum F_2^3. The block-diagonal transformation
\[
\widehat A=A\oplus A
\]
has order 7, acts as a Singer cycle on the seven nonzero vectors of each block, and commutes with the block swap (u,v)->(v,u).

It is **not** an automorphism of the standard Hamming graph Q6. In the right block,
\[
e_3=(0,0,1)\mapsto(1,1,0),
\]
so a weight-one vector maps to a weight-two vector. The edge (0,e_3) is sent to a non-edge. This exact counterexample rules out interpreting A-hat as a cubical graph symmetry.

## 6. Reproducible certificate

The standard-library-only script is scripts/audits/base7_singer_q6_audit.py; the regression is tests/test_base7_singer_q6_audit.py; the committed exact output is certificates/base7_singer_q6_audit.json. The regression compares the JSON certificate with the script's independently recomputed result.

Run:

    python3 scripts/audits/base7_singer_q6_audit.py
    python3 -m pytest -q tests/test_base7_singer_q6_audit.py

It verifies the field and matrix order, the seven Fano lines and unique line through every point pair, NN^T=2I+J, |det N|=24, P^7=I, PN=NP, shell cardinalities, trailing-digit equivariance, the order-7 action on Q6, block-swap commutation, and the Hamming-weight counterexample. Exact claims use integer or finite-field arithmetic, not floating-point calculations.

## 7. Epistemic status

| Claim | Status |
|---|---|
| m_n=6*7^n and base-7 shell description, within the cited proposed construction | SOURCE-DEFINED / EXACT COUNT |
| Cyclic labels biject with F_8^* | EXACT_BIJECTION |
| Tail-digit shift intertwines with multiplication by alpha | EXACT |
| Difference set {0,1,3} generates Fano incidence | EXACT_CERTIFICATE |
| A-hat acts on both Fano blocks and commutes with block swap | EXACT |
| A-hat preserves standard Q6 edges | FALSIFIED |
| Canonical continuous-geometry bridge from spiral to Fano/Q6 | OPEN |
| Compatibility with B7 sheaf transport or BBGN torsion | OPEN |

## 8. Next mathematically legitimate step

Do not force A-hat into the cubical automorphism group. First decide whether the intended BBGN object is (i) the standard cubical graph Q6, where this Singer action is not a graph automorphism, or (ii) the underlying vector space with two Fano incidence structures, where it is a valid order-7 symmetry but a separate incidence/transport complex must be defined. Only after the second object is specified can compatibility with the B7 edge–flag correspondence and BBGN torsion be tested. No such compatibility is claimed here.

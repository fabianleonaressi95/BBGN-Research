# BRIDGE-03A — Q6/Fano diagonal coding: exact attack on Kim Problems 6.30–6.32

**Repository:** fabianleonaressi95/BBGN-Research  
**Branch:** research/q6-kim-open-problems-30-32  
**Source:** Jon-Lark Kim, *Extremal diagonal-coherent binary codes: shortened Hamming cores, deep holes, and the 64 I-Ching hexagrams*, arXiv:2610.33676v1 (2026), §6.9, Problems 6.30–6.32.  
**Reproducible audit:** scripts/audits/q6_kim_open_problems_30_32.py  
**Test:** tests/test_q6_kim_open_problems_30_32.py  
**Certificate output:** certificates/Q6_KIM_OPEN_PROBLEMS_30_32.json

## Executive result

This dossier uses the six-bit split
\[
Q_6=\mathbb F_2^3\oplus\mathbb F_2^3
\]
as the seed geometry: two ordered three-bit channels, their diagonal, and the seven nonzero vectors of each channel as Fano-point labels. It does not treat the diagonal as a generic repetition constraint.

| Kim problem | Result established here | Status |
|---|---|---|
| 6.30, first case beyond \(d=3\) | An explicit \([14,6,5]_2\) code containing the doubled binary Hamming \([7,4,3]\) code; dimension-optimal | PROVED + EXACT_CERTIFICATE |
| 6.31, threefold diagonal | Exact \([9,5,3]\), \([12,8,3]\), \([15,11,3]\) constructions from a line spread of \(PG(3,2)\); a Fano-plane obstruction at \(s=3,m=2\) | finite cases PROVED; universal classification OPEN |
| 6.32, q-ary \(d=3\) | Projective-star normal form and capacity criterion; ternary no-loss fails at \(m=5\) | structural theorem PROVED; q-ary \(d\ge4\) OPEN |

The results do not solve all values of \(m,d,s,q\). They do, however, replace the earlier isolated examples with a common finite-geometric framework and settle Kim's first \(d=5\) test case by an explicit certificate.

## 0. Correction to the statement of Problem 6.30

Proposition 6.2 of Kim's paper gives
\[
d\!\left(\iota^{-1}(C\cap\Delta_m)\right)\ge \left\lceil\frac d2\right\rceil.
\]
Therefore the correct diagonal bound is
\[
|C\cap\Delta_m|
\le 2^{k_2(m,\lceil d/2\rceil)}.
\]
The displayed floor(d/2) in the statement of Problem 6.30 is inconsistent with Proposition 6.2 and with the sentence immediately following it, which correctly uses \(k_2(m,3)\) when \(d=5\). Throughout this dossier we use the mathematically correct ceiling.

For \(d=5,m=7\), the target diagonal core is consequently a binary \([7,4,3]\) Hamming code, not an even-weight \([7,6,2]\) code.

## 1. Q6 as the geometric seed

Write
\[
V=V_L\oplus V_R,\qquad V_L=V_R=\mathbb F_2^3,
\]
and
\[
\iota(u)=(u,u),\qquad \Delta_3=\iota(\mathbb F_2^3).
\]
The seven nonzero vectors of either channel are the seven points of \(PG(2,2)\), the Fano plane. The diagonal is the graph of the identity between the two channels.

For a parity-check matrix \(H=(A\mid B)\), the diagonal intersection is controlled by
\[
\iota(u)\in\ker H
\quad\Longleftrightarrow\quad
(A+B)u=0.
\]
Thus diagonalization is the rank and kernel structure of the difference map between the two channels. In the \(d=5\) construction below, the seven coordinate pairs are labelled by the seven Fano points \(p_i\), and their syndrome differences are the image of those points under one injective linear map.

## 2. Problem 6.30 — solve the first \(d=5\) case, \(m=7\)

### 2.1 The exact parity-check matrix

Let \(P\) be the \(3\times7\) matrix whose columns are the seven nonzero vectors of \(\mathbb F_2^3\):
\[
P=
\begin{pmatrix}
1&0&1&0&1&0&1\\
0&1&1&0&0&1&1\\
0&0&0&1&1&1&1
\end{pmatrix}.
\]
Let
\[
U=
\begin{pmatrix}
1&0&0\\
0&0&1\\
1&0&0\\
0&1&1\\
0&1&1\\
1&0&0\\
1&1&0\\
0&0&1
\end{pmatrix}.
\]
Then \(\operatorname{rank}(U)=3\). The following \(8\times14\) matrix is a parity-check matrix, with the two seven-coordinate channels displayed as \(A\mid B\):
\[
H=
\left(
\begin{array}{c|c}
1011001&0001100\\
0101011&0100100\\
1100101&0110000\\
1110000&1001100\\
1110011&1001111\\
0001011&1011110\\
0111011&1011101\\
1110101&1111010
\end{array}
\right).
\]
Direct multiplication over \(\mathbb F_2\) gives
\[
A+B=UP.
\]
This is the Fano lift: the difference of the two syndrome columns over the \(i\)-th coordinate is \(U p_i\), where \(p_i\) is the corresponding Fano point.

### 2.2 Diagonal intersection

For \(u\in\mathbb F_2^7\),
\[
(u,u)\in\ker H
\iff (A+B)u=0
\iff UPu=0.
\]
Since \(U\) is injective,
\[
UPu=0\iff Pu=0.
\]
Hence
\[
C\cap\Delta_7=\iota(\ker P)=\iota(H_7),
\]
where \(H_7=\ker P\) is the binary Hamming \([7,4,3]\) code. Therefore
\[
|C\cap\Delta_7|=2^4=16
=2^{k_2(7,3)}.
\]
The diagonal bound is attained exactly.

### 2.3 Minimum distance and dimension

The eight rows of \(H\) have rank \(8\), so \(\dim C=14-8=6\). Its fourteen columns are nonzero and pairwise distinct, and an exhaustive exact check gives no zero-sum subset of one, two, three, or four columns. There is a five-column zero-sum relation, with one-based column indices
\[
\{1,2,3,4,11\}.
\]
Thus \(d(C)=5\), and
\[
C\text{ has parameters }[14,6,5]_2.
\]

The dimension is optimal, without relying on a numerical search. If a binary \([14,k,5]\) code existed with \(k\ge7\), its residual code with respect to a minimum-weight word would have parameters \([9,k-1,\ge3]\). The Hamming bound would imply
\[
2^{k-1}(1+9)\le 2^9,
\]
hence \(2^{k-1}\le51.2\), so \(k\le6\). Therefore
\[
\kappa(14,5)=6.
\]

**Conclusion:** the first case highlighted in Kim's Problem 6.30, \(m=7,d=5\), has an explicit, dimension-optimal, \(5\)-diagonal-coherent solution. The construction is an exact Fano-labelled two-channel lift. The chosen lift \(A\) is an explicit finite certificate; a canonical lift invariant under the full \(GL(3,2)\) action is a separate question and remains OPEN.

### 2.4 Q6 seed at \(m=3\)

At the six-bit Q6 level, the one-dimensional code
\[
C_6=\langle(111\mid111)\rangle
\]
has parameters \([6,1,6]\). Its diagonal preimage is the repetition \([3,1,3]\) code, so it attains the \(d=5\) diagonal bound \(k_2(3,3)=1\). Griesmer's bound rules out dimension \(2\) at length \(6\), distance \(5\). This is the smallest Q6 seed; the \(m=7\) construction above is the first nontrivial Hamming-core extension.

## 3. Problem 6.31 — threefold diagonal and projective line spreads

For \(s\) copies, let
\[
\iota_s(u)=(u,\ldots,u)\in\mathbb F_2^{sm}.
\]
For \(s\ge3\), every nonzero diagonal word has weight at least \(s\), so the entire diagonal can lie in a code of minimum distance \(3\).

If \(H=(H_0\mid\cdots\mid H_{s-1})\) is a parity-check matrix, then
\[
\Delta_m^{(s)}\subseteq\ker H
\quad\Longleftrightarrow\quad
H_0+\cdots+H_{s-1}=0.
\]
For minimum distance at least \(3\), the \(sm\) columns must be distinct and nonzero. Thus the problem is equivalent to partitioning \(sm\) distinct nonzero vectors of a syndrome space \(\mathbb F_2^r\) into \(m\) ordered \(s\)-tuples, each with vector sum zero, with all selected columns spanning \(\mathbb F_2^r\).

### 3.1 The case \(s=3\): lines of a projective space

A triple of distinct nonzero vectors \(x,y,z\in\mathbb F_2^r\) with \(x+y+z=0\) is exactly the set of three nonzero vectors in a two-dimensional subspace, i.e. a projective line of \(PG(r-1,2)\). Distinct triples must be disjoint, so the construction is a partial line spread.

For \(r=4\), identify \(\mathbb F_2^4\) with \(\mathbb F_4^2\), where \(\mathbb F_4=\{0,1,\alpha,\alpha+1\}\) and \(\alpha^2=\alpha+1\). The five lines
\[
L_\infty=\{(0,y):y\in\mathbb F_4^\times\},
\qquad
L_a=\{(x,ax):x\in\mathbb F_4^\times\}
\quad(a\in\mathbb F_4)
\]
partition all fifteen nonzero vectors of \(\mathbb F_2^4\). Selecting \(m=3,4,5\) of these lines and assigning the three points of each selected line to the three coordinate blocks gives:
\[
[9,5,3]_2,\qquad [12,8,3]_2,\qquad [15,11,3]_2.
\]
In each case the four-row parity-check matrix has distinct nonzero columns, rank \(4\), and block sum \(H_0+H_1+H_2=0\). Therefore the entire triple diagonal, of size \(2^m\), is contained in the code. The Hamming bound shows that redundancy \(4\) is minimal for all three lengths \(9,12,15\), so these codes are dimension-optimal.

### 3.2 A sharp small obstruction: \(s=3,m=2\)

For length \(sm=6\), the Hamming bound permits redundancy \(r=3\), corresponding to dimension \(3\). But a full triple diagonal would require two disjoint zero-sum triples among the seven nonzero vectors of \(\mathbb F_2^3\). These triples are projective lines of the Fano plane \(PG(2,2)\), and every two Fano lines intersect in exactly one point. Two disjoint triples therefore do not exist.

Hence no \([6,3,3]_2\) code can contain the full triple diagonal, even though \([6,3,3]_2\) codes exist. The no-loss statement in Problem 6.31 is therefore not true for all \(s,m\).

### 3.3 General \(s\)

For arbitrary \(s\ge3\), the exact finite-geometric problem is the existence of \(m\) pairwise disjoint zero-sum \(s\)-subsets of \(\mathbb F_2^r\setminus\{0\}\) whose union spans the syndrome space. The line-spread construction settles \(s=3\) for the displayed cases and extends whenever a suitable partial line spread exists. A complete classification for arbitrary \(s,m\), including all optimal-redundancy cases, remains OPEN.

## 4. Problem 6.32 — q-ary diagonal coherence as a projective-star problem

Let \(q\) be a prime power and let \(H=(A\mid B)\) be an \(r\times2m\) parity-check matrix over \(\mathbb F_q\). The diagonal preimage is
\[
T=\{u:(u,u)\in\ker H\}=\ker(A+B).
\]
A code of minimum distance at least \(3\) has no proportional parity-check columns. The largest possible diagonal subcode has dimension \(m-1\); it is attained precisely when
\[
A+B=v\lambda^T,
\]
where \(v\ne0\) and every coordinate \(\lambda_i\ne0\). The nonzero-coordinate condition is necessary because otherwise a weight-one vector would lie in \(T\), producing a diagonal codeword of weight \(2\).

For each coordinate \(i\), write the two parity-check columns as \(a_i,b_i\). Then
\[
a_i+b_i=\lambda_i v.
\]
Thus the projective points \([a_i]\) and \([b_i]\) lie on one projective line through the common point \([v]\). All \(2m\) selected projective points must be distinct, and they must span \(PG(r-1,q)\).

Conversely, choose \(m\) disjoint pairs of distinct projective points on lines through a common point \([v]\), with the total set spanning the projective space. Representatives can be scaled so that each pair sums to a nonzero multiple of \(v\). The resulting parity-check matrix has distinct projective columns, minimum distance at least \(3\), and a maximal diagonal hyperplane.

There are
\[
L=\frac{q^{r-1}-1}{q-1}
\]
projective lines through \([v]\). Each line has \(q\) points other than \([v]\), so it can support at most \(\lfloor q/2\rfloor\) disjoint pairs. A necessary capacity condition is therefore
\[
\boxed{m\le \left\lfloor\frac q2\right\rfloor
\frac{q^{r-1}-1}{q-1}.}
\]
For \(q=2\), this reduces to Kim's binary condition \(m\le2^{r-1}-1\), which is exactly compatible with the binary Hamming redundancy bound. For \(q>2\), the projective-star capacity can be strictly smaller than the Hamming-bound allowance.

### 4.1 Ternary positive case: \(q=3,m=4\)

For \(q=3,r=3\), there are four projective lines through a fixed point in \(PG(2,3)\). One pair can be placed on each line. This gives the explicit ternary code
\[
[8,5,3]_3,\qquad |C\cap\Delta_4|=3^3=27.
\]
This is an exact positive instance of the q-ary analogue.

### 4.2 Ternary obstruction: \(q=3,m=5\)

For \(q=3,r=3\), each of the four lines through \([v]\) has three other points, so it supports at most one disjoint pair. The projective-star capacity is \(4\), smaller than the required \(m=5\). Thus no ternary \([10,7,3]\) code can contain a maximal diagonal subcode.

Nevertheless an unrestricted ternary \([10,7,3]\) code exists: take any ten distinct projective points spanning \(PG(2,3)\) as the columns of a \(3\times10\) parity-check matrix. The Hamming bound gives redundancy at least \(3\), so dimension \(7\) is optimal. Hence q-ary diagonal coherence does incur a loss at \((q,m)=(3,5)\).

This disproves a universal q-ary no-loss extension of Kim's binary theorem.

### 4.3 What remains for q-ary \(d\ge4\)

For \(d\ge4\), the selected projective points must additionally avoid the short projective dependencies corresponding to codewords of weight \(3,\ldots,d-1\). In the \(d=4\) case this is a projective cap condition imposed simultaneously with the common-star pairing. This gives a finite-geometric reformulation, but the analogues of Kim's binary minimum-distance classification and counting formula are still OPEN for general \(q\).

## 5. Consequences for a Q6 geometric neural network

The coding construction supplies a concrete, finite feature architecture:

1. Label the seven paired coordinates by the seven nonzero Fano vectors \(p_i\in\mathbb F_2^3\).
2. Encode the two channel columns \(a_i,b_i\) and their difference \(a_i+b_i=Up_i\).
3. Preserve the Fano incidence relations in the index set, rather than treating the seven pairs as unrelated labels.
4. Use syndrome and diagonal-kernel features as exact, testable invariants.

The pair-sum map \(U\) is injective, so it preserves the seven distinct Fano labels. However, the explicit lift \(A\) in the \([14,6,5]\) certificate has not been shown to be invariant under the full \(GL(3,2)\) action. A fully equivariant neural layer requires either an equivariant lift construction or an explicit group-averaging/orbit construction. That stronger claim remains OPEN; this dossier only supplies the exact combinatorial seed.

## 6. Reproducibility and evidence

Run:
python scripts/audits/q6_kim_open_problems_30_32.py

Run tests:
python -m unittest tests.test_q6_kim_open_problems_30_32

The audit checks:
- rank and minimum distance of the \([14,6,5]\) code by exhaustive enumeration;
- absence of parity-check column dependencies of sizes \(1\) through \(4\), plus an explicit size-\(5\) dependency;
- the identity \(A+B=UP\) and the exact diagonal intersection \(\iota(H_7)\);
- the threefold line-spread codes and the Fano-plane obstruction;
- the ternary \([8,5,3]\) positive example, the unrestricted \([10,7,3]\) example, and the projective-star capacity obstruction.

**Evidence labels**
- PROVED: the residual-code upper bound, projective-star characterization, line-spread construction, and Fano-plane obstruction.
- EXACT_CERTIFICATE: the explicit matrices and exhaustive finite checks generated by the audit.
- OPEN: general \(d\ge5\), arbitrary \(s\), q-ary \(d\ge4\), and full \(GL(3,2)\)-equivariance of the \(d=5\) lift.

## References

1. J.-L. Kim, *Extremal diagonal-coherent binary codes: shortened Hamming cores, deep holes, and the 64 I-Ching hexagrams*, arXiv:2610.33676v1 (2026), especially Proposition 6.2 and Problems 6.30–6.32: https://arxiv.org/abs/2610.33676
2. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, code tables: https://www.codetables.de/
3. W. C. Huffman and V. Pless, *Fundamentals of Error-Correcting Codes*, Cambridge University Press, 2003.


## 7. Full GL(3,2) equivariance: a no-go theorem

The open question about making the dimension-optimal [14,6,5] lift fully GL(3,2)-equivariant has now been resolved negatively for the natural action that applies the same Fano-point permutation to both seven-coordinate channels. In fact, no invariant six-dimensional binary code containing the complete doubled Hamming [7,4,3] diagonal core exists, irrespective of its minimum distance.

The proof and exact rank certificate are in [Q6_KIM_GL3_EQUIVARIANT_NO_GO.md](Q6_KIM_GL3_EQUIVARIANT_NO_GO.md). The audit enumerates all 168 elements of GL(3,2), all 1024 vectors in D-perp, and verifies that the span of gx+x has dimension 9. But the dual R=C-perp of a hypothetical [14,6] code would have dimension 8. Simplicity of GL(3,2) forces its action on the two-dimensional quotient D-perp/R to be trivial, which would force that nine-dimensional span into R: contradiction.

Therefore the correct status is:
- **PROVED:** no fully GL(3,2)-invariant [14,6] extension containing the full doubled Hamming core under the natural simultaneous two-channel action;
- **EXACT_CERTIFICATE:** rank-nine coinvariant calculation over GF(2);
- **EXACT_CERTIFICATE + PROVED:** the specific optimal lift has an 84-element GL(3,2) orbit (stabilizer order 2); the direct sum over that orbit is an invariant [1176,504,5] code.
- **OPEN:** smaller equivariant ambient realizations, a more efficient orbit aggregation, or extensions with a smaller diagonal core and different distance/dimension trade-offs.

The Fano core itself remains equivariant. It is the optimal six-dimensional distance-five extension that necessarily breaks some of the full Fano symmetry.

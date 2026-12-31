# Q6–Fano–Kim: Complete Updated Geometric and Coding-Theoretic Note

**Framework:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN)  
**Repository:** \`fabianleonaressi95/BBGN-Research\`  
**Working branch:** \`research/q6-kim-open-problems-30-32\`  
**Related pull request:** [PR #68 — Q6 axis-first geometry and Fano solutions for Kim diagonal-code problems](https://github.com/fabianleonaressi95/BBGN-Research/pull/68)  
**Reference problem source:** J.-L. Kim, arXiv:2610.33676v1 (2026), Problems 6.30–6.32  
**Status date:** 2026-12-31

---

## Abstract

This note gives one coherent account of the current Q6/Fano/diagonal-code programme. The construction begins with an oriented Cartesian triad and two hemispheric channels; it does **not** begin with an arbitrary six-bit code.

The six-dimensional seed is
\[
Q_6=E_L\oplus E_R,\qquad E\cong\mathbb F_2^3,
\]
where the three generators represent the axes East–West, North–South, and Zenith–Nadir, and the two copies represent the two channels/views. The agreement locus is the diagonal kernel of the channel-mismatch map. The seven nonzero dual measurements of the three-axis frame label the points of the Fano plane and provide a canonical evaluation map to seven paired coordinate positions.

This geometric lift yields an explicit, dimension-optimal binary \\[14,6,5\\]_2 code containing the doubled Hamming \\[7,4,3\\]_2 diagonal core, settling the first \\(d=5\\) case \\(m=7\\) of Kim Problem 6.30. A group-theoretic obstruction proves that no six-dimensional extension containing the full core is invariant under the natural simultaneous \\(GL(3,2)\\) action. However, the obstruction has a sharp compact boundary: the group-difference space produces a same-length invariant code \\[14,5,6\\]_2 containing the same full diagonal core. The 84-orbit \\[1176,504,5\\]_2 direct sum is retained as an alternative induced construction, not as the only symmetry-restored solution.

The note also records the finite results for Kim Problems 6.31 and 6.32, the limits of the current proofs, reproducibility artifacts, and the next research questions.

## 1. Geometric starting point: three oriented axes and two channels

Let
\[
E=\langle e_X,e_Y,e_Z\rangle_{\mathbb F_2}\cong\mathbb F_2^3,
\]
where
- \(X\) is the East–West axis,
- \(Y\) is the North–South axis,
- \(Z\) is the Zenith–Nadir axis.

Take two copies of this same three-axis state space:
\[
E_L\cong E,\qquad E_R\cong E.
\]
The two copies represent the two hemispheric channels/views. Their direct sum is
\[
\boxed{Q_6=E_L\oplus E_R\cong\mathbb F_2^3\oplus\mathbb F_2^3.}
\]
A state is written
\[
q=(x_L,y_L,z_L\mid x_R,y_R,z_R).
\]

The six coordinate slots therefore have a geometric origin: three axis components in each of two channels. They are not six unrelated labels.

### 1.1 Agreement and mismatch

Define
\[
\delta: E_L\oplus E_R\longrightarrow E,\qquad
\delta(u_L,u_R)=u_L+u_R.
\]
Over \(\mathbb F_2\), addition is the XOR/difference operation. Thus
\[
\ker\delta=\Delta:=\{(u,u):u\in E\},
\]
and
\[
\dim Q_6=6,\quad \operatorname{rank}\delta=3,\quad\dim\Delta=3.
\]
The diagonal is the agreement locus of the two three-axis descriptions. It is not an arbitrary repetition constraint.

The channel exchange
\[
\tau(u_L,u_R)=(u_R,u_L)
\]
fixes \(\Delta\) pointwise.

**Characteristic-two warning.** In \(\mathbb F_2\), plus and minus coincide. Hence \((u,-u)=(u,u)\): there is no distinct anti-diagonal complementary subspace. The correct geometric comparison is the mismatch map \(\delta\), not a real-vector-space plus/minus decomposition.

### 1.2 What a five-slot truncation does—and does not mean

Deleting one of the six slots leaves one channel with three axis components and the other with only two. That is no longer two complete copies of the same three-axis frame, and the original channel-exchange symmetry is not represented by a permutation of the retained five slots.

This is a statement about a **coordinate truncation of Q6**. It does not imply that every abstract five-dimensional subspace is invalid, nor that binary codes of length five cannot exist.

In particular, Kim's parameter \(m=5\) means five *paired positions*, hence code length \(2m=10\). It does **not** mean a five-dimensional truncation of Q6. These are different uses of the number five.

## 2. From the three axes to the Fano plane

The three generators determine seven nonzero combinations:
\[
e_X,\ e_Y,\ e_Z,\ e_X+e_Y,\ e_X+e_Z,\ e_Y+e_Z,\ e_X+e_Y+e_Z.
\]
These are the seven points of \(PG(2,2)\), the Fano plane. They are not seven new independent spatial axes.

For the canonical evaluation construction it is useful to express the same geometry dually. Let
\[
P=E^*\setminus\{0\}.
\]
The seven nonzero covectors are the seven nonzero linear measurements of the three-axis state. Once a basis is fixed, the point and covector labels are identified by the standard coordinate pairing; the intrinsic construction is the dual evaluation map.

For \(u\in E\), define
\[
\sigma(u)=\bigl(\phi(u)\bigr)_{\phi\in P}\in\mathbb F_2^7.
\]
If \(P_0\) is the \(3\times7\) matrix whose columns are the seven nonzero covectors, then
\[
\sigma(u)=P_0^Tu.
\]
Because the covectors span \(E^*\), \(\sigma\) is injective. Its image is the binary simplex code
\[
S_7=\operatorname{row}(P_0)\cong[7,3,4]_2,
\]
and its orthogonal complement is
\[
H_7=S_7^\perp=\ker(P_0)\cong[7,4,3]_2,
\]
the binary Hamming code.

The map is \(GL(E)\)-equivariant when the seven coordinate labels transform by the contragredient action:
\[
\phi\longmapsto\phi\circ g^{-1},\qquad
(\phi\circ g^{-1})(gu)=\phi(u).
\]
Thus the three-axis frame induces the Fano coordinate permutation action. The simplex code and its Hamming dual are invariant under this action.

## 3. Two channels become seven paired positions

Duplicate the seven Fano evaluation positions into two channels:
\[
\mathbb F_2^7\oplus\mathbb F_2^7.
\]
The two blocks are the left and right channel. The diagonal embedding is
\[
\iota_2(u)=(u,u).
\]
For a parity-check matrix split as \(H=(A\mid B)\),
\[
H(u,u)^T=0\iff(A+B)u=0.
\]
Thus the diagonal intersection is controlled by the channel-sum/difference matrix \(A+B\).

For Kim's \(m=7\), the seven Fano labels are the seven paired positions and the code length is \(14\). The doubled Hamming core is
\[
D=\iota_2(H_7)=\{(u,u):u\in H_7\},
\]
of dimension four and size \(16\). Every nonzero word in \(D\) has weight at least six, so it is admissible as a \(d=5\) diagonal core.

The logical layers must remain distinct:

1. Three oriented Cartesian generators \(X,Y,Z\).
2. Seven nonzero dual measurements/Fano labels generated by those three axes.
3. Two channel copies of the seven evaluation positions.
4. The diagonal Hamming subcode, expressing agreement of the two channel blocks.

## 4. Kim Problem 6.30: the first \(d=5\) case

### 4.1 Correct diagonal bound

The diagonal-distance estimate in Kim's Proposition 6.2 uses
\[
d\!\left(\iota^{-1}(C\cap\Delta_m)\right)
\ge\left\lceil\frac d2\right\rceil.
\]
Consequently the relevant upper bound is
\[
|C\cap\Delta_m|\le 2^{k_2(m,\lceil d/2\rceil)}.
\]
The displayed \(\lfloor d/2\rfloor\) in the problem statement is inconsistent with that proposition and with the subsequent \(d=5\) discussion. The present dossier consistently uses the ceiling. For \(d=5,m=7\), the target diagonal core is the Hamming \([7,4,3]_2\) code.

### 4.2 Explicit Fano-labelled parity check

Let \(P_0\) have as columns the seven nonzero vectors of \(\mathbb F_2^3\):
\[
P_0=
\begin{pmatrix}
1&0&1&0&1&0&1\\
0&1&1&0&0&1&1\\
0&0&0&1&1&1&1
\end{pmatrix}.
\]
The companion certificate supplies an \(8\times14\) parity-check matrix
\[
H=(A\mid B)
\]
and an \(8\times3\) matrix \(U\) of rank three such that
\[
A+B=UP_0.
\]
For \(u\in\mathbb F_2^7\),
\[
(u,u)\in\ker H
\iff UP_0u=0
\iff P_0u=0,
\]
because \(U\) is injective. Therefore
\[
C\cap\Delta_7=\iota_2(\ker P_0)=\iota_2(H_7).
\]
The diagonal intersection has exactly \(2^4=16\) words and attains the diagonal bound.

The explicit \(8\times14\) matrix is recorded in [BRIDGE-03A](BRIDGE_03A_Q6_FANO_DIAGONAL_SOLUTIONS.md); it is deliberately not duplicated here so that there is one maintained matrix source.

### 4.3 Distance, dimension, and optimality

The exact finite audit verifies:
- \(\operatorname{rank}(H)=8\), hence \(\dim C=14-8=6\);
- all 14 parity-check columns are nonzero and pairwise distinct;
- no nonempty subset of one, two, three, or four columns sums to zero;
- a five-column dependency exists, with one-based indices \(\{1,2,3,4,11\}\).

Hence
\[
\boxed{C\text{ is a binary }[14,6,5]_2\text{ code}.}
\]

The dimension is optimal. If a binary \([14,k,5]\) code had \(k\ge7\), residualization with respect to a minimum-weight word would give a \([9,k-1,\ge3]\) code. The Hamming bound yields
\[
2^{k-1}(1+9)\le2^9,
\]
so \(k\le6\). Therefore the maximum possible dimension is six.

**Conclusion for 6.30:** the first \(d=5\) case \(m=7\) has an explicit, dimension-optimal solution attaining the full doubled Hamming diagonal core. This does not solve the general problem for arbitrary \(m,d\).

## 5. Full Fano equivariance: the single-extension no-go theorem

Let
\[
V=\mathbb F_2^7\oplus\mathbb F_2^7
\]
and let \(G=GL(3,2)\) act by the same induced permutation of the seven nonzero Fano labels in each channel. The doubled Hamming core \(D=\iota_2(H_7)\) is \(G\)-invariant.

### Theorem

There is no \(G\)-invariant binary \([14,6]\) linear code \(C\) containing \(D\). The conclusion does not require the minimum-distance-five condition.

### Proof

Assume such a \(C\) exists and set \(R=C^\perp\). Then
\[
\dim R=14-6=8,\qquad R\subseteq D^\perp.
\]
Since \(\dim D=4\), \(\dim D^\perp=10\), and
\[
\dim(D^\perp/R)=2.
\]

The group \(G=GL(3,2)\cong PSL(2,7)\) is simple of order \(168\). Its action on the two-dimensional quotient gives a homomorphism
\[
G\longrightarrow GL(2,2),
\]
where \(|GL(2,2)|=6\). A nontrivial homomorphism from a simple group is injective, which is impossible from a group of order \(168\) into one of order \(6\). Hence the action on \(D^\perp/R\) is trivial.

Therefore, for every \(g\in G\) and \(x\in D^\perp\),
\[
gx+x\in R.
\]
In particular, \(R\) must contain
\[
W_G=\langle gx+x:g\in G,\ x\in D^\perp\rangle.
\]

The exact GF(2) audit enumerates all 168 group elements and all \(2^{10}=1024\) vectors in \(D^\perp\), and computes
\[
\dim W_G=9.
\]
But \(\dim R=8\), a contradiction. \(\square\)

### Interpretation

The obstruction is sharply scoped:

- The three-axis space, the Fano evaluation map, the simplex code, and the Hamming diagonal core remain fully \(GL(3,2)\)-equivariant.
- The no-go theorem concerns a **single six-dimensional extension** containing the entire doubled Hamming core under the natural simultaneous action on the two channels.
- The distance-five property is not needed for the contradiction.
- The theorem does not rule out a larger ambient representation, additional channels, a smaller diagonal core, or an orbit-induced construction.

Thus the symmetry breaking occurs in the choice of the optimal extension, not in the underlying Fano geometry.

## 6. Restore symmetry by inducing over the 84-element orbit

For the explicit \([14,6,5]_2\) extension, canonical row-reduced parity-check-space comparison over all 168 elements of \(G\) gives
\[
|\operatorname{Orb}_G(C)|=84,\qquad
|\operatorname{Stab}_G(C)|=2.
\]
There are therefore 84 distinct transported codes \(gC\), each with parameters \([14,6,5]_2\) and each containing the same invariant diagonal core \(D\).

Index a direct sum by the orbit:
\[
\mathcal C_{\mathrm{orb}}
=\bigoplus_{C'\in\operatorname{Orb}_G(C)}C'
\subseteq
\bigoplus_{C'\in\operatorname{Orb}_G(C)}\mathbb F_2^{14}.
\]
The group permutes the 84 summands transitively and applies the corresponding Fano coordinate permutation within each summand. This defines a genuine action on the orbit-indexed ambient space and preserves \(\mathcal C_{\mathrm{orb}}\).

For a direct sum of linear codes, dimensions add and the minimum distance is the minimum of the component distances. Consequently
\[
\boxed{\mathcal C_{\mathrm{orb}}\text{ has parameters }[1176,504,5]_2.}
\]
It contains 84 copies of the doubled Hamming core.

This is an exact equivariant orbit lift. It is **not** claimed to be length-optimal, nor does it compress the original 84 branches into a smaller code. It trades ambient size for exact symmetry.

## 7. Consequences for a geometric neural network

The coding result gives a mathematically controlled way to separate invariant geometry from a local symmetry-breaking chart.

### 7.1 Geometric feature pipeline

A natural architecture can be organized as follows:

1. **Axis input:** represent the two hemispheric channels as \(E_L\oplus E_R\), retaining the \(X,Y,Z\) axis semantics.
2. **Mismatch/agreement:** compute the channel mismatch \(\delta(u_L,u_R)=u_L+u_R\) and diagonal features.
3. **Fano evaluation:** evaluate the three-axis state against the seven nonzero dual covectors. The Fano labels are structured measurements, not seven independently learned directions.
4. **Local distance-five chart:** use the explicit \([14,6,5]\) extension as one local coding chart. Its stabilizer is order two, so its orbit has 84 distinct charts.
5. **Orbit lift:** maintain one feature branch per orbit element, with \(GL(3,2)\) acting by permutation of the branch index and the corresponding within-branch Fano-coordinate permutation.
6. **Equivariant processing:** use shared parameters across orbit-related branches. Any pooling used to produce invariant outputs must be a genuine group-invariant operation on the learned real-valued features (for example, sum/mean over the finite orbit); do not assume that arbitrary binary averaging preserves code distance.

### 7.2 What is exact and what is an architecture proposal

**Exact mathematical facts**
- The Fano evaluation map is equivariant.
- The doubled Hamming core is invariant.
- No single \([14,6]\) extension containing that core is invariant under the specified action.
- The selected \([14,6,5]\) code has orbit size 84 and stabilizer order 2.
- The orbit-indexed direct sum is an invariant \([1176,504,5]\) code.

**Architecture proposal, not yet benchmarked**
- Implementing the 84 orbit components as tied neural branches.
- Designing a compact orbit aggregation that reduces memory and compute while retaining exact equivariance.
- Learning a real-valued feature map compatible with the finite Fano action.
- Comparing the orbit architecture with ordinary MLPs, permutation-equivariant networks, GNNs, and sheaf neural networks.

A neural implementation must preserve the group action by construction. A generic average of the 84 parity-check matrices, or an unproved parameter-sharing scheme, is not a substitute for the induced action. The binary direct-sum certificate establishes the algebraic object; it does not by itself establish predictive performance.

## 8. Kim Problem 6.31: threefold diagonal coherence

For \(s\) copies, define
\[
\iota_s(u)=(u,\ldots,u)\in\mathbb F_2^{sm}.
\]
If \(H=(H_0|\cdots|H_{s-1})\) is a parity-check matrix, then
\[
\Delta_m^{(s)}\subseteq\ker H
\iff H_0+\cdots+H_{s-1}=0.
\]
For minimum distance at least three, all \(sm\) parity-check columns must be distinct and nonzero. Thus the problem becomes a partition of selected nonzero syndrome vectors into \(m\) ordered zero-sum \(s\)-tuples, with the selected columns spanning the syndrome space.

For \(s=3\), a zero-sum triple of distinct nonzero vectors is exactly the set of nonzero vectors in a two-dimensional subspace, i.e. a projective line. Pairwise disjoint triples are therefore a partial line spread.

In \(\mathbb F_2^4\cong\mathbb F_4^2\), the five lines
\[
L_\infty=\{(0,y):y\in\mathbb F_4^\times\},\qquad
L_a=\{(x,ax):x\in\mathbb F_4^\times\}\quad(a\in\mathbb F_4)
\]
partition the 15 nonzero vectors. Selecting three, four, or five lines gives exact dimension-optimal codes:
\[
[9,5,3]_2,\qquad[12,8,3]_2,\qquad[15,11,3]_2.
\]
Their parity-check matrices have four rows, distinct nonzero columns, and block sum zero.

There is also a sharp obstruction at \((s,m)=(3,2)\). A full triple diagonal would require two disjoint zero-sum triples among the seven nonzero vectors of \(\mathbb F_2^3\). These are Fano lines, and every two Fano lines meet in one point. Hence no such pair exists, even though unrestricted \([6,3,3]_2\) codes exist.

**Status:** the displayed finite constructions and the Fano obstruction are proved/certified. A classification for arbitrary \(s,m\) remains open.

## 9. Kim Problem 6.32: q-ary diagonal coherence

For a parity-check matrix \(H=(A|B)\) over \(\mathbb F_q\), the diagonal preimage is
\[
T=\{u:(u,u)\in\ker H\}=\ker(A+B).
\]
For distance at least three, no two parity-check columns may be proportional. A maximal diagonal subcode of dimension \(m-1\) occurs precisely when
\[
A+B=v\lambda^T,
\]
with \(v\ne0\) and every coordinate \(\lambda_i\ne0\).

Writing the paired columns as \(a_i,b_i\), the relation
\[
a_i+b_i=\lambda_i v
\]
places their projective points on a common projective line through \([v]\). The selected projective points must be distinct and span the ambient projective space.

There are
\[
L=\frac{q^{r-1}-1}{q-1}
\]
projective lines through \([v]\), and each has \(q\) points other than \([v]\). Each line can support at most \(\lfloor q/2\rfloor\) disjoint pairs, giving the necessary capacity condition
\[
m\le\left\lfloor\frac q2\right\rfloor
\frac{q^{r-1}-1}{q-1}.
\]

For \(q=3,r=3\), there are four lines through \([v]\), each supporting at most one pair:
- \(m=4\): an exact ternary \([8,5,3]_3\) construction attains the maximal diagonal subcode.
- \(m=5\): the capacity bound rules out a maximal diagonal subcode in a ternary \([10,7,3]_3\) code, although unrestricted ternary \([10,7,3]_3\) codes exist.

For \(q\)-ary \(d\ge4\), additional short-dependency restrictions arise (projective cap-type conditions in the \(d=4\) case). A general classification remains open.

## 10. Consolidated evidence and status

| Statement | Status | Evidence / qualification |
|---|---|---|
| \(Q_6=E_L\oplus E_R\), three axes in two channels | **PROVED** | Direct linear-algebra definition |
| Diagonal is \(\ker\delta\), with dimension 3 | **PROVED** | \(\delta(u_L,u_R)=u_L+u_R\) |
| Seven Fano evaluation positions arise from \(E^*\setminus\{0\}\) | **PROVED** | Injective evaluation map |
| Simplex \([7,3,4]\) and Hamming dual \([7,4,3]\) | **PROVED** | Standard dual-code calculation |
| Explicit \([14,6,5]_2\) with doubled Hamming core | **EXACT_CERTIFICATE** | Explicit matrix, exhaustive GF(2) dependency audit |
| Dimension optimality of \([14,6,5]\) | **PROVED** | Residual-code argument + Hamming bound |
| No invariant \([14,6]\) containing the full doubled Hamming core | **PROVED + EXACT_CERTIFICATE** | Group-theoretic quotient argument; exact rank-nine difference span |
| Orbit size 84; stabilizer order 2 | **EXACT_CERTIFICATE** | Canonical RREF comparison over all 168 group elements |
| Orbit direct sum \([1176,504,5]_2\) and equivariance | **PROVED + EXACT_CERTIFICATE** | Direct-sum parameters and orbit action |
| Kim 6.31 displayed \(s=3\) constructions and \((3,2)\) obstruction | **PROVED + EXACT_CERTIFICATE** | Line-spread construction and Fano incidence |
| Kim 6.32 q-ary \(d=3\) projective-star characterization and ternary cases | **PROVED + EXACT_CERTIFICATE** | Projective argument and finite constructions |
| General Kim 6.30 for arbitrary \(m,d\) | **OPEN** | Only the stated finite cases are settled here |
| General Kim 6.31 for arbitrary \(s,m\) | **OPEN** | No full classification |
| q-ary Kim 6.32 for \(d\ge4\) | **OPEN** | Additional projective-dependency problem |
| Compact equivariant replacement below the 84-orbit lift | **OPEN** | Requires a new construction and proof |
| Neural-network performance of the orbit architecture | **OPEN / NOT BENCHMARKED** | Architecture proposal only |

## 11. Reproducibility map

Primary artifacts in this branch:

- [Axis-first Q6 note](AXIS_FIRST_Q6_THREE_AXES_TWO_CHANNELS.md)
- [Axis-first Fano lift to Kim \(m=7\)](AXIS_FIRST_FANO_LIFT_TO_KIM_M7.md)
- [BRIDGE-03A: Kim Problems 6.30–6.32](BRIDGE_03A_Q6_FANO_DIAGONAL_SOLUTIONS.md)
- [GL(3,2) no-go theorem and 84-orbit lift](Q6_KIM_GL3_EQUIVARIANT_NO_GO.md)
- [Main exact coding audit](../../scripts/audits/q6_kim_open_problems_30_32.py)
- [Equivariance/no-go audit](../../scripts/audits/q6_kim_gl3_equivariant_no_go.py)
- [Main machine-readable certificate](../../certificates/Q6_KIM_OPEN_PROBLEMS_30_32.json)
- [No-go/orbit machine-readable certificate](../../certificates/Q6_KIM_GL3_EQUIVARIANT_NO_GO.json)
- [Main coding tests](../../tests/test_q6_kim_open_problems_30_32.py)
- [No-go/orbit tests](../../tests/test_q6_kim_gl3_equivariant_no_go.py)

Reproduce the exact audits from the repository root:
\`\`\`bash
python scripts/audits/q6_kim_open_problems_30_32.py
python scripts/audits/q6_kim_gl3_equivariant_no_go.py
python -m pytest -q tests/test_q6_kim_open_problems_30_32.py tests/test_q6_kim_gl3_equivariant_no_go.py
\`\`\`

The two GitHub Actions workflows attached to commit \`4d761204481e244800cd482af3a5d08ee11d8af7\` completed successfully:
- [BBGN focused reproducibility — run 53038833419](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53038833419): success.
- [Q6 PR12–PR16–PR17 Bridge Audit — run 53038833452](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53038833452): success.

These results validate the repository checks on that commit. Any later change to this note or related source files must be validated on its new commit before claiming that the updated head is green.

## 12. Research programme: next mathematically meaningful steps

1. **Compact orbit representation.** Determine whether the 84 orbit branches admit a smaller faithful or sufficient induced representation while preserving the exact action and the required local distance guarantees. Do not assume that averaging parity-check matrices preserves rank, distance, or diagonal intersection.
2. **Alternative equivariant trade-offs.** Search for invariant codes with a smaller diagonal core, more than two channels, or different dimension/distance parameters. State the trade-off explicitly.
3. **Equivariant neural layer.** Implement the orbit-indexed branch action first; only then test parameter tying and invariant pooling. Prove equivariance algebraically before benchmarking.
4. **Benchmark protocol.** Compare against MLP, permutation-equivariant, GNN, and sheaf-based baselines on controlled tasks with identical data splits, parameter budgets, and reproducible seeds.
5. **General coding questions.** Extend the finite-geometric methods to arbitrary \(m,d,s,q\), keeping proved cases separate from conjectural patterns.

## References

1. J.-L. Kim, *Extremal diagonal-coherent binary codes: shortened Hamming cores, deep holes, and the 64 I-Ching hexagrams*, arXiv:2610.33676v1 (2026), especially Proposition 6.2 and Problems 6.30–6.32: https://arxiv.org/abs/2610.33676
2. W. C. Huffman and V. Pless, *Fundamentals of Error-Correcting Codes*, Cambridge University Press, 2003.
3. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, https://www.codetables.de/

---

**Final scope statement.** The completed result is not “Q6 solves all of Kim's open problems.” The precise result is: the three-axis/two-channel geometry canonically generates the Fano evaluation core; the first \\(d=5,m=7\\) binary case has an explicit dimension-optimal \\[14,6,5\\]_2 solution; no invariant dimension-six extension can contain the full core; and a compact same-length invariant \\[14,5,6\\]_2 extension does exist. The 84-orbit lift is an additional induced construction. General Kim classifications and neural performance remain open.

## 13. Compact same-length equivariant extension: \\[14,5,6\\]_2

The dimension-six no-go theorem does not prevent a same-length equivariant code of dimension five. In fact, it has a simple geometric form. Let \\(\\mathbf 1=(1,1,1,1,1,1,1)\\). Since the sum of all seven nonzero Fano vectors is zero, \\(\\mathbf 1\\in H_7\\). Then
\\[
C_{\\rm inv}=D+\\langle(0,\\mathbf 1)\\rangle
=\\{(u,u+\\varepsilon\\mathbf 1):u\\in H_7,\\ \varepsilon\\in\\mathbb F_2\\}.
\\]
Every Fano permutation preserves \\(H_7\\) and fixes \\(\\mathbf 1\\), so this extension is fully equivariant. It adds one dimension to the doubled Hamming core. Words in the original diagonal summand have weight at least six; words in the new coset have weight exactly seven because the two blocks are complementary. The diagonal intersection remains exactly \\(D\\). The independent group-difference audit also recovers this code as \\(W_G^\\perp\\), with \\(\\dim W_G=9\\).

Thus
\\[
\\boxed{C_{\\rm inv}=[14,5,6]_2,\\qquad C_{\\rm inv}\\cap\\Delta_7=D.}
\\]
This is the compact equivariant extension sought: it retains length 14 and the complete core, while trading one dimension relative to the non-equivariant optimal \\[14,6,5\\]_2 chart. The minimum distance increases from five to six.

The exact parity-check and generator matrices, proof, and audit are in [Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.md](Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.md), with reproducible code at [q6_kim_compact_equivariant_extension.py](../../scripts/audits/q6_kim_compact_equivariant_extension.py) and machine-readable output at [Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.json](../../certificates/Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.json).

The orbit-induced \\[1176,504,5\\]_2 construction remains valid, but is no longer the smallest same-length route to full equivariance. Neural performance remains OPEN and must be benchmarked separately.

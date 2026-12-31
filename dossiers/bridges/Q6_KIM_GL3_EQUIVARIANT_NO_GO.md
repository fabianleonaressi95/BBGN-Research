# Q6 / Kim — No-go theorem for a fully GL(3,2)-equivariant [14,6,5] Fano lift

**Repository:** fabianleonaressi95/BBGN-Research  
**Branch:** research/q6-kim-open-problems-30-32  
**Companion audit:** \`scripts/audits/q6_kim_gl3_equivariant_no_go.py\`  
**Test:** \`tests/test_q6_kim_gl3_equivariant_no_go.py\`  
**Certificate:** \`certificates/Q6_KIM_GL3_EQUIVARIANT_NO_GO.json\`

## The result

Let \(V=\mathbb F_2^7\oplus\mathbb F_2^7\), with \(GL(3,2)\) acting by the same permutation of the seven nonzero Fano labels in each block. Let
\[
D=\{(u,u):u\in H_7\},\qquad H_7=[7,4,3]_2.
\]

There is **no** \(GL(3,2)\)-invariant binary \([14,6]\) linear code \(C\) containing \(D\). In particular, the dimension-optimal \([14,6,5]\) code in BRIDGE-03A cannot be made fully equivariant under this natural simultaneous two-channel action while retaining its full diagonal Hamming core.

This is stronger than a failure of the specific parity-check matrix: it rules out every code with those dimension and diagonal-containment properties.

## Proof

Assume such a \(C\) exists and put \(R=C^\perp\). Then
\[
\dim R=14-6=8,\qquad R\subseteq D^\perp.
\]
Since \(\dim D=4\), we have \(\dim D^\perp=10\), and hence
\[
\dim(D^\perp/R)=2.
\]

The group \(G=GL(3,2)\cong PSL(2,7)\) is simple of order \(168\). Its action on the two-dimensional quotient \(D^\perp/R\) gives a homomorphism
\[
G\longrightarrow GL(2,2),
\]
where \(|GL(2,2)|=6\). A nontrivial homomorphism from a simple group is injective, which is impossible from a group of order \(168\) into one of order \(6\). Therefore the action on \(D^\perp/R\) must be trivial.

It follows that for every \(g\in G\) and \(x\in D^\perp\),
\[
g x+x\in R.
\]
Thus \(R\) must contain the span
\[
W_G=\left\langle gx+x:\ g\in G,\ x\in D^\perp\right\rangle.
\]

An exact enumeration over \(GF(2)\), included in the companion audit, gives
\[
\dim D^\perp=10,\qquad \dim W_G=9.
\]
But \(\dim R=8\), a contradiction. Hence no such invariant code \(C\) exists. \(\square\)

## Exact finite certificate

The audit enumerates all \(168\) invertible \(3\times3\) binary matrices, constructs their induced permutations of the seven nonzero Fano labels, enumerates all \(2^{10}\) vectors of \(D^\perp\), and computes the binary rank of all differences \(gx+x\). It returns rank \(9\), so the coinvariant quotient has dimension \(10-9=1\).

This is a finite exact calculation, not floating-point evidence. The test asserts the group order, the dimension of \(D^\perp\), and the rank-nine obstruction.

## Consequences for the geometric programme

1. **Keep the canonical seed equivariant.** The three-axis space, its seven dual-Fano evaluation labels, the simplex code, and the Hamming diagonal core retain their natural \(GL(3,2)\) symmetry.
2. **Do not demand impossible symmetry of the single extension.** A single dimension-optimal \([14,6,5]\) extension containing the full diagonal core must break some of that \(GL(3,2)\) symmetry.
3. **Use an orbit or induced construction for a symmetric architecture.** One can take the orbit of the asymmetric extension under \(GL(3,2)\), or build a direct sum/induced module from that orbit. The resulting larger object can carry a genuine group action, although its length, dimension, and distance must be recalculated; it is not automatically another optimal \([14,6,5]\) code.
4. **For a geometric neural network, separate invariant core from symmetry-breaking lift.** The Fano core can provide equivariant features. The distance-five extension can be treated as a learned or selected local chart, with the orbit of equivalent charts used to restore equivariance at the architecture level.

## Scope and caveats

- The no-go theorem assumes the natural action that permutes the seven Fano coordinate labels in the same way in both channels.
- It rules out an invariant six-dimensional code containing the complete doubled Hamming core; the distance-five condition is not needed for the contradiction.
- It does not rule out equivariant codes with a smaller diagonal core, a larger ambient representation, additional channels, or a larger direct-sum/orbit construction.
- It does not say that the Fano geometry itself loses symmetry. The obstruction occurs only when one asks for this particular dimension-six extension.

**Status:** PROVED group-theoretic implication, supported by an EXACT_CERTIFICATE for the rank-nine coinvariant calculation.


## An equivariant replacement: the 84-element orbit lift

The no-go result concerns a single 14-coordinate extension. It does not prevent restoring the symmetry by inducing the extension over its group orbit.

For the explicit parity-check matrix in BRIDGE-03A, an exact row-space comparison over all \(168\) group elements gives:
\[
|\operatorname{Orb}_G(C)|=84,\qquad |\operatorname{Stab}_G(C)|=2.
\]
Thus there are 84 distinct transported codes \(gC\), all with parameters \([14,6,5]_2\), and all containing the same invariant diagonal core \(D\).

Form the direct sum over this orbit:
\[
\mathcal C_{\mathrm{orb}}=\bigoplus_{gC\in\operatorname{Orb}_G(C)}gC
\subseteq \bigoplus_{gC\in\operatorname{Orb}_G(C)}\mathbb F_2^{14}.
\]
The group permutes the 84 summands transitively and applies the corresponding Fano coordinate permutation inside each summand. Hence \(\mathcal C_{\mathrm{orb}}\) is genuinely \(G\)-invariant. Since this is a direct sum of 84 copies of codes with minimum distance five,
\[
\boxed{\mathcal C_{\mathrm{orb}}\text{ has parameters }[1176,504,5]_2.}
\]
It contains 84 copies of the doubled Hamming core. This gives a concrete symmetry-restored replacement, at the cost of increasing the ambient length from 14 to 1176.

The orbit size and stabilizer are checked by canonical row-reduced parity-check spaces in the companion exact audit. The direct-sum parameters then follow algebraically. This construction is not claimed to be length-optimal; it is an explicit equivariant architecture suitable as a starting point for an orbit-aggregated geometric neural layer.


# GEOM-BB-13D — The Fano six-representation does not lift to Spin(6)

## Result

**THE CENTRAL DOUBLE COVER IS NON-SPLIT.** The faithful representation
\[
\rho_6:GL(3,2)\longrightarrow SO(6)
\]
constructed in GEOM-BB-13C has no homomorphic lift
\[
\widetilde\rho_6:GL(3,2)\longrightarrow Spin(6)
\]
through the standard double covering \(Spin(6)\to SO(6)\).

The obstruction is already detected by any involution in \(GL(3,2)\); no full cohomology computation is needed.

## Exact obstruction

Let \(g\in GL(3,2)\) be an involution other than the identity. As a permutation of the seven nonzero vectors of \(\mathbb F_2^3\), it has cycle type
\[
1^3 2^2.
\]
The six-dimensional point-augmentation representation is the permutation representation with its invariant constant line removed. Therefore
\[
\operatorname{tr}(\rho_6(g))=3-1=2.
\]
Since \(\rho_6(g)\) is orthogonal and \(g^2=1\), its eigenvalues are \(\pm1\). In dimension six, trace two forces multiplicities
\[
m_{+1}=4,\qquad m_{-1}=2.
\]
Thus \(\rho_6(g)\) is a rotation by \(\pi\) in one two-plane and the identity on its orthogonal four-plane.

For an orthonormal basis \(e_1,\ldots,e_6\) adapted to that plane, a Spin lift is, up to sign,
\[
s=e_1e_2\in Spin(6)\subset Cl_6.
\]
With the Euclidean Clifford convention \(e_i^2=-1\) for Spin (equivalently, use the corresponding convention-adjusted bivector), its square is
\[
s^2=-1.
\]
The two preimages are \(s\) and \(-s\), and both square to the nontrivial central element \(-1\). Hence **neither preimage has order two**.

If a group homomorphism \(\widetilde\rho_6\) existed, an involution \(g\) would have to map to an element satisfying
\[
\widetilde\rho_6(g)^2=\widetilde\rho_6(g^2)=1,
\]
contradicting the square \(-1\) of either Spin preimage. This proves non-splitting.

## Exact group consequence

The full inverse image
\[
\widehat G=\pi^{-1}(\rho_6(GL(3,2)))\subset Spin(6)
\]
has order \(336\) and fits into the non-split central extension
\[
1\to C_2\to\widehat G\to GL(3,2)\to1.
\]
It is this double cover—not \(GL(3,2)\) itself—that acts linearly on the Spin(6) spinor module. Under \(Spin(6)\cong SU(4)\), a chiral spinor module has complex dimension four; the central element \(-1\) acts as \(-I_4\). Thus the Fano six-space action has a natural **binary lift on spinors**, but not an ordinary \(GL(3,2)\)-action obtained by choosing lifts compatibly.

## Reproducible finite audit

The companion standard-library audit enumerates all 168 invertible matrices over \(\mathbb F_2\), constructs their permutations on the seven nonzero vectors, and verifies:

- exactly 21 nonidentity involutions;
- each involution fixes exactly three of the seven points;
- each induced six-dimensional augmentation action has trace two;
- the resulting Spin obstruction is uniform across all 21 involutions.

This is an exact finite certificate for the obstruction argument. It does not numerically construct Spin matrices and does not claim a full classification of \(\widehat G\) up to isomorphism.

## Status

- **PROVED:** no homomorphic lift \(GL(3,2)\to Spin(6)\) exists for the GEOM-BB-13C six-dimensional representation.
- **PROVED:** the pulled-back Spin double cover is non-split and has order 336.
- **PROVED:** the double cover, rather than the quotient group, acts on the spinor module.
- **OPEN:** identify \(\widehat G\) with a standard named presentation and determine its precise relation to the Schur cover of \(PSL(2,7)\).
- **OPEN:** compute the restriction/decomposition of the two chiral four-dimensional spinor representations to \(\widehat G\), and connect this action to the quaternionic \(Sp(1)\) fibres and Maxwell helicity.

## Literature context

The standard double covering \(Spin(n)\to SO(n)\), its Clifford construction, and the spinor representations are treated in standard Clifford/Spin references. The group \(GL(3,2)\cong PSL(2,7)\) has order 168 and its six-dimensional augmentation representation is real and irreducible; the present obstruction uses only its elementary action on the Fano points, so it is independent of character-table conventions.

References:
- J. F. Morales, *Majorana Spinors*, lecture notes: https://webhomes.maths.ed.ac.uk/~jmf/Teaching/Lectures/Majorana.pdf
- *Spin group*, overview of the Clifford double cover: https://en.wikipedia.org/wiki/Spin_group
- Groups for Physics, *PSL(2,7)*: https://groups.qft.org/atlas/groups/psl-2-7/

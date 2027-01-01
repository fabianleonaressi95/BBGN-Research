# GEOM-BB-13A — Exact local Fano–C3 augmentation-ideal intertwiner

**Parent:** GEOM-BB-13 / PR #115.  
**Dependency:** Q6–Fano local trifase (PR #113) and Heawood transport/holonomy (PR #114).  
**Status:** EXACT_CERTIFICATE for the local representation and the orientation obstruction.  
**Question:** Can the balanced ideal of the real regular representation of C3 be identified with the local three-phase plane on each Fano line without imposing a global arbitrary colouring?

## 1. The correct object is a family of local modules

Let \(V=\mathbb F_2^3\setminus\{0\}\). The seven Fano lines are
\[
\mathcal L=\{\{a,b,a+b\}:a,b\in V,\ a\ne b\}.
\]
For each line \(L\in\mathcal L\), define its permutation module and augmentation ideal
\[
\mathbb R[L]=\bigoplus_{p\in L}\mathbb R e_p,\qquad
E_L=\left\{\sum_{p\in L}x_pe_p:\sum_{p\in L}x_p=0\right\}.
\]
Then \(\dim_\mathbb R E_L=2\). This is the intrinsic local phase plane: it is defined by the three incidence points of \(L\), without selecting global colours on the seven Fano points.

The centred point vectors
\[
u_p=e_p-\frac13\sum_{q\in L}e_q
\]
satisfy
\[
\sum_{p\in L}u_p=0,\qquad
\langle u_p,u_p\rangle=\frac23,\qquad
\langle u_p,u_q\rangle=-\frac13\quad(p\ne q).
\]
Thus the three points determine the exact equilateral \(120^\circ\) frame already certified in PR #113.

## 2. Relation to the real group algebra R[C3]

Let \(C_3=\langle r\mid r^3=1\rangle\) and
\[
A=\mathbb R[C_3],\quad
e_{\mathrm{triv}}=\frac{1+r+r^2}{3},\quad
I=(1-e_{\mathrm{triv}})A.
\]
The augmentation ideal \(I\) is two-dimensional. Its natural inner product is inherited from the orthonormal group basis \((1,r,r^2)\).

Choose, temporarily, a cyclic ordering \(\phi:\{0,1,2\}\to L\). The linear map
\[
\Phi_\phi:I\to E_L,\qquad
r^j-e_{\mathrm{triv}}\longmapsto
u_{\phi(j)}
\]
is an isometry, since the Gram matrices on both sides have diagonal \(2/3\) and off-diagonal \(-1/3\). It intertwines the regular \(C_3\) action on \(I\) with the cyclic permutation of the three points of \(L\):
\[
\Phi_\phi\,\rho_I(r)=\rho_L(r)\,\Phi_\phi.
\]
This is an exact local intertwiner, not a dimension-counting analogy.

There is also a choice-free formulation. The full symmetric group \(S_3\) acts on \(\mathbb R[L]\) by permuting the three points and preserves \(E_L\). The alternating subgroup \(A_3\cong C_3\) is the unique subgroup of order three in \(S_3\), so the local C3 *subgroup* is canonical. What is not canonical is a preferred generator \(r\) versus \(r^{-1}\), equivalently a preferred orientation/complex structure \(J\) versus \(-J\) on the phase plane.

## 3. Equivariance under the full Fano group: what holds and what fails

The full automorphism group \(G=GL(3,2)\), of order 168, acts on Fano lines and transports the fibres:
\[
g:E_L\longrightarrow E_{gL},\qquad e_p\longmapsto e_{gp}.
\]
This action is canonical and equivariant. It preserves the inner products and the centred triples.

Fix one line \(L_0\). Its stabilizer in \(GL(3,2)\) has order 24 and its induced action on the three points of \(L_0\) is the full \(S_3\). Therefore it contains odd permutations, which reverse either chosen cyclic orientation. A \(GL(3,2)\)-equivariant selection of one of the two cyclic orientations on every Fano line would in particular select an orientation of \(L_0\) fixed by its full \(S_3\) stabilizer. No such orientation exists.

Consequently the exact result is:

- **PROVED:** the seven local phase planes \(E_L\) form a canonical \(GL(3,2)\)-equivariant rank-two real vector bundle over the seven Fano lines.
- **PROVED:** each fibre carries a canonical local \(C_3=A_3\) subgroup action.
- **EXACT_CERTIFICATE:** after choosing either local cyclic orientation, \(I\cong E_L\) isometrically and \(C_3\)-equivariantly.
- **IMPOSSIBLE:** a \(GL(3,2)\)-equivariant choice of one generator/orientation on every line.
- **OPEN:** a geometric transport/connection between different fibres compatible with the Vesica, torus rotation system, and BBGN/Cartan data.

This resolves the apparent tension between PR #113 and PR #114: the equilateral *unoriented* frame is fully equivariant; a globally coherent *oriented* cyclic frame is not.

## 4. Explicit group-theoretic certificate

The accompanying standard-library audit enumerates all \(168\) invertible binary \(3\times3\) matrices. It checks:
1. the seven Fano lines and transitive line orbit;
2. the stabilizer of a fixed line has order \(24\);
3. its induced permutation group on that line has all six elements of \(S_3\);
4. odd permutations occur and reverse the two cyclic orientations;
5. the local frame Gram matrix is exactly the \(120^\circ\) Gram matrix.

No floating-point calculations are used.

## 5. Relation to the six-dimensional two-copy construction

The local theorem gives one two-dimensional phase fibre \(E_L\) for each Fano line; it does **not** identify \(I\oplus I\) with the six Q6 axes. A possible six-dimensional carrier must specify which three local phase fibres or which two global channels are being assembled, together with the induced group action and inner product. The selection must be geometrically or representation-theoretically canonical; choosing three lines merely to obtain dimension six would be arbitrary.

In particular, this result is not yet a lift to \(\mathrm{Cl}(6)\), a Maxwell helicity intertwiner, or a quaternionic \(Sp(1)\) connection.

## 6. Claim ledger

| Claim | Status |
|---|---|
| \(\dim E_L=2\) for every Fano line | PROVED |
| Local centred frame is equilateral at \(120^\circ\) | EXACT_CERTIFICATE |
| \(I\cong E_L\) as an isometric \(C_3\)-module after a local cyclic ordering | EXACT_CERTIFICATE |
| Local \(C_3=A_3\) subgroup is canonical | PROVED |
| Full \(GL(3,2)\) transports the family \(E_L\) equivariantly | PROVED |
| Global \(GL(3,2)\)-equivariant cyclic orientation exists | IMPOSSIBLE |
| Canonical connection between different Fano-line fibres | OPEN |
| Canonical assembly into six Q6 axes / \(\mathrm{Cl}(6)\) | OPEN |
| Maxwell/quaternionic/Majorana physical intertwiner | OPEN |

## 7. References

- J. W. P. Hirschfeld, *Projective Geometries over Finite Fields*, 2nd ed., Oxford University Press, 1998 — projective plane \(PG(2,2)\), Fano plane and collineation group.
- D. R. Hughes and F. C. Piper, *Projective Planes*, Springer, 1973 — incidence geometry and automorphism groups.
- A. T. White, *Graphs, Groups and Surfaces*, North-Holland, 1973 — rotation systems and graph embeddings.
- J. L. Gross and T. W. Tucker, *Topological Graph Theory*, Wiley, 1987 — combinatorial embeddings and dual maps.
- The exact local frame and Q6 spectral context are recorded in [PR #113](https://github.com/fabianleonaressi95/BBGN-Research/pull/113); the transport and orientation obstruction are in [PR #114](https://github.com/fabianleonaressi95/BBGN-Research/pull/114).

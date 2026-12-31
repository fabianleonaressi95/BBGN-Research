# PART XVII-H — Singer action does not preserve the halved-Q6 simplicial carrier

**Status:** `EXACT_CERTIFICATE` for the specified contragredient action and the standard halved-Q6 carrier.

## 1. Why this check is necessary

Part XVII-C through XVII-F use the halved 6-cube: its vertices are the 32 even-parity states in \\(\mathbb F_2^6\\), and two vertices are adjacent exactly when their Hamming distance is two. Its clique complex supplies the triangles and tetrahedra used by the B7 embedding and relative 3-ball.

Part XVII-B uses the natural Singer action on
\\[
V\oplus V^*,\qquad (v,\varphi)\longmapsto(Sv,S^{-T}\varphi),
\\]
with the first three bits encoding \\(v\\) and the last three encoding \\(\varphi\\).

These are both legitimate constructions, but they do not automatically share a symmetry.

## 2. Exact counterexample

Use the bit encoding \\(v+8\varphi\\). The two states
\\[
x=000000,\qquad y=000110
\\]
both have even parity and Hamming distance two, so they form an edge of the halved Q6 graph.

Under the specified Singer generator,
\\[
S(110)=111,\qquad S^{-T}(000)=000,
\\]
and therefore
\\[
x\longmapsto000000,\qquad y\longmapsto000111.
\\]
The image of \\(y\\) has odd parity, and the image pair has Hamming distance three. Thus the action does not preserve even-parity vertices and cannot be an automorphism of the halved-Q6 graph or its clique complex.

## 3. Exhaustive finite counts

The companion standard-library audit checks all 32 even states and all 240 halved-Q6 edges:

- only 16 of the 32 even states are sent to even states;
- 96 of the 240 edges retain Hamming distance two in the ambient cube, but only 48 have both image endpoints even and therefore remain edges of the halved graph;
- the explicit edge above already disproves graph invariance.

The counts are for the fixed coordinate encoding and the specified contragredient Singer generator; they are not claims about every possible encoding or every alternative ambient action.

## 4. Consequences for the carrier problem

- **EXACT_CERTIFICATE:** the Part XVII-B Singer action on \\(V\oplus V^*\\) is not an automorphism of the Part XVII-C/F halved-Q6 carrier.
- **Therefore:** taking Singer orbit-closures of the seven tetrahedra does not, by itself, define a simplicial action on the existing halved-Q6 clique complex.
- **OPEN:** construct a different Singer-invariant simplicial carrier or a different ambient simplicial action, then test whether the B7 relative fundamental class survives.
- **Not ruled out:** a larger carrier built from complete Singer orbits, an alternative C7-equivariant simplicial complex, or a chain-level correspondence that does not require Singer to preserve the standard halved-cube adjacency.

This result complements Part XVII-G. Part XVII-G rules out a nine-state invariant vertex set; Part XVII-H shows that the specified Singer action also fails to preserve the simplicial geometry in which the current nine-vertex ball sits.

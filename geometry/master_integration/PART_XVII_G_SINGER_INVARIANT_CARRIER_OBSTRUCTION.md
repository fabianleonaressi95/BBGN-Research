# PART XVII-G — Exact obstruction to a Singer-invariant 9-vertex B7 carrier

**Branch:** `research/master-q6-majorana-psu-mobius-integration`  
**Status:** `PROVED` for the specified Singer action on (V\oplus V^*); this is a finite representation-theoretic obstruction, not a universal no-go for other actions or larger carriers.

## 1. Setting

Let (V=\mathbb F_2^3), let (S\in GL(3,2)) be the order-seven Singer generator from Part XVII-B, and let it act contragrediently on
\[
Q_6=V\oplus V^*,\qquad (v,\varphi)\longmapsto(Sv,S^{-T}\varphi).
\]
The Part XVII-F carrier is the join 3-ball (B=[a,b]*C_7), with nine vertices: two apices and seven equatorial vertices. Its explicit Q6 image has nine distinct states, including the zero state.

## 2. Fixed-point structure of the Singer action

Since (C_7=\langle S\rangle) has prime order seven, every nonidentity element is a generator. The Singer action on (V\setminus\{0\}) is regular: no nonidentity power fixes a nonzero vector. The dual action on (V^*\setminus\{0\}) is likewise regular. Consequently, if
\[
(S^k v,S^{-Tk}\varphi)=(v,\varphi),\quad k\not\equiv0\pmod7,
\]
then (v=0) and (\varphi=0). Thus the action on (V\oplus V^*) has exactly one fixed state, ((0,0)), and every other state lies in an orbit of size seven.

## 3. Cardinality obstruction

Any subset of (V\oplus V^*) invariant under this (C_7)-action is a disjoint union of the singleton fixed orbit and seven-element orbits. Its cardinality must therefore be
\[
|A|=\epsilon+7m,\qquad \epsilon\in\{0,1\},\quad m\in\mathbb Z_{\ge0}.
\]
In particular, no invariant subset can have nine elements, because (9\not\equiv0,1\pmod7).

The Part XVII-F carrier has exactly nine vertices. Therefore its vertex image cannot be setwise invariant under the specified Singer action. This strengthens the earlier fixed-apex mismatch: even abandoning vertex-by-vertex equivariance, the entire nine-state carrier cannot be Singer-invariant as a set.

## 4. Consequences and limits

- **PROVED:** no setwise Singer-invariant nine-vertex carrier exists in (V\oplus V^*) for this action.
- **PROVED:** no injective C7-equivariant vertex map from the standard B7 rotation action (two fixed apices) into this Q6 action (one fixed state) exists.
- **OPEN:** a larger Singer-invariant carrier, a non-equivariant embedding with equivariant correspondence at chain/homology level, a different C7 action on the ambient states, or a relative construction using a union of complete Singer orbits.
- **Not ruled out:** a B7 relative fundamental class in a larger invariant carrier, or a Fano-labelled carrier whose labels are not required to be preserved by Singer.

This result does not invalidate the Part XVII-F relative 3-ball. It says precisely that the nine-vertex ball cannot itself carry the requested Singer symmetry under the already specified (V\oplus V^*) action.

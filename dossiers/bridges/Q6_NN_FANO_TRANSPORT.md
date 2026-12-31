# Q6-NN-FANO-02 — Six-direction finite differences with flat Fano transport

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Depends on:** Q6-SYM-01 and Q6-NN-FANO-01.  
**Status:** exact finite symmetry statement **PROVED / EXACT_CERTIFICATE**; predictive utility **OPEN**.

## 1. Geometric data

The base graph is the six-cube
\[
Q_6=\mathbb F_2^3\oplus\mathbb F_2^3,
\]
with the three named Cartesian axes X (East–West), Y (North–South), Z (Zenith–Nadir) in two hemispheric channels L/R. Its 64 vertices have six labelled edge directions.

Each vertex carries a fourteen-component fibre in the canonical paired Fano frame: seven nonzero covectors in each hemisphere. The fibre frame is global and fixed, not independently re-estimated at each vertex.

## 2. Covariant finite difference

For a section \(f:Q_6\to\mathbb R^{14}\), define the six oriented edge differences
\[
(\nabla_k f)(q)=P_{q\leftarrow q+e_k}f(q+e_k)-f(q).
\]
Because every vertex uses the same canonical Fano frame, the edge transport is exactly
\[
P_{q\leftarrow q+e_k}=I_{14}.
\]
The isotropic covariant divergence used by the block is
\[
(\mathcal L f)(q)=\frac16\sum_{k=1}^{6}
\bigl(f(q+e_k)-f(q)\bigr).
\]
This is the normalized six-direction graph Laplacian with the sign convention above (it is non-positive semidefinite). No edge-specific learned matrix is inserted.

The block applies the previously proved four-orbit Fano intertwiner to
\[
f(q)+\lambda(\mathcal L f)(q).
\]
The four orbit weights and shared bias are unchanged; \(\lambda\) controls the finite-difference contribution. The optional PyTorch implementation `Q6FanoTransportBlock` accepts tensors of shape `(...,64,14)`, learns this one shared scalar \(\lambda\), and reuses `FanoEquivariantLinear`; all six edge transports remain fixed identities.

## 3. Exact symmetry scope

The named-frame subgroup is \(S_3\times C_2\): simultaneous permutations of the three named axes in both hemispheres, and global L/R exchange. It has order 12. The six edge directions are permuted by this subgroup, while the paired Fano fibre coordinates transform by the induced covector permutation and channel exchange.

Since the sum over all six edge directions is invariant under their permutation, and the four-orbit Fano map commutes with the induced Fano action, the complete block intertwines this group. The audit exhausts all 12 transformations and checks all \(64\times14\) output scalars for each.

**Scope boundary:** this six-labelled-direction operator is not claimed to intertwine the full \(GL(3,2)\) action. A general element of \(GL(3,2)\) mixes basis directions by XOR combinations; it does not merely permute the six coordinate edges. The full Fano feature layer retains its separate diagonal-\(GL(3,2)\times C_2\) certificate.

## 4. Interpretation for the network

This is the first principled bridge between:
- the oriented three-axis/two-channel Q6 graph;
- six labelled finite differences;
- a fixed, flat Fano feature bundle;
- a symmetry-constrained learned Fano map.

The transport is identity because the chosen frame is global. A nontrivial connection or holonomy would require independently specified geometric data; it must not be manufactured as six arbitrary trainable matrices.

The block is a finite-graph geometric layer, not yet a demonstrated improvement on NN-BB-03 or on real binocular stereo. A controlled predictive benchmark must use identical splits, masks, seeds, parameter accounting, and constant/isotropic/anisotropic baselines. Continuous image-to-Q6 adaptation remains separate and open.

## 5. Reproduction

```bash
python -m unittest discover -s tests -p 'test_q6_fano_transport.py' -v
python -m neural_network.q6_fano_transport
```

The algebraic operator and exhaustive audit use only the Python standard library. The differentiable `Q6FanoTransportBlock` additionally requires PyTorch. Its tensor-level equivariance and gradient checks are included in the dedicated CPU-PyTorch workflow. Exact equivariance is distinct from empirical predictive utility.

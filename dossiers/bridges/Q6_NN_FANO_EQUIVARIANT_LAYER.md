# Q6-NN-FANO-01 — Fixed Fano lift and exact equivariant feature layer

**Repository:** \`fabianleonaressi95/BBGN-Research\`  
**Depends on:** [Q6-SYM-01 / Q6-LIFT-02](Q6_SYM_01_CANONICAL_FANO_LIFT.md)  
**Purpose:** turn the canonical Q6/Fano representation into a usable neural feature block without introducing arbitrary coordinate mixing.

## 1. Fixed input lift

For a binary Q6 state
\[
q=(u_L,u_R)\in\mathbb F_2^3\oplus\mathbb F_2^3,
\]
the encoder uses the exact Fano evaluation map
\[
J(q)=(\sigma(u_L),\sigma(u_R)),\qquad
\sigma(u)_\phi=\phi(u),\quad \phi\in(\mathbb F_2^3)^*\setminus\{0\}.
\]
It is a fixed lookup table of 64 states by 14 Fano features. It has no trainable parameters and does not fit a projection from data.

The table is built in the existing Q6 graph module's interleaved order
\[
(x_L,x_R,y_L,y_R,z_L,z_R)
\]
and converted explicitly to channel order before evaluation. For a probability vector over the 64 discrete Q6 states, the encoder also supports the expected Fano feature vector by multiplying the state distribution by the fixed table.

## 2. The exact four-orbit intertwiner

On the fourteen real-valued Fano features, consider the action of
\[
G_\Delta=\operatorname{diag}(GL(3,2))\times C_2,
\]
where the GL action simultaneously permutes the seven Fano covectors in both channels and \(C_2\) exchanges channels.

The group is transitive on Fano points and on ordered pairs of distinct Fano points. Therefore the ordered pairs of input/output feature coordinates have exactly four orbits:

1. same channel, same Fano point;
2. same channel, different Fano point;
3. opposite channel, same Fano point;
4. opposite channel, different Fano point.

Consequently the most general linear map commuting with this permutation representation has four scalar orbit weights (plus one shared bias):
\[
\begin{aligned}
y_{c,p}={}&a\,x_{c,p}
+b\sum_{q\ne p}x_{c,q}\\
&+c\,x_{1-c,p}
+d\sum_{q\ne p}x_{1-c,q}
+\beta.
\end{aligned}
\]
This is an exact equivariant linear layer with five trainable scalar parameters. A pointwise nonlinearity such as GELU preserves permutation equivariance.

This layer intentionally preserves the coupled diagonal-stabilizer symmetry, not the larger independent \(GL(3,2)\times GL(3,2)\) action: matching the same Fano label across channels is meaningful only when the two blocks use the same basis change.

## 3. What is proved

For every \(g\in GL(3,2)\) and channel swap \(\tau^\epsilon\),
\[
F\bigl(\rho(g,\tau^\epsilon)x\bigr)
=
\rho(g,\tau^\epsilon)F(x).
\]
The standard-library audit tests the four-orbit formula for all 168 group elements and both channel-swap choices on an asymmetric feature vector. The PyTorch module implements the same formula using tensor operations and remains differentiable with respect to its five parameters.

The fixed encoder and the real-valued layer have distinct mathematical roles:
- the encoder is the exact binary Fano evaluation map;
- the learned layer is a real linear intertwiner for the diagonal \(GL(3,2)\times C_2\) action.

No real-valued \(GL(3,2)\) representation is inferred by treating binary parity as ordinary real linearity.

## 4. Limits and next benchmark

This is a reusable geometric feature block, not yet a demonstrated improvement over the existing Q6 anisotropic model. The current NN-BB-03 benchmark showed that both previous learned models underperformed the constant baseline on held-out \(4^6\) patches. This new layer must be tested on the same split and seeds before any performance claim.

The first integration experiment should compare:
- constant predictor;
- previous isotropic model;
- previous anisotropic model;
- fixed Fano encoder plus four-orbit equivariant layer;
- an ablation with the cross-channel orbit weights disabled.

All models must use identical train/validation/test patches and report parameter counts, RMSE per seed, and the constant baseline. The new layer has only five trainable scalar parameters; this is a structural bias, not a larger model budget.

## 5. Reproduction

Dependency-free algebraic test:
\`\`\`bash
python -m unittest discover -s tests -p 'test_q6_fano_equivariant_layer.py' -v
\`\`\`

If PyTorch is installed, the same test additionally checks tensor shapes and gradient flow. The repository's optional neural workflow can run it without requiring PyTorch.

**Status:** exact finite equivariance **PROVED / EXACT_CERTIFICATE**; PyTorch implementation is present; predictive utility **OPEN**.

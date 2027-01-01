# Part XVII-M2 — Soft Fano features for continuous binocular Q6 observations

**Status:** exact feature transform **PROVED / EXACT_IMPLEMENTATION**; differentiable scorer **IMPLEMENTED**; stereo predictive value **OPEN**.

## 1. Why the posterior must stay soft

The real-data audit in Part XVII-M1 found that the calibrated posterior has about 32 effective states per correspondence, but its hard maximum-posterior state occupies only six of the 64 vertices. Thus a hard MAP conversion would discard most of the soft Q6 geometry.

The new Fano adapter therefore acts on the full posterior \(P(q)\), not on \(\arg\max_q P(q)\).

## 2. Expected Fano evaluation map

The canonical Q6 state is
\[
q=(x_L,x_R,y_L,y_R,z_L,z_R)\in\mathbb F_2^6.
\]
For each channel \(c\in\{L,R\}\), let
\[
u_L=(x_L,y_L,z_L),\qquad u_R=(x_R,y_R,z_R).
\]
For each of the seven nonzero covectors \(\phi\in(\mathbb F_2^3)^*\setminus\{0\}\), define
\[
F_{c,\phi}(P)=
\sum_{q:\,\phi(u_c(q))=1}P(q).
\]
This is the posterior expectation of the simplex/Fano evaluation bit \(\phi(u_c)\). It gives fourteen continuous features, seven per binocular channel. For a point mass at a Q6 state it reduces exactly to the ordinary Fano evaluation code; for a soft posterior it retains uncertainty.

The order is fixed: seven nonzero covectors on L, then seven on R. The input posterior uses the repository's interleaved Q6 state index. The transform is linear in \(P\), preserves normalization semantics, and requires no hard threshold.

## 3. Continuous descriptor pooling

`pool_q6_stereo_fano_features` sums the first 17 posterior-weighted descriptor channels across all 64 states and appends the fourteen expected Fano features:
\[
\mathbb R^{64\times18}\times\Delta^{63}
\longrightarrow \mathbb R^{17+14}=\mathbb R^{31}.
\]
The pooled descriptor retains RGB from both views, photometric residual, both calibrated vector/covector coordinates and candidate displacement. The 14 Fano channels encode the soft combinatorial geometry.

## 4. Trainable Fano head

`src/q6_fano_stereo.py` provides:
- `fano_orbit_linear`: pure-Python four-orbit map;
- `FanoOrbitLinear`: differentiable PyTorch version with four orbit weights and one shared bias;
- `Q6FanoStereoHead`: a candidate correspondence scorer consuming the 31 pooled features.

The four orbit classes are same channel/same Fano point, same channel/different point, opposite channel/same point, and opposite channel/different point. The core commutes with every common permutation of the seven Fano point labels and global channel exchange; this includes the diagonal Fano/\(GL(3,2)\) action. The posterior-to-Fano feature extractor is separately tested against all 168 diagonal \\(GL(3,2)\\) matrices and global channel exchange (336 exact intertwining cases). The final ordered-view readout is task-specific and is not claimed to be channel-exchange invariant.

An exhaustive pure-Python test checks all \(7!\times2=10080\) point-permutation/channel-exchange cases. The CPU-PyTorch workflow checks output shapes and gradients.

## 5. Evidence boundary

- **EXACT:** posterior-to-Fano expected evaluation map and four-orbit intertwiner.
- **IMPLEMENTED:** differentiable candidate scoring head.
- **OPEN:** training on Middlebury candidates, matched isotropic/anisotropic/rank-two-sheaf/Fano ablation, per-scene EPE and bad-pixel metrics. No predictive improvement is claimed.

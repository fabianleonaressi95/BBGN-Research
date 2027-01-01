# DQI 893 — sequential local counterexample to the adjacent-pole carry recurrence

**Status:** EXACT_SEQUENTIAL_LOCAL_COUNTEREXAMPLE / PREFIX_REACHABILITY_OPEN  
**Scope:** pinned q18 pole-chain source, groups 7 and 8  
**Circuit:** unchanged; no merge requested or performed.

## 1. Source closure

The previous audit used a recovered public DQI-39 snapshot. This follow-up resolves the relevant q18 source dependency against the source hashes in `log5.pdf`:

- `final_decoder/decode.py`: SHA-256 `a5f5dcb7be195b8a5e345c3d475c0eb807dbdf5e62192d0753088442f12627ff`.
- `exp/decoder/common.py`: SHA-256 `60f9db94c70dd746a429147b25121381934737fe6a576a5526ef70e1b12007a5`.
- The companion source in the same pinned bundle calls `ref.external_chain_step`, computes `pole=zero_flag24(D)`, then performs `cswap(pole,N,D)` before normalization.
- The q18 carry transform sets `homogeneous_start=6`, `carry_start=7`, keeps (P_6) explicitly, and carries groups 7–16.

The common source fixes (K=2048), (operatorname{combine}(w_0,w_1)) as the 24-bit concatenation with the first 12-bit word in the low half, and the extension multiplication
[
(a+by)(c+dy)=(ac+Kbd)+(ad+bc+bd)y,qquad y^2+y=K.
]
The exact `final_decoder/decode.py` source supplies the group coefficients
[
kappa_i=(2i)^2+2i+K,qquad
q_{j,g}=kappa_{lfloor j/2floor}+kappa_g,qquad c_g=2g.
]

## 2. Why the earlier local witness needed correction

The earlier test used the pre-node (N_7) as group 8's (H_{14}). That is not the marker consumed by the carry: group 8 sees the words after group 7's pole swap, normalization and local postprocessing. The old file is superseded by the corrected sequential test below.

## 3. Corrected sequential witness

The pole-relevant recurrence extracted from the pinned `external_chain_step` is
[
widetilde H_j=(a_j+c_gb_j)+b_jy,
]
[
Nleftarrow N+widetilde H_jD,qquad
(D,N)leftarrow(N,D),qquad
Nleftarrow q_{j,g}N,
]
with (D=1) initially and the first head using (H_0D=H_0). The intervening Frobenius square/inverse-square pair cancels on (D); the corrected-product path updates (L), not (D).

### Group 7

Set
[
H_1=1,quad H_j=0 (j
e1),quad N_7^{m in}=0x05A.
]
The exact coefficients are
[
q_{0,7}=q_{1,7}=kappa_0+kappa_7=0x05A.
]
The exact transition gives
[
D_7=0,qquad N_7^{m pre	ext{-}cswap}=0x0BD1.
]
Thus (P_7=[D_7=0]=1). The pinned source immediately executes
[
operatorname{cswap}(P_7,N_7,D_7),
]
so the register subsequently called (N_7) becomes exactly zero.

The paired normalization preserves zero in (N_7): its data operations on (N) are half-swaps, homogeneous products and nonzero scalings; the measurement/phase operations do not inject a nonzero data term. The subsequent local shear (amapsto a+14b) also fixes zero. Therefore the marker seen by group 8 is
[
oxed{N_7^{m out}=0.}
]

### Group 8

Use the same (H_0,ldots,H_{13}), and then
[
H_{14}=N_7^{m out}=0,qquad H_{15}=L_7^{m out},
qquad N_8^{m in}=0.
]
The value of (H_{15}) is immaterial for this pole calculation. Immediately before the (H_{15}) step, the recurrence has (D=0), so the term (H_{15}D) vanishes. The exact test checks several distinct (H_{15}) values and obtains the same result:
[
oxed{D_8=0x0006AC
e0,qquad P_8=0.}
]

Consequently,
[
P_7=1,qquad Z_{24}(N_7^{m out})=1,qquad P_8=0,
]
and
[
oxed{P_8land Z_{24}(N_7^{m out})=0
e1=P_7.}
]

This is stronger than the previous unrestricted witness: it respects the actual group-7 post-swap marker consumed by group 8, and it is independent of the group-7 (L)-marker.

## 4. Reproduction

Run:

```bash
python tests/dqi/carry_adjacent_pole_counterexample.py
```

The test is self-contained, uses exact arithmetic over the specified finite fields, and has no third-party dependencies.

## 5. Remaining proof boundary

**EXACT_CERTIFICATE:** the adjacent-pole recurrence fails on a sequential two-group state of the pinned q18 local chain, with the correct post-group-7 marker.

**OPEN:** whether the specified group-7 entrance state is reachable after the actual prefix groups 0–6 on the admitted legal input domain. The local counterexample is not yet a full-decoder counterexample.

The next theorem is now sharply delimited: characterize the prefix image (mathcal R_7) at the entrance to group 7. Either prove that (mathcal R_7) excludes this witness (and identify the invariant responsible), or construct a legal input whose prefix reaches it. Until then, the carry optimization is not certified exact.

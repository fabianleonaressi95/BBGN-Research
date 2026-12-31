# Q6 / Fano — Compact fully equivariant extension: the [14,5,6] code

**Framework:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN)  
**Repository:** `fabianleonaressi95/BBGN-Research`  
**Branch:** `research/q6-kim-open-problems-30-32`  
**Action:** simultaneous natural (G=GL(3,2)) permutation on the two seven-point Fano channels.

## Result

There is a compact, same-length, fully (GL(3,2))-equivariant extension of the doubled Hamming core:
[
oxed{C_{m inv}=W_G^perp	ext{ is a binary }[14,5,6]_2	ext{ code}.}
]
It contains
[
D={(u,u):uin H_7},qquad H_7=[7,4,3]_2,
]
and its diagonal intersection is exactly (D), of size (16). Unlike the dimension-six ([14,6,5]) chart, this code preserves the full Fano symmetry, has the same length (14), loses only one dimension, and improves the minimum distance from five to six.

This is the compact extension sought in the Q6/Fano programme. It removes the need to use the 84-fold ([1176,504,5]) direct sum when full equivariance and the full doubled Hamming core are required.

## Construction

Set (V=mathbb F_2^7oplusmathbb F_2^7), with (G=GL(3,2)) acting by the same permutation of the seven nonzero Fano labels in each block. Let
[
D={(u,u):P_0u=0},quad dim D=4,
]
where (P_0) has as columns the seven nonzero vectors of (mathbb F_2^3). Then (dim D^perp=10).

Define the group-difference space
[
W_G=leftlangle gx+x: gin G, xin D^perpightangle.
]
Exact enumeration gives
[
dim W_G=9.
]
It is (G)-invariant by construction and is contained in (D^perp). Define
[
C_{m inv}=W_G^perp.
]
It follows immediately that (Dsubseteq C_{m inv}), (dim C_{m inv}=14-9=5), and (C_{m inv}) is (G)-invariant.

## Explicit matrices

With coordinates ordered as left Fano points (1,ldots,7), followed by right Fano points (1,ldots,7), an exact row basis for (W_G) is:
[
H_{m inv}=egin{pmatrix}
10000010001010\
01000010001100\
00100010001111\
00010010001001\
00001010000101\
00000110000011\
00000001001011\
00000000101101\
00000000011110
end{pmatrix}.
]
Thus (H_{m inv}) is a (9\times14) parity-check matrix for (C_{m inv}).

A generator matrix (rows form a basis of (W_G^perp)) is:
[
G_{m inv}=egin{pmatrix}
10010110110100\
01010100101010\
00110010011001\
00001110000111\
00000001111111
end{pmatrix}.
]
All arithmetic is over (mathbb F_2).

## Exact properties

The audit exhaustively checks:

1. all (168) invertible (3\times3) binary matrices and their induced permutations of the seven Fano labels;
2. all (2^{10}=1024) vectors in (D^perp);
3. (operatorname{rank}(W_G)=9);
4. (operatorname{rank}(H_{m inv})=9) and (operatorname{rank}(G_{m inv})=5);
5. all (32) codewords of (C_{m inv}), with minimum nonzero weight (6);
6. invariance of (C_{m inv}) under every group element;
7. (Dsubseteq C_{m inv}) and (|C_{m inv}capDelta_7|=16), so the diagonal intersection is precisely the doubled Hamming core.

Therefore:
[
oxed{C_{m inv}=[14,5,6]_2,quad C_{m inv}capDelta_7=D.}
]

## Why this does not contradict the [14,6,5] no-go theorem

The no-go theorem rules out a (G)-invariant ([14,6]) code containing the complete core (D). It does not rule out dimension five. Here the dual parity-check space has dimension nine, exactly the dimension of (W_G). The one-dimensional quotient (D^perp/W_G) is the trivial (G)-module, so this is the natural invariant boundary immediately below the forbidden dimension-six extension.

In fact, among invariant parity-check spaces (Rsubseteq D^perp) of dimension nine, (W_G) is forced: the one-dimensional quotient (D^perp/R) is necessarily trivial, so every difference (gx+x) lies in (R), whence (W_Gsubseteq R), and equality follows by dimension.

## Comparison

| Construction | Length | Dimension | Distance | Full (GL(3,2)) equivariance | Full core (D) |
|---|---:|---:|---:|---|---|
| Local optimal chart | 14 | 6 | 5 | No (no-go theorem) | Yes |
| **Compact invariant extension** | **14** | **5** | **6** | **Yes** | **Yes** |
| 84-orbit direct sum | 1176 | 504 | 5 | Yes | 84 copies |

The compact code is preferable whenever the required specification is full Fano equivariance plus preservation of the full diagonal Hamming core. The 84-orbit construction remains useful when retaining 84 transported copies of the dimension-six distance-five chart is itself required.

## Neural-network consequence

Use (C_{m inv}) as the compact equivariant coding layer: 14 binary Fano-channel coordinates, five independent code degrees of freedom, minimum codeword weight six, and exact (GL(3,2)) symmetry. A neural implementation can use the fixed generator/parity-check maps as a structural layer and then learn real-valued equivariant maps on the resulting features. The code certificate proves the algebraic layer, not predictive performance; benchmarking remains open.

## Reproducibility

Run:
```bash
python scripts/audits/q6_kim_compact_equivariant_extension.py
python -m pytest -q tests/test_q6_kim_compact_equivariant_extension.py
```

Machine-readable output: `certificates/Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.json`.

**Status:** exact finite certificate + algebraic proof of invariance and parameters. No claim is made that ([14,5,6]) is globally optimal among all binary codes with these parameters or under other symmetry actions.

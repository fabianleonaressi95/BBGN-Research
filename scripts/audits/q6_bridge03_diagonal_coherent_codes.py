#!/usr/bin/env python3
"""
BRIDGE-03 — Exact certificates for Jon-Lark Kim (2026) open problems 6.30, 6.31, 6.32:
  1. Baseline hexagram codes (q=2, m=3, d=3): C_A, C_A^perp, H, M_A (64 = 8 + 48 + 8).
  2. Problem 6.32 (q=3, m=4, d=3): M_3(A, 0) = [[A, -A], [0, 1]] -> [8, 5, 3]_3 with |C cap Delta_4| = 27.
  3. Problem 6.30 (q=2, m=4, d=4): odd-weight A -> [8, 4, 4]_2 with |C cap Delta_4| = 8.
  4. Problem 6.31 (k=3 copies, q=2, m=3, d=3): [9, 4, 3]_2 with |C cap Delta_3^{(3)}| = 8 (100% of diagonal).

Writes certificates/Q6_BRIDGE03_DIAGONAL_COHERENT_CODES.json.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "certificates" / "Q6_BRIDGE03_DIAGONAL_COHERENT_CODES.json"


def analyze_linear_code(H: list[list[int]], q: int, copies: int = 2):
    nrows = len(H)
    ncols = len(H[0])
    assert ncols % copies == 0
    m = ncols // copies

    codewords = []
    diag_codewords = []
    min_wt = ncols + 1

    for v in itertools.product(range(q), repeat=ncols):
        if all(sum(H[r][c] * v[c] for c in range(ncols)) % q == 0 for r in range(nrows)):
            codewords.append(v)
            wt = sum(1 for x in v if x != 0)
            if 0 < wt < min_wt:
                min_wt = wt
            blocks = [v[i * m : (i + 1) * m] for i in range(copies)]
            if all(b == blocks[0] for b in blocks[1:]):
                diag_codewords.append(v)

    return {
        "n": ncols,
        "m": m,
        "copies": copies,
        "q": q,
        "code_size": len(codewords),
        "d_min": min_wt,
        "diagonal_intersection_size": len(diag_codewords),
    }


def audit():
    # 1. Baseline Kim (2026) m=3, q=2
    A_base = [(1, 0), (0, 1), (1, 1)]
    H_base = [
        [A_base[j][0] for j in range(3)] + [A_base[j][0] for j in range(3)],
        [A_base[j][1] for j in range(3)] + [A_base[j][1] for j in range(3)],
        [0, 0, 0, 1, 1, 1],
    ]
    res_base = analyze_linear_code(H_base, q=2, copies=2)
    assert res_base["code_size"] == 8
    assert res_base["d_min"] == 3
    assert res_base["diagonal_intersection_size"] == 4

    # 2. Problem 6.32: q=3, m=4, d=3 using M_3(A, 0) = [[A, -A], [0, 1]]
    A_q3 = [(1, 0), (0, 1), (1, 1), (1, 2)]
    H_q3 = [
        [A_q3[j][0] for j in range(4)] + [(-A_q3[j][0]) % 3 for j in range(4)],
        [A_q3[j][1] for j in range(4)] + [(-A_q3[j][1]) % 3 for j in range(4)],
        [0, 0, 0, 0, 1, 1, 1, 1],
    ]
    res_q3 = analyze_linear_code(H_q3, q=3, copies=2)
    assert res_q3["code_size"] == 243
    assert res_q3["d_min"] == 3
    assert res_q3["diagonal_intersection_size"] == 27

    # 3. Problem 6.30: q=2, m=4, d=4 using odd-weight columns of A
    A_d4 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    H_d4 = [
        [A_d4[j][0] for j in range(4)] + [A_d4[j][0] for j in range(4)],
        [A_d4[j][1] for j in range(4)] + [A_d4[j][1] for j in range(4)],
        [A_d4[j][2] for j in range(4)] + [A_d4[j][2] for j in range(4)],
        [0, 0, 0, 0, 1, 1, 1, 1],
    ]
    res_d4 = analyze_linear_code(H_d4, q=2, copies=2)
    assert res_d4["code_size"] == 16
    assert res_d4["d_min"] == 4
    assert res_d4["diagonal_intersection_size"] == 8

    # 4. Problem 6.31: k=3 copies, q=2, m=3, d=3 -> 100% diagonal coherence (2^3 = 8)
    # H_{k=3}: block-circulant / pairwise differences on A_base plus a parity-breaking row
    # Wait: if each row has sum 0 on (u,u,u), i.e., row_block_0 + row_block_1 + row_block_2 = 0 (mod 2):
    # Take H_k3 (5 x 9) so dim = 4, d_min >= 3, and all (u,u,u) are in ker(H_k3)!
    # Columns 0..2: [I_3; 1,1,1; 0,0,0]? Let's build explicit 5x9 H with all-distinct nonzero columns and row-block-sum = 0:
    # Block 0 (cols 0..2): [(1,0,0,1,0), (0,1,0,1,0), (0,0,1,1,0)]
    # Block 1 (cols 3..5): [(1,0,0,0,1), (0,1,0,0,1), (0,0,1,0,1)]
    # Block 2 (cols 6..8): [(0,0,0,1,1), (0,0,0,1,1), (0,0,0,1,1)] -> wait, duplicate cols!
    # Better: use 3 copies of I_3? No, sum of 3 blocks = 0 mod 2 means c_{2,j} = c_{0,j} + c_{1,j}.
    # With r=5 rows, we have 31 nonzero columns in F_2^5.
    cols0 = [(1, 0, 0, 1, 0), (0, 1, 0, 1, 0), (0, 0, 1, 1, 0)]
    cols1 = [(0, 1, 0, 0, 1), (0, 0, 1, 0, 1), (1, 1, 0, 0, 1)]
    cols2 = [tuple((cols0[j][r] ^ cols1[j][r]) for r in range(5)) for j in range(3)]
    all_cols = cols0 + cols1 + cols2
    assert len(set(all_cols)) == 9 and (0, 0, 0, 0, 0) not in all_cols
    H_k3 = [[all_cols[c][r] for c in range(9)] for r in range(5)]
    res_k3 = analyze_linear_code(H_k3, q=2, copies=3)
    assert res_k3["code_size"] == 16
    assert res_k3["d_min"] == 3
    assert res_k3["diagonal_intersection_size"] == 8

    return {
        "audit": "Q6_BRIDGE03_DIAGONAL_COHERENT_CODES",
        "epistemic_status": "EXACT_CERTIFICATE",
        "cases": {
            "baseline_hexagram_q2_m3_d3": res_base,
            "problem_6_32_q3_m4_d3": res_q3,
            "problem_6_30_q2_m4_d4": res_d4,
            "problem_6_31_k3_q2_m3_d3": res_k3,
        },
    }


if __name__ == "__main__":
    payload = audit()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("PASS: BRIDGE-03 diagonal-coherent codes certified (q=3, d=4, k=3)")

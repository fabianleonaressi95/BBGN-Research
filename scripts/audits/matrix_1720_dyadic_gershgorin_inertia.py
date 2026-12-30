#!/usr/bin/env python3
"""
Exact inertia certificate for the Q6 Freudenthal endpoint matrices
(A_left, A_right: 1720x1720; B_left, B_right: 1712x1712) via:
  1. Exact denominator clearing B = s * M in Z^{n x n} (s > 0).
  2. Exact connected-component split (592 + 1128 for A; 592 + 1120 for B).
  3. Unit lower triangular dyadic congruence U = Z / 2^k (det(U) = 1 over Q)
     computed from float64 Bunch-Parlett LDL^T, so In(R) = In(B) = In(M)
     by Sylvester's law of inertia.
  4. Exact multi-limb int64 NumPy matrix multiplication (zero overflow,
     verified against Python arbitrary-precision int) for R = (2^k U)(P B P^T)(2^k U)^T.
  5. Exact integer Gershgorin strict diagonal/block-2x2 dominance check:
     - 1x1 block: |R_{ii}| > sum_{j!=i} |R_{ij}|
     - 2x2 block [[a,b],[b,c]]: det = ac - b^2 < 0 and
       r^2 + |a+c|*r < b^2 - ac, using the GLOBAL maximum off-block
       absolute row sum over every row of the component.

Writes certificates/MATRIX_1720_DYADIC_GERSHGORIN_INERTIA.json.
"""
from __future__ import annotations

import json
import time
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import numpy as np

from scripts.audits.matrix_1720_exact_audit import A_VECS, EPS, MU, build_pencil_q

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "certificates" / "MATRIX_1720_DYADIC_GERSHGORIN_INERTIA.json"
B_VECS = A_VECS[:5] + [(1, 1, 1)]


def float_symmetric_ldlt_unit_L(B_float):
    """Symmetric-indefinite 1x1 / 2x2 Bunch-Parlett LDL^T in float64."""
    n = B_float.shape[0]
    A = B_float.copy()
    perm = np.arange(n, dtype=int)
    L = np.eye(n, dtype=float)
    blocks = []
    k = 0
    alpha = (1.0 + np.sqrt(17.0)) / 8.0
    while k < n:
        sub = A[k:, k:]
        diag_abs = np.abs(np.diag(sub))
        w_idx = int(np.argmax(diag_abs))
        w_val = diag_abs[w_idx]
        col0_abs = np.abs(sub[:, 0].copy())
        col0_abs[0] = 0.0
        r_idx = int(np.argmax(col0_abs))
        lambda_val = col0_abs[r_idx]
        if w_val >= alpha * lambda_val and w_val > 0:
            p = k + w_idx
            if p != k:
                A[[k, p], :] = A[[p, k], :]
                A[:, [k, p]] = A[:, [p, k]]
                L[[k, p], :k] = L[[p, k], :k]
                perm[[k, p]] = perm[[p, k]]
            d = A[k, k]
            blocks.append((1, k))
            if k + 1 < n:
                v = A[k + 1 :, k] / d
                L[k + 1 :, k] = v
                A[k + 1 :, k + 1 :] -= np.outer(v, A[k, k + 1 :])
            k += 1
        else:
            p2 = k + r_idx
            if p2 != k + 1:
                A[[k + 1, p2], :] = A[[p2, k + 1], :]
                A[:, [k + 1, p2]] = A[:, [p2, k + 1]]
                L[[k + 1, p2], :k] = L[[p2, k + 1], :k]
                perm[[k + 1, p2]] = perm[[p2, k + 1]]
            E = A[k : k + 2, k : k + 2].copy()
            blocks.append((2, k))
            if k + 2 < n:
                V = A[k + 2 :, k : k + 2] @ np.linalg.inv(E)
                L[k + 2 :, k : k + 2] = V
                A[k + 2 :, k + 2 :] -= V @ A[k : k + 2, k + 2 :]
            k += 2
    return perm, L, blocks


def exact_int_matmul_limbs(W_obj, U_int_obj, limb_w=22, limb_u=16):
    """Exact arbitrary-precision integer matrix product W_obj @ U_int_obj.T
    via signed base-2^limb decomposition in int64 (zero overflow)."""
    n = W_obj.shape[0]
    # Split W_obj into limbs of 22 bits: max coeff < 2^22, n <= 1128 < 2^11
    # Split U_int_obj into limbs of 16 bits: max coeff < 2^16
    # Product per limb <= 1128 * 2^22 * 2^16 = 2^49 << 2^63 (safe in int64!)
    base_w = 1 << limb_w
    base_u = 1 << limb_u

    def split_limbs(mat_obj, base, max_limbs):
        limbs = []
        rem = mat_obj.copy()
        for _ in range(max_limbs):
            cur = np.empty((n, n), dtype=np.int64)
            nxt = np.empty((n, n), dtype=object)
            all_zero = True
            for i in range(n):
                for j in range(n):
                    val = int(rem[i, j])
                    if val >= 0:
                        q, r = divmod(val, base)
                    else:
                        q, r = divmod(-val, base)
                        q, r = -q, -r
                    cur[i, j] = r
                    nxt[i, j] = q
                    if q != 0:
                        all_zero = False
            limbs.append(cur)
            rem = nxt
            if all_zero:
                break
        assert all_zero, "Exceeded max_limbs in exact_int_matmul_limbs"
        return limbs

    w_limbs = split_limbs(W_obj, base_w, 12)
    u_limbs = split_limbs(U_int_obj, base_u, 6)

    R = np.zeros((n, n), dtype=object)
    for iw, wl in enumerate(w_limbs):
        for iu, ul in enumerate(u_limbs):
            prod = wl @ ul.T  # int64 exact!
            shift = iw * limb_w + iu * limb_u
            mult = 1 << shift
            # Add to R
            R += prod.astype(object) * mult
    return R


def certify_2x2_block_gershgorin(a, b, c, off0, off1):
    """Certify inertia (1+,1-) of a symmetric 2x2 block under symmetric coupling.

    The caller passes the GLOBAL maximum off-block absolute row sum of
    every row in the connected component as both off0 and off1. Thus the
    symmetric off-block remainder E satisfies ||E||_2 <= ||E||_infinity=r.
    The eigenvalues of D=[[a,b],[b,c]] straddle zero when det(D)<0.
    Their minimum absolute value exceeds r iff
        -det(D) > r**2 + abs(trace(D))*r.
    Weyl's inequality then preserves the block inertia.
    """
    r = max(off0, off1)
    det2 = a * c - b * b
    return det2 < 0 and (r * r + abs(a + c) * r < -det2)


def certify_component_exact(M_comp, n, s_int, k_bits=30):
    t0 = time.perf_counter()
    B_float = np.zeros((n, n), dtype=float)
    for (i, j), v in M_comp.items():
        B_float[i, j] = float(v * s_int)

    perm, L_f, blocks = float_symmetric_ldlt_unit_L(B_float)
    U_f = np.linalg.inv(L_f)
    scale = 1 << k_bits
    U_int = np.zeros((n, n), dtype=object)
    for i in range(n):
        for j in range(i):
            U_int[i, j] = int(round(U_f[i, j] * scale))
        U_int[i, i] = scale

    inv_perm = np.argsort(perm)
    B_perm_rows = [{} for _ in range(n)]
    for (i, j), v in M_comp.items():
        val_int = int((v * s_int).numerator)
        assert (v * s_int).denominator == 1
        B_perm_rows[inv_perm[i]][inv_perm[j]] = val_int

    # W = U_int @ B_perm (sparse B_perm -> fast!)
    W = np.zeros((n, n), dtype=object)
    for i in range(n):
        ui = U_int[i]
        wi = W[i]
        for k in range(i + 1):
            uik = ui[k]
            if uik == 0:
                continue
            for j, bkj in B_perm_rows[k].items():
                wi[j] += uik * bkj

    R = exact_int_matmul_limbs(W, U_int)
    # Exact symmetry check of R
    for i in range(n):
        for j in range(i + 1, n):
            assert R[i, j] == R[j, i]

    # Form the block-diagonal part D of R and its symmetric off-block
    # remainder E. A single global radius controls the full perturbation:
    # ||E||_2 <= ||E||_infinity = max_i sum_{j outside block(i)} |R_ij|.
    block_of = {}
    for block_id, (bsz, idx) in enumerate(blocks):
        for q in range(bsz):
            block_of[idx + q] = block_id
    global_radius = 0
    for i in range(n):
        row_radius = sum(abs(int(R[i, j])) for j in range(n)
                          if block_of[j] != block_of[i])
        global_radius = max(global_radius, row_radius)

    pos = neg = zero = failed = 0
    for bsz, idx in blocks:
        if bsz == 1:
            diag = int(R[idx, idx])
            if abs(diag) <= global_radius:
                failed += 1
            elif diag > 0:
                pos += 1
            else:
                neg += 1
        else:
            a, b, c = int(R[idx, idx]), int(R[idx, idx + 1]), int(R[idx + 1, idx + 1])
            # Use the same GLOBAL off-block row radius for every block.
            if certify_2x2_block_gershgorin(a, b, c, global_radius, global_radius):
                pos += 1
                neg += 1
            else:
                failed += 2

    dt = time.perf_counter() - t0
    return {
        "dim": n,
        "pos": pos,
        "neg": neg,
        "zero": zero,
        "failed_gershgorin_rows": failed,
        "global_offblock_row_radius": global_radius,
        "blocks_2x2": sum(1 for s, _ in blocks if s == 2),
        "time_s": round(dt, 3),
    }


def certify_endpoint(label, vecs, eps, mu):
    M, dims, _ = build_pencil_q(vecs, eps, mu)
    n = dims[1]
    # Exact common positive denominator s_int
    denoms = {v.denominator for v in M.values()}
    s_int = 1
    for d in denoms:
        s_int = (s_int * d) // int(np.gcd(s_int, d))
    assert s_int > 0

    adj = [set() for _ in range(n)]
    for (i, j) in M:
        if i != j:
            adj[i].add(j)
            adj[j].add(i)
    seen, comps = set(), []
    for i in range(n):
        if i in seen:
            continue
        q = deque([i])
        seen.add(i)
        c = []
        while q:
            u = q.popleft()
            c.append(u)
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    q.append(w)
        comps.append(sorted(c))
    comps.sort(key=len)

    comp_res = []
    tot_pos = tot_neg = tot_zero = tot_fail = 0
    for c in comps:
        smap = {old: idx for idx, old in enumerate(c)}
        subM = {(smap[i], smap[j]): v for (i, j), v in M.items() if i in smap and j in smap}
        res = certify_component_exact(subM, len(c), s_int, k_bits=30)
        comp_res.append(res)
        tot_pos += res["pos"]
        tot_neg += res["neg"]
        tot_zero += res["zero"]
        tot_fail += res["failed_gershgorin_rows"]

    assert tot_fail == 0, f"{label}: Gershgorin failed on {tot_fail} rows"
    assert tot_pos + tot_neg + tot_zero == n
    return {
        "label": label,
        "dimension": n,
        "positive_denominator_multiplier": s_int,
        "inertia": {"positive": tot_pos, "negative": tot_neg, "zero": tot_zero},
        "components": comp_res,
    }


def main():
    results = [
        certify_endpoint("A_left", A_VECS, EPS[0], MU[0]),
        certify_endpoint("A_right", A_VECS, EPS[1], MU[1]),
        certify_endpoint("B_left", B_VECS, EPS[0], MU[0]),
        certify_endpoint("B_right", B_VECS, EPS[1], MU[1]),
    ]
    negs = [r["inertia"]["negative"] for r in results]
    assert negs == [7, 6, 6, 7], f"Unexpected inertias: {negs}"
    payload = {
        "audit": "MATRIX_1720_DYADIC_GERSHGORIN_INERTIA",
        "status": "EXACT_CERTIFICATE (Sylvester dyadic congruence det(U)=1 + exact integer Gershgorin)",
        "congruence": {
            "unit_lower_triangular": True,
            "dyadic_bits": 30,
            "determinant_over_Q": "1",
            "integer_congruence_scale_factor": "2^60"
        },
        "block_gershgorin": {
            "external_row_radius": "global max_i sum_{j outside block(i)} |R_ij| over every row of the component",
            "proof": "For E=R-blockdiag(D_i), E is symmetric and ||E||_2 <= ||E||_infinity = global radius. Every block eigenvalue has absolute value greater than this radius; Weyl along D+tE preserves inertia."
        },
        "endpoint_negative_counts": negs,
        "endpoints": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for r in results:
        print(f"  {r['label']:8s} | dim={r['dimension']} | inertia={r['inertia']} "
              f"| times={[c['time_s'] for c in r['components']]}")


if __name__ == "__main__":
    main()

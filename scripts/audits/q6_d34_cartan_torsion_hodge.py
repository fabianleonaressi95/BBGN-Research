#!/usr/bin/env python3
"""
D34 — True SE(3; Q) Cartan Connection with Torsion and Full 3-Component
Modified Hodge-Cartan Decomposition on C^1(Q6; Q^3) = Q^576.

Addresses all three limits of D33:
1. Constructs a genuine SE(3; Q) Cartan connection (U_e, b_e) with b_e = U_e theta_e
   using Cayley SO(3; Q) rotational links and a BBGN-inspired 3D edge-coframe ansatz.
   Computes exact plaquette holonomy (H_f, t_f) in SE(3; Q), separating
   Cartan curvature Omega_f = I_3 - H_f and Cartan torsion T_f = H_f^T t_f.
2. Builds the true Cartan-torsion-coupled face operator D_{A,T}^{(1)} using
   M_f = I_3 + [T_f]_x (derived from the SE(3; Q) torsion T_f, det >= 1).
3. Computes the exact rational 3-component Hodge-Cartan decomposition of Q^576:
   - dim(im D_A) = rank_Q(D_A)
   - dim(im (D_{A,T}^{(1)})^T) = rank_Q(D_{A,T}^{(1)})
   - dim(im D_A + im (D_{A,T}^{(1)})^T) = rank_Q([D_A | (D_{A,T}^{(1)})^T])
   - dim(im D_A intersect im (D_{A,T}^{(1)})^T) (curvature-torsion mixing!)
   - dim of the modified harmonic subspace ker(D_A^T) intersect ker(D_{A,T}^{(1)}) = 576 - rank([D_A | (D_{A,T}^{(1)})^T]); this is not called cohomology unless the operators form a cochain complex.

Writes certificates/Q6_D34_CARTAN_TORSION_HODGE.json.
"""
from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from scripts.audits.q6_t171_discrete_hodge_channels import EDGES, LEFT, SQUARES, VERTICES
from scripts.audits.q6_d33_exact_rational_hodge_cartan import (
    build_exact_rational_so3_links,
    det3,
    matmul3,
    matvec3,
    rank_sparse_q,
    skew3,
    transpose3,
)

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "certificates" / "Q6_D34_CARTAN_TORSION_HODGE.json"


def se3_mul_q(left, right):
    U, b = left
    V, c = right
    Uv = matmul3(U, V)
    Uc = matvec3(U, c)
    return Uv, [b[m] + Uc[m] for m in range(3)]


def se3_inv_q(g):
    U, b = g
    UT = transpose3(U)
    UTb = matvec3(UT, b)
    return UT, [-x for x in UTb]


def bbgn_inspired_3d_edge_coframe(x, i, tau=F(1, 2)):
    """BBGN-inspired ansatz; canonical reduction from H_BGN remains OPEN."""
    xb = [(x >> k) & 1 for k in range(6)]
    a = i // 3
    r = i % 3
    s_a = F(1) if a == 0 else F(-1)
    th = [F(0), F(0), F(0)]
    th[r] = F(1)
    src = 3 * a + ((r - 1) % 3)
    dst = (r + 1) % 3
    th[dst] += tau * s_a * F(xb[src])
    return th


def build_se3_cartan_links_q(curved=True, tau=F(1, 2)):
    """Build exact SE(3; Q) links (U_e, U_e theta_e) on all 384 directed edges."""
    rot_links = build_exact_rational_so3_links() if curved else None
    I3 = [[F(1 if r == c else 0) for c in range(3)] for r in range(3)]
    se3_links = {}
    for x, i, y in EDGES:
        U = rot_links[(x, y)] if curved else I3
        theta = bbgn_inspired_3d_edge_coframe(x, i, tau=tau)
        g = (U, matvec3(U, theta))
        se3_links[(x, y)] = g
        se3_links[(y, x)] = se3_inv_q(g)
    return se3_links


def rank_sparse_q_fast(rows_dict, ncols):
    """Exact Gaussian elimination rank over Q on sparse row dicts,
    using shortest-row ordering and sparsest-pivot reduction."""
    pivots = {}
    for r in sorted(rows_dict, key=len):
        cur = {c: v for c, v in r.items() if v != 0}
        while cur:
            cand = [col for col in cur if col in pivots]
            if cand:
                c = min(cand, key=lambda col: len(pivots[col]))
                piv_row = pivots[c]
                fac = cur[c]
                for pc, pv in piv_row.items():
                    nv = cur.get(pc, F(0)) - fac * pv
                    if nv == 0:
                        cur.pop(pc, None)
                    else:
                        cur[pc] = nv
            else:
                c = min(cur)
                inv = F(1) / cur[c]
                pivots[c] = {pc: pv * inv for pc, pv in cur.items()}
                break
    return len(pivots)


def rank_sparse_mod_p(rows_dict, p=1000000007):
    """Exact Gaussian elimination rank over F_p using vectorized NumPy int64 (~0.05s)."""
    import numpy as np
    if not rows_dict:
        return 0
    ncols = 576
    M = np.zeros((len(rows_dict), ncols), dtype=np.int64)
    for idx, r in enumerate(rows_dict):
        for c, v in r.items():
            M[idx, c] = ((v.numerator % p) * pow(v.denominator % p, p - 2, p)) % p
    rk = 0
    nrows = M.shape[0]
    for c in range(ncols):
        piv = -1
        for r in range(rk, nrows):
            if M[r, c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        if piv != rk:
            M[[rk, piv]] = M[[piv, rk]]
        inv = pow(int(M[rk, c]), p - 2, p)
        M[rk] = (M[rk] * inv) % p
        nz = np.nonzero(M[rk + 1 :, c])[0] + (rk + 1)
        if len(nz) > 0:
            fac = M[nz, c : c + 1]
            M[nz] = (M[nz] - fac * M[rk : rk + 1]) % p
        rk += 1
    return rk


def analyze_se3_hodge_cartan(label, se3_links, use_mod_p=False):
    edge_idx = {(x, i): eid for eid, (x, i, _) in enumerate(EDGES)}

    # Build sparse rows of D_A^T (192 x 576) and D_A (576 x 192), and D_{A,T}^{(1)} (720 x 576)
    D_A_rows = []
    D_A_T_rows = [{} for _ in range(192)]
    for eid, (x, i, y) in enumerate(EDGES):
        UT = transpose3(se3_links[(x, y)][0])
        for r in range(3):
            row = {3 * x + r: F(-1)}
            for c in range(3):
                if UT[r][c] != 0:
                    row[3 * y + c] = row.get(3 * y + c, F(0)) + UT[r][c]
            row = {k: v for k, v in row.items() if v != 0}
            D_A_rows.append(row)
            for col, val in row.items():
                D_A_T_rows[col][3 * eid + r] = val

    nz_curv_sq = 0
    nz_cartan_torsion_sq = 0
    D_AT1_rows = []
    D_AT1_T_rows = [{} for _ in range(576)]

    for sid, (x, i, j) in enumerate(SQUARES):
        xi, xj, xij = x | (1 << i), x | (1 << j), x | (1 << i) | (1 << j)
        g_xi = se3_links[(x, xi)]
        g_ij = se3_links[(xi, xij)]
        g_xj = se3_links[(x, xj)]
        g_ji = se3_links[(xj, xij)]

        # Plaquette holonomy (H_f, t_f) = g_{x,j}^{-1} g_{xj,i}^{-1} g_{xi,j} g_{x,i}
        hol = se3_mul_q(se3_inv_q(g_xj), se3_mul_q(se3_inv_q(g_ji), se3_mul_q(g_ij, g_xi)))
        H_f, t_f = hol
        I3 = [[F(1 if r == c else 0) for c in range(3)] for r in range(3)]
        if H_f != I3:
            nz_curv_sq += 1
        T_cartan = matvec3(transpose3(H_f), t_f)
        if any(v != 0 for v in T_cartan):
            nz_cartan_torsion_sq += 1

        # Torsion-coupled face matrix M_f = I_3 + [T_cartan]_x (always invertible over Q!)
        K_T = skew3(T_cartan)
        M_f = [[F(1 if r == c else 0) + K_T[r][c] for c in range(3)] for r in range(3)]
        assert det3(M_f) >= F(1)

        U_xi_T = transpose3(g_xi[0])
        U_xj_T = transpose3(g_xj[0])
        MU_xi_T = matmul3(M_f, U_xi_T)
        MU_xj_T = matmul3(M_f, U_xj_T)

        e0i, eij, eji, e0j = edge_idx[(x, i)], edge_idx[(xi, j)], edge_idx[(xj, i)], edge_idx[(x, j)]

        for r in range(3):
            row = {}
            for c in range(3):
                if M_f[r][c] != 0:
                    row[3 * e0i + c] = row.get(3 * e0i + c, F(0)) + M_f[r][c]
                    row[3 * e0j + c] = row.get(3 * e0j + c, F(0)) - M_f[r][c]
                if MU_xi_T[r][c] != 0:
                    row[3 * eij + c] = row.get(3 * eij + c, F(0)) + MU_xi_T[r][c]
                if MU_xj_T[r][c] != 0:
                    row[3 * eji + c] = row.get(3 * eji + c, F(0)) - MU_xj_T[r][c]
            row = {k: v for k, v in row.items() if v != 0}
            D_AT1_rows.append(row)
            for col, val in row.items():
                D_AT1_T_rows[col][3 * sid + r] = val

    if not use_mod_p:
        dim_exact = rank_sparse_q_fast(D_A_T_rows, 576)
        dim_coexact = rank_sparse_q_fast(D_AT1_rows, 576)
        dim_sum = rank_sparse_q_fast(D_A_T_rows + D_AT1_rows, 576)
        rank_method = "exact_Q_sparse_gaussian"
    else:
        primes = (1000000007, 1000000009, 1000000021)
        ex_list = [rank_sparse_mod_p(D_A_T_rows, p) for p in primes]
        co_list = [rank_sparse_mod_p(D_AT1_rows, p) for p in primes]
        sm_list = [rank_sparse_mod_p(D_A_T_rows + D_AT1_rows, p) for p in primes]
        assert len(set(ex_list)) == 1 and len(set(co_list)) == 1 and len(set(sm_list)) == 1
        dim_exact, dim_coexact, dim_sum = ex_list[0], co_list[0], sm_list[0]
        rank_method = "3_prime_Fp_exact_lower_bound_saturating_upper_bound" if (dim_exact == 192 and dim_sum == 576) else "3_prime_Fp"
    dim_intersection = dim_exact + dim_coexact - dim_sum
    dim_harmonic = 576 - dim_sum

    return {
        "regime": label,
        "rank_method": rank_method,
        "nonzero_curvature_squares": nz_curv_sq,
        "nonzero_cartan_torsion_squares": nz_cartan_torsion_sq,
        "C1_total_dim": 576,
        "dim_exact_im_D_A": dim_exact,
        "dim_coexact_im_D_AT1_T": dim_coexact,
        "dim_sum_exact_plus_coexact": dim_sum,
        "dim_intersection_exact_cap_coexact": dim_intersection,
        "dim_harmonic_ker_Delta1": dim_harmonic,
        "harmonic_space_definition": "ker(D_A^T) intersect ker(D_AT1)",
        "cochain_complex": (nz_curv_sq == 0),
    }


def main():
    flat_tele = analyze_se3_hodge_cartan("0_flat_teleparallel_SE3_Q", build_se3_cartan_links_q(curved=False, tau=F(1, 2)), use_mod_p=False)
    curved_cartan = analyze_se3_hodge_cartan("1_curved_Cayley_BBGN_SE3_Q", build_se3_cartan_links_q(curved=True, tau=F(1, 2)), use_mod_p=False)

    payload = {
        "audit": "Q6_D34_CARTAN_TORSION_HODGE",
        "status": "EXACT_Q_RANK_CERTIFICATE (sparse Fraction Gaussian elimination; no modular rank substitution)",
        "regimes": [flat_tele, curved_cartan],
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for r in payload["regimes"]:
        print(f"  {r['regime']:28s} | curv_sq={r['nonzero_curvature_squares']:3d} | tor_sq={r['nonzero_cartan_torsion_squares']:3d} "
              f"| ex={r['dim_exact_im_D_A']} | coex={r['dim_coexact_im_D_AT1_T']} | sum={r['dim_sum_exact_plus_coexact']} "
              f"| cap={r['dim_intersection_exact_cap_coexact']} | harm={r['dim_harmonic_ker_Delta1']}")


if __name__ == "__main__":
    main()

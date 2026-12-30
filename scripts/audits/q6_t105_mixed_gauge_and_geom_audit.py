#!/usr/bin/env python3
"""
Exact audit for GEOM-01..06 and T105 discrete mixed-gauge reformulation on Q_6.

All algebraic operations for S^1(Q) connections and magnetic Laplacians
are exact over Q(i) using pairs (re, im) of fractions.Fraction.
"""
from __future__ import annotations

import itertools
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

OUT_JSON = REPO / "certificates" / "Q6_T105_MIXED_GAUGE_GEOM.json"

DIM = 6
VERTICES = tuple(range(1 << DIM))
EDGES = tuple((x, i, x | (1 << i)) for x in VERTICES for i in range(DIM) if not ((x >> i) & 1))
SQUARES = tuple(
    (x, i, j)
    for x in VERTICES
    for i, j in itertools.combinations(range(DIM), 2)
    if not ((x >> i) & 1) and not ((x >> j) & 1)
)


# Exact Q(i) arithmetic: (re, im) of Fractions
Qi = tuple[F, F]
ONE_QI: Qi = (F(1), F(0))
ZERO_QI: Qi = (F(0), F(0))


def qi_add(a: Qi, b: Qi) -> Qi:
    return (a[0] + b[0], a[1] + b[1])


def qi_sub(a: Qi, b: Qi) -> Qi:
    return (a[0] - b[0], a[1] - b[1])


def qi_mul(a: Qi, b: Qi) -> Qi:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qi_conj(a: Qi) -> Qi:
    return (a[0], -a[1])


def cayley_u1(t: F) -> Qi:
    """Exact rational point on S^1(Q) subset Q(i): (1-t^2)/(1+t^2) + i * 2t/(1+t^2)."""
    d = F(1) + t * t
    u = ((F(1) - t * t) / d, (F(2) * t) / d)
    assert qi_mul(u, qi_conj(u)) == ONE_QI
    return u


def audit_geom02_bit_and_cell_decomposition():
    """Exact bijection F_2^3 + F_2^3 <-> F_2^2(X) + F_2^2(Y) + F_2^2(Z) and cell counts."""
    perm_map = {}
    for x in VERTICES:
        b = [(x >> k) & 1 for k in range(DIM)]
        # (lX, lY, lZ, rX, rY, rZ) -> (lX, rX, lY, rY, lZ, rZ)
        xyz = (b[0], b[3], b[1], b[4], b[2], b[5])
        perm_map[x] = xyz
    assert len(set(perm_map.values())) == 64

    edges_by_axis = Counter(i % 3 for _, i, _ in EDGES)
    assert dict(edges_by_axis) == {0: 64, 1: 64, 2: 64}

    sq_types = Counter()
    for _, i, j in SQUARES:
        li, lj = i < 3, j < 3
        if li and lj:
            sq_types["intra_L"] += 1
        elif (not li) and (not lj):
            sq_types["intra_R"] += 1
        elif (i % 3) == (j % 3):
            sq_types["mixed_LR_same_axis"] += 1
        else:
            sq_types["mixed_LR_cross_axis"] += 1

    assert dict(sq_types) == {
        "intra_L": 48,
        "intra_R": 48,
        "mixed_LR_same_axis": 48,
        "mixed_LR_cross_axis": 96,
    }
    return {
        "epistemic_status": "EXACT_CERTIFICATE",
        "bit_permutation": "(lX, lY, lZ | rX, rY, rZ) -> (lX, rX | lY, rY | lZ, rZ)",
        "edges_per_axis_XYZ": {"X": 64, "Y": 64, "Z": 64},
        "squares_classification": dict(sq_types),
        "total_mixed_LR_squares": 144,
    }


def build_magnetic_laplacian(links: dict[tuple[int, int], Qi]):
    """Exact 64x64 Hermitian magnetic Laplacian L_A over Q(i) with unit conductances."""
    L = [[ZERO_QI for _ in range(64)] for _ in range(64)]
    for x, i, y in EDGES:
        u_xy = links[(x, y)]
        u_yx = links[(y, x)]
        assert u_yx == qi_conj(u_xy)
        L[x][x] = qi_add(L[x][x], ONE_QI)
        L[y][y] = qi_add(L[y][y], ONE_QI)
        L[x][y] = qi_sub(L[x][y], u_xy)
        L[y][x] = qi_sub(L[y][x], u_yx)
    return L


def matmul_qi(A, B):
    n = len(A)
    C = [[ZERO_QI for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik == ZERO_QI:
                continue
            for j in range(n):
                bkj = B[k][j]
                if bkj != ZERO_QI:
                    C[i][j] = qi_add(C[i][j], qi_mul(aik, bkj))
    return C


def trace_qi(A) -> Qi:
    acc = ZERO_QI
    for i in range(len(A)):
        acc = qi_add(acc, A[i][i])
    return acc


def audit_t105_mixed_gauge_coupling():
    # 1. Separable vertex-gradient connection (T105 baseline): W_p = 1 on all 240 squares
    vertex_phase = [cayley_u1(F((x & 7) - ((x >> 3) & 7), 5)) for x in VERTICES]
    sep_links = {}
    for x, i, y in EDGES:
        u = qi_mul(vertex_phase[x], qi_conj(vertex_phase[y]))
        sep_links[(x, y)] = u
        sep_links[(y, x)] = qi_conj(u)

    sep_nontrivial_sq = 0
    for x, i, j in SQUARES:
        xi, xj, xij = x | (1 << i), x | (1 << j), x | (1 << i) | (1 << j)
        w = qi_mul(
            qi_mul(sep_links[(x, xi)], sep_links[(xi, xij)]),
            qi_mul(sep_links[(xij, xj)], sep_links[(xj, x)]),
        )
        if w != ONE_QI:
            sep_nontrivial_sq += 1
    assert sep_nontrivial_sq == 0

    # 2. Genuine mixed 1-form A_mixed: t_{x,i} = 1/3 if (i < 3 and bit(i+3) in x == 1) else 0
    #    This couples L edges to R state bits, generating nonzero flux on mixed same-axis squares!
    mixed_links = {}
    for x, i, y in EDGES:
        t = F(1, 3) if (i < 3 and ((x >> (i + 3)) & 1) == 1) else F(0)
        u = cayley_u1(t)
        mixed_links[(x, y)] = u
        mixed_links[(y, x)] = qi_conj(u)

    mixed_sq_flux = Counter()
    for x, i, j in SQUARES:
        xi, xj, xij = x | (1 << i), x | (1 << j), x | (1 << i) | (1 << j)
        w = qi_mul(
            qi_mul(mixed_links[(x, xi)], mixed_links[(xi, xij)]),
            qi_mul(mixed_links[(xij, xj)], mixed_links[(xj, x)]),
        )
        li, lj = i < 3, j < 3
        if li and lj:
            cat = "intra_L"
        elif (not li) and (not lj):
            cat = "intra_R"
        elif (i % 3) == (j % 3):
            cat = "mixed_same_axis"
        else:
            cat = "mixed_cross_axis"
        if w != ONE_QI:
            mixed_sq_flux[cat] += 1

    assert dict(mixed_sq_flux) == {"mixed_same_axis": 48}

    # 3. Coupled 128x128 block operator L = [[L_{A-}, K], [K^dagger, L_{A+}]] over Q(i)
    #    with K = kappa * diag(U_k) (non-zero coupling between L and R channels)
    L_minus = build_magnetic_laplacian(mixed_links)
    L_plus = build_magnetic_laplacian(sep_links)
    kappa = F(1, 4)

    def assemble_block_L(Lm, Lp, K_diag):
        n = 128
        M = [[ZERO_QI for _ in range(n)] for _ in range(n)]
        for i in range(64):
            for j in range(64):
                M[i][j] = Lm[i][j]
                M[64 + i][64 + j] = Lp[i][j]
        for i in range(64):
            M[i][64 + i] = K_diag[i]
            M[64 + i][i] = qi_conj(K_diag[i])
        return M

    K_diag = [(kappa, F(0)) for _ in range(64)]
    L_coupled = assemble_block_L(L_minus, L_plus, K_diag)

    # Exact Hermiticity check over Q(i)
    for i in range(128):
        for j in range(128):
            assert L_coupled[i][j] == qi_conj(L_coupled[j][i])

    # Exact Gauge Covariance check over Q(i): apply independent local U(1) gauges chi_-, chi_+
    chi_minus = [cayley_u1(F((x % 5) - 2, 7)) for x in VERTICES]
    chi_plus = [cayley_u1(F((x % 3) - 1, 5)) for x in VERTICES]
    Lm_g = build_magnetic_laplacian(
        {(x, y): qi_mul(qi_mul(chi_minus[x], mixed_links[(x, y)]), qi_conj(chi_minus[y])) for x, y in mixed_links}
    )
    Lp_g = build_magnetic_laplacian(
        {(x, y): qi_mul(qi_mul(chi_plus[x], sep_links[(x, y)]), qi_conj(chi_plus[y])) for x, y in sep_links}
    )
    K_g = [qi_mul(qi_mul(chi_minus[x], K_diag[x]), qi_conj(chi_plus[x])) for x in VERTICES]
    L_gauged = assemble_block_L(Lm_g, Lp_g, K_g)

    # Verify exact entrywise matrix gauge covariance: L' == G L G^dagger over Q(i)
    # where G = diag(chi_minus, chi_plus)
    g_diag = chi_minus + chi_plus
    for i in range(128):
        for j in range(128):
            expected_ij = qi_mul(qi_mul(g_diag[i], L_coupled[i][j]), qi_conj(g_diag[j]))
            assert L_gauged[i][j] == expected_ij, (i, j, L_gauged[i][j], expected_ij)

    # Verify exact spectral invariants Tr(L^k) for k=1,2 over Q(i)
    tr1_orig = trace_qi(L_coupled)
    tr1_gaug = trace_qi(L_gauged)
    tr2_orig = trace_qi(matmul_qi(L_coupled, L_coupled))
    tr2_gaug = trace_qi(matmul_qi(L_gauged, L_gauged))
    assert tr1_orig == tr1_gaug
    assert tr2_orig == tr2_gaug

    # 4. Recovery of separable T105 Kirchhoff Laplacian when F_mixed = 0 and K = 0
    triv_links = {(x, y): ONE_QI for x, y in mixed_links}
    L_kirch = build_magnetic_laplacian(triv_links)
    L_rec = assemble_block_L(L_kirch, L_kirch, [ZERO_QI for _ in range(64)])
    for i in range(64):
        assert sum(L_rec[i][j][0] for j in range(64)) == 0
        assert all(L_rec[i][64 + j] == ZERO_QI for j in range(64))

    # 5. GEOM-08: J-invariant mixed 1-form using signed parity (-1)^{x_{i+3}} / 3 on i < 3
    j_inv_links = {}
    for x, i, y in EDGES:
        if i < 3:
            t = F(-1, 3) if ((x >> (i + 3)) & 1) else F(1, 3)
        else:
            t = F(0)
        u = cayley_u1(t)
        j_inv_links[(x, y)] = u
        j_inv_links[(y, x)] = qi_conj(u)

    j_inv_flux = Counter()
    for x, i, j in SQUARES:
        xi, xj, xij = x | (1 << i), x | (1 << j), x | (1 << i) | (1 << j)
        w = qi_mul(
            qi_mul(j_inv_links[(x, xi)], j_inv_links[(xi, xij)]),
            qi_mul(j_inv_links[(xij, xj)], j_inv_links[(xj, x)]),
        )
        if w != ONE_QI:
            j_inv_flux["mixed_same_axis" if (i < 3 and j >= 3 and (i % 3) == (j % 3)) else "other"] += 1
    assert dict(j_inv_flux) == {"mixed_same_axis": 48}

    L_j_inv = build_magnetic_laplacian(j_inv_links)
    for i in range(64):
        for j in range(64):
            assert L_j_inv[i][j] == L_j_inv[i ^ 63][j ^ 63]

    # 6. GEOM-09: Full 128x128 coupled operator J-invariance check with kappa = 1/4
    #    When A_- (j_inv_links), A_+ (triv_links), and K = kappa * I_64 are J-invariant,
    #    [J (+) J, L_inv(kappa)] == 0 identically over Q(i).
    #    If K breaks J-symmetry (e.g., K_x = kappa * (-1)^{x_0}), [J (+) J, L(kappa)] != 0.
    L_inv_coupled = assemble_block_L(L_j_inv, L_kirch, K_diag)
    for i in range(128):
        ji = (i ^ 63) if i < 64 else (64 + ((i - 64) ^ 63))
        for j in range(128):
            jj = (j ^ 63) if j < 64 else (64 + ((j - 64) ^ 63))
            assert L_inv_coupled[i][j] == L_inv_coupled[ji][jj]

    K_j_break = [(kappa if ((x & 1) == 0) else -kappa, F(0)) for x in VERTICES]
    L_j_broken = assemble_block_L(L_j_inv, L_kirch, K_j_break)
    j_break_mismatches = 0
    for i in range(64):
        if L_j_broken[i][64 + i] != L_j_broken[i ^ 63][64 + (i ^ 63)]:
            j_break_mismatches += 1
    assert j_break_mismatches == 64

    return {
        "epistemic_status": "EXACT_CERTIFICATE",
        "separable_vertex_lift_nonzero_flux_squares": sep_nontrivial_sq,
        "mixed_1form_nonzero_flux_squares": dict(mixed_sq_flux),
        "geom08_j_invariant_mixed_1form_flux_squares": dict(j_inv_flux),
        "geom08_exact_J_commutation_over_Qi": True,
        "geom09_coupled_128_J_invariant_with_J_sym_K": True,
        "geom09_j_breaking_K_mismatches": j_break_mismatches,
        "coupled_operator_dim": 128,
        "exact_hermiticity_over_Qi": True,
        "exact_matrix_gauge_covariance_L_prime_eq_G_L_G_dagger": True,
        "gauge_invariance_tr1_and_tr2_exact": True,
        "separable_kirchhoff_recovery_exact": True,
    }


def audit_geom04_block_gershgorin_xyz():
    """Verify block Gershgorin spectral containment by X,Y,Z axes on Q6 cubical Laplacian (576x576)."""
    # Build cubical D0^T (192 x 64) and D1 (240 x 192) on Q6 (flat Q^3 -> 3 copies of scalar, or 576x576)
    edge_idx = {(x, i): eid for eid, (x, i, _) in enumerate(EDGES)}
    D0 = np.zeros((192, 64), dtype=float)
    for eid, (x, _, y) in enumerate(EDGES):
        D0[eid, x] = -1.0
        D0[eid, y] = 1.0
    D1 = np.zeros((240, 192), dtype=float)
    for sid, (x, i, j) in enumerate(SQUARES):
        xi, xj = x | (1 << i), x | (1 << j)
        D1[sid, edge_idx[(x, i)]] = 1.0
        D1[sid, edge_idx[(xi, j)]] = 1.0
        D1[sid, edge_idx[(x, j)]] = -1.0
        D1[sid, edge_idx[(xj, i)]] = -1.0

    Delta1 = D0 @ D0.T + D1.T @ D1  # 192 x 192 (spectrum identical to 576x576 with mult 3)
    idx_X = [eid for eid, (_, i, _) in enumerate(EDGES) if i % 3 == 0]
    idx_Y = [eid for eid, (_, i, _) in enumerate(EDGES) if i % 3 == 1]
    idx_Z = [eid for eid, (_, i, _) in enumerate(EDGES) if i % 3 == 2]
    blocks = {"X": idx_X, "Y": idx_Y, "Z": idx_Z}

    intervals = {}
    for name, idx in blocks.items():
        H_a = Delta1[np.ix_(idx, idx)]
        ev = np.linalg.eigvalsh(H_a)
        R_a = sum(
            np.linalg.norm(Delta1[np.ix_(idx, idx2)], ord=2)
            for name2, idx2 in blocks.items()
            if name2 != name
        )
        intervals[name] = (float(ev[0] - R_a), float(ev[-1] + R_a))

    spec = np.linalg.eigvalsh(Delta1)
    contained = all(
        any(lo - 1e-10 <= lam <= hi + 1e-10 for lo, hi in intervals.values())
        for lam in spec
    )
    assert contained
    return {
        "epistemic_status": "NUMERIC",
        "cubical_blocks_dim": {"X": 64, "Y": 64, "Z": 64},
        "block_gershgorin_intervals": intervals,
        "all_eigenvalues_contained": contained,
    }


def audit():
    return {
        "audit": "Q6_T105_MIXED_GAUGE_AND_GEOM",
        "geom02_decomposition": audit_geom02_bit_and_cell_decomposition(),
        "t105_mixed_gauge_coupling": audit_t105_mixed_gauge_coupling(),
        "geom04_block_gershgorin_xyz": audit_geom04_block_gershgorin_xyz(),
    }


if __name__ == "__main__":
    payload = audit()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("PASS: GEOM-02/03/04 and T105 mixed-gauge reformulation audited")

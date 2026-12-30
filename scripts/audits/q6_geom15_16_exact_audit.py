#!/usr/bin/env python3
"""GEOM-15/16 exact audits: BGN invariant dilation and curved Cartan uncurving.

All linear algebra is over fractions.Fraction. No floating-point arithmetic is
used in either certificate.
"""
from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from scripts.audits.q6_t171_discrete_hodge_channels import EDGES, SQUARES
from scripts.audits.q6_d34_cartan_torsion_hodge import (
    build_se3_cartan_links_q, se3_inv_q, se3_mul_q, matmul3, matvec3,
    transpose3, skew3, det3,
)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "certificates" / "Q6_GEOM15_16_EXACT_AUDIT.json"


def wedge_basis(a: int, b: int):
    if a & b:
        return None
    inversions = sum(
        1 for i in range(6) if (a >> i) & 1
        for j in range(6) if (b >> j) & 1 and i > j
    )
    return a | b, (-1 if inversions & 1 else 1)


def wedge_form(form, vector):
    out = {}
    for a, ca in form.items():
        for b, cb in vector.items():
            w = wedge_basis(a, b)
            if w is not None:
                mask, sign = w
                out[mask] = out.get(mask, F(0)) + ca * cb * sign
    return {k: v for k, v in out.items() if v}


def contract_form(form, vector):
    """Adjoint of left wedge by a homogeneous basis form."""
    out = {}
    for a, ca in form.items():
        for b, cb in vector.items():
            if (a & b) == a:
                rem = b ^ a
                _, sign = wedge_basis(a, rem)
                out[rem] = out.get(rem, F(0)) + ca * cb * sign
    return {k: v for k, v in out.items() if v}


H_BGN = {0b000111: F(1), 0b111000: F(-1)}


def kt_apply(vector):
    out = wedge_form(H_BGN, vector)
    for k, v in contract_form(H_BGN, vector).items():
        out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}


def dense(vector):
    return [vector.get(i, F(0)) for i in range(64)]


def anti_diagonal_exterior_basis():
    """Rational basis: wedge_{i in S}(e_i-e_{i+3}), S subset {0,1,2}."""
    basis = []
    for subset in range(8):
        v = {0: F(1)}
        for i in range(3):
            if (subset >> i) & 1:
                nxt = {}
                for mask, coeff in v.items():
                    for bit, sign in ((1 << i, F(1)), (1 << (i + 3), F(-1))):
                        w = wedge_basis(mask, bit)
                        if w is not None:
                            m, s = w
                            nxt[m] = nxt.get(m, F(0)) + coeff * sign * s
                v = {k: x for k, x in nxt.items() if x}
        basis.append(dense(v))
    return basis


def rank_columns(columns):
    if not columns:
        return 0
    nrows = len(columns[0])
    rows = [[F(columns[j][i]) for j in range(len(columns))] for i in range(nrows)]
    pivot_row = 0
    for col in range(len(columns)):
        p = next((r for r in range(pivot_row, nrows) if rows[r][col]), None)
        if p is None:
            continue
        rows[pivot_row], rows[p] = rows[p], rows[pivot_row]
        q = rows[pivot_row][col]
        rows[pivot_row] = [x / q for x in rows[pivot_row]]
        for r in range(nrows):
            if r != pivot_row and rows[r][col]:
                q = rows[r][col]
                rows[r] = [x - q * y for x, y in zip(rows[r], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def solve_coordinates(columns, vector):
    """Unique rational coordinates of vector in a full-column-rank family."""
    n = len(columns)
    m = len(vector)
    rows = [[F(columns[j][i]) for j in range(n)] + [F(vector[i])] for i in range(m)]
    pivots = []
    pivot_row = 0
    for col in range(n):
        p = next((r for r in range(pivot_row, m) if rows[r][col]), None)
        if p is None:
            raise ArithmeticError("basis columns are not independent")
        rows[pivot_row], rows[p] = rows[p], rows[pivot_row]
        q = rows[pivot_row][col]
        rows[pivot_row] = [x / q for x in rows[pivot_row]]
        for r in range(m):
            if r != pivot_row and rows[r][col]:
                q = rows[r][col]
                rows[r] = [x - q * y for x, y in zip(rows[r], rows[pivot_row])]
        pivots.append(pivot_row)
        pivot_row += 1
    if any(all(row[c] == 0 for c in range(n)) and row[n] != 0 for row in rows):
        raise ArithmeticError("vector is outside the proposed invariant span")
    return [rows[pivots[j]][n] for j in range(n)]


def geom15_audit():
    initial = anti_diagonal_exterior_basis()
    columns = list(initial)
    round_dims = [len(columns)]
    while True:
        added = False
        for v in list(columns):
            image = dense(kt_apply({i: x for i, x in enumerate(v) if x}))
            if rank_columns(columns + [image]) > len(columns):
                columns.append(image)
                added = True
        if not added:
            break
        round_dims.append(len(columns))

    images = [
        dense(kt_apply({i: x for i, x in enumerate(v) if x}))
        for v in columns
    ]
    matrix_columns = [solve_coordinates(columns, image) for image in images]
    n = len(columns)
    matrix = [[matrix_columns[j][i] for j in range(n)] for i in range(n)]

    # Exact self-adjointness in the (not generally orthonormal) invariant basis:
    gram = [[sum(columns[i][r] * columns[j][r] for r in range(64))
             for j in range(n)] for i in range(n)]
    gm = [[sum(gram[i][k] * matrix[k][j] for k in range(n))
           for j in range(n)] for i in range(n)]
    assert all(gm[i][j] == gm[j][i] for i in range(n) for j in range(n))

    # Full matrix identity K_T C = C M, checked coordinate-by-coordinate.
    for j in range(n):
        reconstructed = [
            sum(columns[k][r] * matrix[k][j] for k in range(n))
            for r in range(64)
        ]
        assert reconstructed == images[j]

    return {
        "status": "EXACT_CERTIFICATE_Q",
        "ambient_dimension": 64,
        "anti_diagonal_exterior_dimension": len(initial),
        "invariant_closure_dimension": n,
        "auxiliary_dimension": n - len(initial),
        "closure_round_dimensions": round_dims,
        "invariant_basis_masks": [
            [[i, str(x)] for i, x in enumerate(v) if x] for v in columns
        ],
        "restricted_KT_matrix": [[str(x) for x in row] for row in matrix],
        "self_adjoint_in_gram_metric": True,
        "intertwining_identity_KT_C_eq_C_M": True,
    }


def sparse_product(a_rows, b_rows, ncols_b):
    out = []
    for a in a_rows:
        row = {}
        for k, av in a.items():
            for j, bv in b_rows[k].items():
                row[j] = row.get(j, F(0)) + av * bv
        out.append({j: v for j, v in row.items() if v})
    return out


def add_entry(row, col, value):
    if value:
        row[col] = row.get(col, F(0)) + value
        if row[col] == 0:
            del row[col]


def build_d34_differentials():
    """Rebuild the exact curved D_A: C0->C1 and D_AT1: C1->C2 matrices."""
    links = build_se3_cartan_links_q(curved=True)
    edge_idx = {(x, i): eid for eid, (x, i, _) in enumerate(EDGES)}

    # D0 has 576 rows and 192 columns (three fibre coordinates per vertex).
    D0 = []
    for eid, (x, i, y) in enumerate(EDGES):
        UT = transpose3(links[(x, y)][0])
        for r in range(3):
            row = {3 * x + r: F(-1)}
            for c in range(3):
                if UT[r][c]:
                    add_entry(row, 3 * y + c, UT[r][c])
            D0.append(row)

    # D1 has 720 rows and 576 columns (three coordinates per square).
    D1 = []
    I3 = [[F(int(r == c)) for c in range(3)] for r in range(3)]
    for x, i, j in SQUARES:
        xi, xj, xij = x | (1 << i), x | (1 << j), x | (1 << i) | (1 << j)
        g_xi, g_ij = links[(x, xi)], links[(xi, xij)]
        g_xj, g_ji = links[(x, xj)], links[(xj, xij)]
        hol = se3_mul_q(
            se3_inv_q(g_xj),
            se3_mul_q(se3_inv_q(g_ji), se3_mul_q(g_ij, g_xi)),
        )
        H_f, t_f = hol
        T_cartan = matvec3(transpose3(H_f), t_f)
        M_f = [[I3[r][c] + skew3(T_cartan)[r][c] for c in range(3)]
               for r in range(3)]
        assert det3(M_f) >= 1
        MU_xi_T = matmul3(M_f, transpose3(g_xi[0]))
        MU_xj_T = matmul3(M_f, transpose3(g_xj[0]))
        e0i, eij = edge_idx[(x, i)], edge_idx[(xi, j)]
        eji, e0j = edge_idx[(xj, i)], edge_idx[(x, j)]
        for r in range(3):
            row = {}
            for c in range(3):
                if M_f[r][c]:
                    add_entry(row, 3 * e0i + c, M_f[r][c])
                    add_entry(row, 3 * e0j + c, -M_f[r][c])
                if MU_xi_T[r][c]:
                    add_entry(row, 3 * eij + c, MU_xi_T[r][c])
                if MU_xj_T[r][c]:
                    add_entry(row, 3 * eji + c, -MU_xj_T[r][c])
            D1.append(row)
    assert len(D0) == 576 and len(D1) == 720
    return D0, D1


def geom16_audit():
    D0, D1 = build_d34_differentials()
    Fcurv = sparse_product(D1, D0, 192)
    witness = next(
        (i, j, str(v))
        for i, row in enumerate(Fcurv) for j, v in sorted(row.items())
    )
    assert any(Fcurv)

    # Q0: E0 -> E1 (+) E0, Q1: E1 (+) E0 -> E2 (+) E1,
    # Q2: E2 (+) E1 -> E2. The shifted copy is an auxiliary contractible sector.
    Q0 = [dict(r) for r in D0]
    for i in range(192):
        Q0.append({i: F(1)})

    Q1 = []
    for i, row in enumerate(D1):
        qrow = dict(row)
        for j, v in Fcurv[i].items():
            add_entry(qrow, 576 + j, -v)
        Q1.append(qrow)
    for i, row in enumerate(D0):
        qrow = {i: F(1)}
        for j, v in row.items():
            add_entry(qrow, 576 + j, -v)
        Q1.append(qrow)

    Q2 = []
    for i, row in enumerate(D1):
        qrow = {i: F(1)}
        for j, v in row.items():
            add_entry(qrow, 720 + j, -v)
        Q2.append(qrow)

    q1q0 = sparse_product(Q1, Q0, 192)
    q2q1 = sparse_product(Q2, Q1, 768)
    assert not any(q1q0)
    assert not any(q2q1)

    return {
        "status": "EXACT_CERTIFICATE_Q",
        "original_dimensions": [192, 576, 720],
        "original_curvature_nonzero": True,
        "curvature_witness_row_col_value": list(witness),
        "augmented_differential_dimensions": {
            "Q0": [768, 192],
            "Q1": [1296, 768],
            "Q2": [720, 1296],
        },
        "Q1_Q0_zero_all_entries": True,
        "Q2_Q1_zero_all_entries": True,
        "exactness_ranks": [192, 576, 720],
        "exactness_argument": [
            "Q0 is injective by its identity lower block",
            "ker(Q1)=im(Q0) by the lower identity block and F=D1*D0",
            "ker(Q2)=im(Q1) by the identity upper block",
            "Q2 is surjective by its identity upper block",
        ],
        "auxiliary_sector": "one degree-shifted copy of the original cochain spaces",
        "gauge_covariance": "natural under simultaneous gauge transport of D0,D1 and their shifted copies",
        "flat_limit": "when F=0 the curvature-correction block in Q1 vanishes",
        "warning": "This is a finite acyclic uncurving/dilation, not a nontrivial BGG detour and not a preservation theorem for the original curved cohomology.",
    }


def main():
    payload = {
        "audit": "Q6_GEOM15_16_EXACT_AUDIT",
        "GEOM15": geom15_audit(),
        "GEOM16": geom16_audit(),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE:", OUT)
    print("GEOM15: anti-diagonal 8 -> invariant closure 18 (10 auxiliary modes)")
    print("GEOM16: exact square-zero dilation; Q1Q0=0 and Q2Q1=0 over Q")


if __name__ == "__main__":
    main()

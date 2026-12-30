#!/usr/bin/env python3
"""
Exact Phase 2-3-4-5 audit of the 1720x1720 rational symmetric endpoint matrices
A_left and A_right (Q6 Freudenthal C0/sheaf degree-1 stiffness pencils).

Pure Python stdlib (fractions.Fraction) — no floating point, no synthetic data.
Produces certificates/MATRIX_1720_EXACT_AUDIT.json with canonical COO SHA-256.
"""
from __future__ import annotations

import hashlib
import heapq
import itertools
import json
from collections import Counter, deque
from fractions import Fraction as F
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "certificates" / "MATRIX_1720_EXACT_AUDIT.json"

N = 6
VERTICES = list(itertools.product((0, 1), repeat=N))
A_VECS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 2, 1)]
EPS = [F(27579, 40000), F(13791, 20000)]
MU = [F(7047, 100000), F(704601, 10000000)]


def enumerate_simplices():
    levels = [set() for _ in range(4)]
    for directions in itertools.combinations(range(N), 3):
        for origin in VERTICES:
            if any(origin[k] for k in directions):
                continue
            for perm in itertools.permutations(directions):
                chain = [origin]
                cur = origin
                for k in perm:
                    cur = tuple(1 if j == k else cur[j] for j in range(N))
                    chain.append(cur)
                for size in range(1, 5):
                    for face in itertools.combinations(chain, size):
                        levels[size - 1].add(tuple(sorted(face)))
    return [sorted(level) for level in levels]


def support(simplex):
    return tuple(k for k in range(N) if len({v[k] for v in simplex}) > 1)


def rref_q(mat):
    M = [[F(x) for x in row] for row in mat]
    m, n = len(M), len(M[0]) if M else 0
    piv_cols = []
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(n)]
        piv_cols.append(c)
        r += 1
    return M, piv_cols


def inv_q(mat):
    n = len(mat)
    aug = [mat[i][:] + [F(1 if i == j else 0) for j in range(n)] for i in range(n)]
    M, pivs = rref_q(aug)
    assert len(pivs) == n
    return [row[n:] for row in M]


def matmul_q(A, B):
    m, k = len(A), len(A[0])
    n = len(B[0])
    return [[sum(A[i][p] * B[p][j] for p in range(k)) for j in range(n)] for i in range(m)]


def transpose_q(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def local_basis(vectors, directions):
    cols = [[F(1), F(0), F(0), F(0)]]
    for k in directions:
        cols.append([F(0), F(vectors[k][0]), F(vectors[k][1]), F(vectors[k][2])])
    basis_cols = []
    for col in cols:
        cand = basis_cols + [col]
        _, pivs = rref_q(cand)
        if len(pivs) > len(basis_cols):
            basis_cols = cand
    return transpose_q(basis_cols)


def inclusion(vectors, face_dirs, coface_dirs, cache):
    key = (face_dirs, coface_dirs)
    if key not in cache:
        F_mat = local_basis(vectors, face_dirs)
        C_mat = local_basis(vectors, coface_dirs)
        _, piv_rows = rref_q(transpose_q(C_mat))
        X = matmul_q(inv_q([C_mat[r] for r in piv_rows]), [F_mat[r] for r in piv_rows])
        cache[key] = X
    return cache[key]


def build_pencil_q(vectors, eps, mu):
    levels = enumerate_simplices()
    basis_cache = {}
    bases = []
    for level in levels:
        lvl_b = []
        for s in level:
            sd = support(s)
            if sd not in basis_cache:
                basis_cache[sd] = local_basis(vectors, sd)
            lvl_b.append(basis_cache[sd])
        bases.append(lvl_b)
    dims = [sum(len(B[0]) for B in lvl) for lvl in bases]
    offsets = []
    for lvl in bases:
        off, n = [], 0
        for B in lvl:
            off.append(n)
            n += len(B[0])
        offsets.append(off)

    inc_cache = {}
    indices = [{s: i for i, s in enumerate(lvl)} for lvl in levels]

    def build_delta(degree):
        entries = {}
        for ci, coface in enumerate(levels[degree]):
            ro = offsets[degree][ci]
            Ico = support(coface)
            for omitted in range(degree + 1):
                face = coface[:omitted] + coface[omitted + 1 :]
                fi = indices[degree - 1][face]
                co = offsets[degree - 1][fi]
                X = inclusion(vectors, support(face), Ico, inc_cache)
                sgn = -1 if (omitted % 2 == 1) else 1
                for i in range(len(X)):
                    for j in range(len(X[0])):
                        v = sgn * X[i][j]
                        if v:
                            key = (ro + i, co + j)
                            entries[key] = entries.get(key, F(0)) + v
        return {k: v for k, v in entries.items() if v}

    D0 = build_delta(1)
    D1 = build_delta(2)
    H = [[F(1 + eps if i == 0 else (1 - eps if i == 1 else 1)) if i == j else F(0) for j in range(4)] for i in range(4)]

    def make_gram_blocks(lvl_idx):
        return [matmul_q(transpose_q(B), matmul_q(H, B)) for B in bases[lvl_idx]]

    G0_blks = make_gram_blocks(0)
    G1_blks = make_gram_blocks(1)
    G2_blks = make_gram_blocks(2)
    G0i_blks = [inv_q(b) for b in G0_blks]

    def apply_block_diag_left(blks, off, sp_mat):
        res = {}
        row_to_blk = {}
        for bid, (b, o) in enumerate(zip(blks, off)):
            for r in range(len(b)):
                row_to_blk[o + r] = (bid, o, r)
        for (r, c), v in sp_mat.items():
            bid, o, loc_r = row_to_blk[r]
            blk = blks[bid]
            for i in range(len(blk)):
                val = blk[i][loc_r] * v
                if val:
                    k = (o + i, c)
                    res[k] = res.get(k, F(0)) + val
        return {k: v for k, v in res.items() if v}

    def to_rows(sp_mat, nrows):
        rows = [{} for _ in range(nrows)]
        for (r, c), v in sp_mat.items():
            rows[r][c] = v
        return rows

    def to_cols(sp_mat, ncols):
        cols = [{} for _ in range(ncols)]
        for (r, c), v in sp_mat.items():
            cols[c][r] = v
        return cols

    G1_D0 = apply_block_diag_left(G1_blks, offsets[1], D0)
    G2_D1 = apply_block_diag_left(G2_blks, offsets[2], D1)
    g0i_diag = [b[0][0] for b in G0i_blks]
    g1d0_rows = to_rows(G1_D0, dims[1])
    g1d0_cols = to_cols(G1_D0, dims[0])

    M = {}
    for i in range(dims[1]):
        if not g1d0_rows[i]:
            continue
        acc = {}
        for k, vik in g1d0_rows[i].items():
            w = vik * g0i_diag[k]
            for j, vjk in g1d0_cols[k].items():
                acc[j] = acc.get(j, F(0)) + w * vjk
        for j, v in acc.items():
            if v:
                M[(i, j)] = v

    d1_cols = to_cols(D1, dims[1])
    g2d1_rows = to_rows(G2_D1, dims[2])
    for i in range(dims[1]):
        if not d1_cols[i]:
            continue
        acc = {}
        for k, vki in d1_cols[i].items():
            for j, gkj in g2d1_rows[k].items():
                acc[j] = acc.get(j, F(0)) + vki * gkj
        for j, v in acc.items():
            if v:
                M[(i, j)] = M.get((i, j), F(0)) + v

    for blk, o in zip(G1_blks, offsets[1]):
        sz = len(blk)
        for i in range(sz):
            for j in range(sz):
                v = mu * blk[i][j]
                if v:
                    k = (o + i, o + j)
                    M[k] = M.get(k, F(0)) - v

    M = {k: v for k, v in M.items() if v != 0}
    return M, dims, levels


def canonical_coo_sha256(M):
    h = hashlib.sha256()
    for (i, j) in sorted(M):
        v = M[(i, j)]
        h.update(f"{i},{j},{v.numerator}/{v.denominator}\n".encode("ascii"))
    return h.hexdigest()


def symbolic_min_degree_fill(M, n):
    graph = [set() for _ in range(n)]
    for (i, j) in M:
        if i != j:
            graph[i].add(j)
            graph[j].add(i)
    heap = [(len(graph[i]), i) for i in range(n)]
    heapq.heapify(heap)
    active = set(range(n))
    total_fill = 0
    fill_850 = None
    rem_nnz_850 = None
    max_deg = 0
    for step in range(1, n + 1):
        while True:
            deg, v = heapq.heappop(heap)
            if v in active and deg == len(graph[v] & active):
                break
        nbrs = sorted(graph[v] & active)
        max_deg = max(max_deg, len(nbrs))
        active.remove(v)
        for p, a in enumerate(nbrs):
            graph[a].discard(v)
            for b in nbrs[p + 1 :]:
                if b not in graph[a]:
                    graph[a].add(b)
                    graph[b].add(a)
                    total_fill += 1
            heapq.heappush(heap, (len(graph[a] & active), a))
        graph[v].clear()
        if step == 850:
            rem_edges = sum(len(graph[u] & active) for u in active) // 2
            rem_nnz_850 = 2 * rem_edges + len(active)
            fill_850 = total_fill
    return {
        "total_symbolic_fill_edges": total_fill,
        "fill_edges_by_step_850": fill_850,
        "remaining_active_nnz_at_step_850": rem_nnz_850,
        "max_elimination_degree": max_deg,
    }


def audit_one(label, eps, mu):
    M, dims, levels = build_pencil_q(A_VECS, eps, mu)
    n = dims[1]
    assert n == 1720
    asym = sum(1 for (i, j), v in M.items() if M.get((j, i), F(0)) != v)
    assert asym == 0
    denoms = Counter(v.denominator for v in M.values())
    adj = [set() for _ in range(n)]
    for (i, j) in M:
        if i != j:
            adj[i].add(j)
            adj[j].add(i)
    seen, comp_lists = set(), []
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
        comp_lists.append(sorted(c))
    comp_lists.sort(key=len, reverse=True)

    comp_fill = {}
    for c in comp_lists:
        smap = {old: idx for idx, old in enumerate(c)}
        subM = {(smap[i], smap[j]): v for (i, j), v in M.items() if i in smap and j in smap}
        comp_fill[str(len(c))] = {
            "nnz": len(subM),
            "symbolic_fill": symbolic_min_degree_fill(subM, len(c)),
        }

    edge_set = {tuple(sorted(e)) for e in levels[1]}
    zL_closed = all(
        tuple(sorted((tuple(v[k] ^ (1 if k == 2 else 0) for k in range(6)) for v in e))) in edge_set
        for e in levels[1]
    )

    return {
        "label": label,
        "epsilon": str(eps),
        "mu": str(mu),
        "dimension": n,
        "cochain_dims": dims,
        "nnz_full": len(M),
        "density": len(M) / (n * n),
        "exactly_symmetric_over_Q": True,
        "diagonal_pos_neg_zero": [
            sum(1 for i in range(n) if M.get((i, i), F(0)) > 0),
            sum(1 for i in range(n) if M.get((i, i), F(0)) < 0),
            sum(1 for i in range(n) if M.get((i, i), F(0)) == 0),
        ],
        "max_abs_numerator": max(abs(v.numerator) for v in M.values()),
        "max_denominator": max(v.denominator for v in M.values()),
        "denominator_histogram": {str(k): v for k, v in sorted(denoms.items())},
        "canonical_coo_sha256": canonical_coo_sha256(M),
        "connected_components_desc": [len(c) for c in comp_lists],
        "full_matrix_symbolic_fill": symbolic_min_degree_fill(M, n),
        "per_component_symbolic_fill": comp_fill,
        "crr6_freudenthal_edge_set_closed_under_zL_flip": zL_closed,
    }


def main():
    payload = {
        "audit": "MATRIX_1720_EXACT_AUDIT",
        "status": "EXACT_CERTIFICATE (structure, symmetry, sparsity, SHA-256, CRR-6 non-applicability)",
        "source_definition": "fabianleonaressi95/theorem@audit/q6-ab-exact-inertia:scripts/audits/q6_freudenthal_ab_exact_inertia.py",
        "matrices": [
            audit_one("A_left", EPS[0], MU[0]),
            audit_one("A_right", EPS[1], MU[1]),
        ],
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for m in payload["matrices"]:
        print(f"  {m['label']:8s} | dim={m['dimension']} | nnz={m['nnz_full']} | comps={m['connected_components_desc']} "
              f"| sha256={m['canonical_coo_sha256'][:16]}... | crr6_closed={m['crr6_freudenthal_edge_set_closed_under_zL_flip']}")


if __name__ == "__main__":
    main()

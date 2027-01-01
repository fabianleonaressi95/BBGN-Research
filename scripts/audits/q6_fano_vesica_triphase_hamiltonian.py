#!/usr/bin/env python3
"""Exact Fano-compatible Q6 Hamiltonian and vesica/triphase incidence audit.

The 64 basis states are (v,phi) in F_2^3 x (F_2^3)^*.  The Hamiltonian
is a direct sum over the canonical strata determined by phi(v)=0/1.
No external packages are required.
"""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction
import json

POINTS = tuple(range(1, 8))
VECTORS = tuple(range(8))
STATES = tuple(product(VECTORS, repeat=2))
INDEX = {s: i for i, s in enumerate(STATES)}
CELLS = ("zero", "point", "line", "incident", "nonincident")


def lines_fano():
    return tuple(sorted({tuple(sorted((a, b, a ^ b))
                              for a, b in combinations(POINTS, 2)}))


LINES = lines_fano()
assert len(LINES) == 7


def dot(a, b):
    return (a & b).bit_count() & 1


def cell(s):
    v, phi = s
    if v == 0 and phi == 0:
        return "zero"
    if v != 0 and phi == 0:
        return "point"
    if v == 0 and phi != 0:
        return "line"
    return "incident" if dot(v, phi) == 0 else "nonincident"


GROUPS = {c: tuple(i for i, s in enumerate(STATES) if cell(s) == c)
          for c in CELLS}
EXPECTED_SIZES = {"zero": 1, "point": 7, "line": 7,
                  "incident": 21, "nonincident": 28}


def fano_flags(incident=True):
    return tuple((v, phi) for v in POINTS for phi in POINTS
                 if dot(v, phi) == (0 if incident else 1))


def line_graph_adjacency(flags):
    n = len(flags)
    a = [[0] * n for _ in range(n)]
    for i, (p, l) in enumerate(flags):
        for j in range(i + 1, n):
            q, m = flags[j]
            if p == q or l == m:
                a[i][j] = a[j][i] = 1
    return a


def build_hamiltonian():
    h = [[0] * 64 for _ in range(64)]
    # Canonical complete-graph adjacency on the point and covector strata.
    for name in ("point", "line"):
        ids = GROUPS[name]
        for i in ids:
            for j in ids:
                if i != j:
                    h[i][j] = 1
    # Fano flag strata: line graphs of incidence and nonincidence bipartite graphs.
    for name, inc in (("incident", True), ("nonincident", False)):
        flags = fano_flags(inc)
        local = line_graph_adjacency(flags)
        ids = [INDEX[s] for s in flags]
        for i in range(len(ids)):
            for j in range(len(ids)):
                h[ids[i]][ids[j]] = local[i][j]
    return h


def mat_vec(columns, x):
    y = 0
    for i, col in enumerate(columns):
        if (x >> i) & 1:
            y ^= col
    return y


def mat_compose(a, b):
    return tuple(mat_vec(a, col) for col in b)


def gl3_matrices():
    out = []
    for cols in product(POINTS, repeat=3):
        images = [mat_vec(cols, x) for x in POINTS]
        if len(set(images)) == 7:
            out.append(cols)
    assert len(out) == 168
    return tuple(out)


GL = gl3_matrices()
IDENTITY = (1, 2, 4)
GL_INV = {}
for g in GL:
    inv = next(h for h in GL if mat_compose(g, h) == IDENTITY
               and mat_compose(h, g) == IDENTITY)
    GL_INV[g] = inv


def transform_state(g, state):
    v, phi = state
    gp = mat_vec(g, v)
    gi = GL_INV[g]
    # phi' = phi o g^{-1}; encode row covector as a 3-bit mask.
    new_phi = 0
    for j in range(3):
        bit = 0
        for i in range(3):
            if (phi >> i) & 1 and (gi[j] >> i) & 1:
                bit ^= 1
        new_phi |= bit << j
    return gp, new_phi


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r


def commutator_rank(h, ids):
    selected = set(ids)
    c = [[h[i][j] * (int(j in selected) - int(i in selected))
          for j in range(64)] for i in range(64)]
    return rank_q(c), sum(x != 0 for row in c for x in row)


def triphase_edge_coloring():
    """Explicit 1-factorization of the Heawood/Fano incidence graph."""
    flags = tuple((p, li) for li, line in enumerate(LINES) for p in line)
    # A perfect matching, one flag at each point and each Fano line.
    matching0 = ((1, 0), (2, 3), (3, 5), (4, 1),
                 (5, 4), (6, 6), (7, 2))
    assert len(set(p for p, _ in matching0)) == 7
    assert len(set(li for _, li in matching0)) == 7
    assert set(matching0) <= set(flags)
    remaining = set(flags) - set(matching0)
    # The remaining 2-regular bipartite graph is one 14-cycle.
    adj = {}
    for p, li in remaining:
        adj.setdefault(("p", p), []).append(("l", li))
        adj.setdefault(("l", li), []).append(("p", p))
    start = ("p", 2)
    cycle = [start]
    previous = None
    current = start
    while True:
        nxt = next(x for x in adj[current] if x != previous)
        if nxt == start:
            break
        cycle.append(nxt)
        previous, current = current, nxt
    assert len(cycle) == 14 and len(set(cycle)) == 14
    cycle_edges = []
    for i, node in enumerate(cycle):
        nxt = cycle[(i + 1) % len(cycle)]
        if node[0] == "p":
            edge = (node[1], nxt[1])
        else:
            edge = (nxt[1], node[1])
        cycle_edges.append(edge)
    colors = {e: 0 for e in matching0}
    for i, e in enumerate(cycle_edges):
        colors[e] = 1 + (i % 2)
    assert set(colors) == set(flags)
    # Every point-star and every line-star contains one edge of each phase.
    for p in POINTS:
        assert sorted(colors[e] for e in flags if e[0] == p) == [0, 1, 2]
    for li in range(7):
        assert sorted(colors[e] for e in flags if e[1] == li) == [0, 1, 2]
    return flags, colors, cycle


def main():
    sizes = {c: len(GROUPS[c]) for c in CELLS}
    assert sizes == EXPECTED_SIZES
    h = build_hamiltonian()
    assert all(h[i][j] == h[j][i] for i in range(64) for j in range(64))
    assert all(h[i][i] == 0 for i in range(64))
    degrees = [sum(row) for row in h]
    degree_by_cell = {
        c: sorted(set(degrees[i] for i in GROUPS[c])) for c in CELLS
    }
    assert degree_by_cell == {
        "zero": [0], "point": [6], "line": [6],
        "incident": [4], "nonincident": [6],
    }

    # The construction is invariant under the diagonal GL(3,2) action
    # on V x V*: (v,phi) -> (g v, phi o g^{-1}).
    for g in GL:
        perm = [INDEX[transform_state(g, s)] for s in STATES]
        assert sorted(perm) == list(range(64))
        assert all(h[i][j] == h[perm[i]][perm[j]]
                   for i in range(64) for j in range(64))

    # Each cell is invariant by construction; verify [H,P_C]=0 exactly.
    commutators = {}
    for c in CELLS:
        r, nnz = commutator_rank(h, GROUPS[c])
        assert r == 0 and nnz == 0
        commutators[c] = {"rank_Q": r, "nonzero_entries": nnz}

    # Trifase: 21 incidence flags split into three perfect matchings.
    flags, colors, cycle = triphase_edge_coloring()
    phase_counts = Counter(colors.values())
    assert phase_counts == {0: 7, 1: 7, 2: 7}
    # Exact balance: 1 + omega + omega^2 = 0 at each point and line.
    # Record integer coefficient vector (count phase 0,1,2) = (1,1,1).
    local_balance = {"point_stars": [], "line_stars": []}
    for p in POINTS:
        local_balance["point_stars"].append(
            [sum(colors[e] == k for e in flags if e[0] == p)
             for k in range(3)])
    for li in range(7):
        local_balance["line_stars"].append(
            [sum(colors[e] == k for e in flags if e[1] == li)
             for k in range(3)])
    assert all(x == [1, 1, 1] for x in
               local_balance["point_stars"] + local_balance["line_stars"])

    # Basic spectral moments, exact integers.
    trace_h = sum(h[i][i] for i in range(64))
    trace_h2 = sum(h[i][j] * h[j][i]
                   for i in range(64) for j in range(64))
    assert trace_h == 0
    assert trace_h2 == sum(degrees)

    result = {
        "status": "EXACT_CERTIFICATE",
        "space": "C^64 with basis indexed by V x V*, V=F_2^3",
        "fano_partition": sizes,
        "hamiltonian": {
            "definition": "H_F = 0_(zero) ⊕ A(K7)_point ⊕ A(K7)_line ⊕ A(L(Heawood))_incident ⊕ A(L(nonincidence graph))_nonincident",
            "coupling": "unit edge weight; multiply by energy scale J for physical units",
            "real_symmetric": True,
            "degree_by_cell": degree_by_cell,
            "trace": trace_h,
            "trace_H2": trace_h2,
            "commutator_ranks": commutators,
            "diagonal_GL3_2_symmetry_order": len(GL),
            "GL3_2_invariance": True,
        },
        "triphase": {
            "incidence_graph": "Heawood graph: 7 point vertices + 7 line vertices + 21 flags",
            "edge_coloring": "three perfect matchings (1-factorization)",
            "flags_per_phase": dict(sorted(phase_counts.items())),
            "local_phase_counts_at_each_point_and_line": local_balance,
            "root_of_unity_balance": "1 + omega + omega^2 = 0, omega=exp(2*pi*i/3)",
            "remaining_two_color_subgraph": "one 14-cycle",
            "equivariance_caveat": "the exhibited 1-factorization is a chosen combinatorial trifase decoration; full GL(3,2)-equivariance of the color labels is not asserted",
        },
        "vesica_interpretation": {
            "two_lobes": "the two vertex classes of the Heawood incidence graph: Fano points and Fano lines",
            "overlap_connectors": "the 21 incidence flags",
            "triphase": "each point-star and line-star has one flag in each of three phases",
            "status": "EXACT combinatorial incidence/triphase skeleton; Euclidean vesica embedding map remains OPEN",
        },
        "physical_scope": "one-excitation 64-node network Hamiltonian; not a six-qubit processor Hamiltonian",
        "limitations": [
            "The point and line K7 blocks are the canonical complete graphs on their seven-element strata; they are GL3-invariant but not uniquely forced by incidence alone.",
            "The Hamiltonian is canonical relative to the chosen incidence relations and unit coupling convention, not uniquely determined by the previous BBGN data.",
            "No BBGN torsion term or Cartan connection has been inserted.",
            "No claim of perfect transfer for H_F is made; its transfer amplitudes must be computed separately.",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

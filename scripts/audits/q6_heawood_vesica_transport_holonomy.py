#!/usr/bin/env python3
"""Exact combinatorial connection/holonomy audit for Fano-Heawood.

The lexicographic order on each Fano line is an explicit gauge choice.
The script certifies its transports and holonomies, and separately proves
that no such line orientation can be chosen GL(3,2)-equivariantly.
"""
from itertools import combinations, permutations
import json

POINTS = tuple(range(1, 8))
LINES = tuple(sorted({tuple(sorted((a, b, a ^ b)))
                      for a, b in combinations(POINTS, 2)}))
assert len(LINES) == 7
LINE_INDEX = {line: i for i, line in enumerate(LINES)}


def parity(p):
    return sum(p[i] > p[j] for i in range(len(p))
               for j in range(i + 1, len(p))) % 2


def apply_g(cols, v):
    out = 0
    for i, col in enumerate(cols):
        if (v >> i) & 1:
            out ^= col
    return out


def all_gl32():
    out = []
    for cols in __import__("itertools").product(POINTS, repeat=3):
        images = {apply_g(cols, v) for v in POINTS}
        if len(images) == 7:
            out.append(cols)
    assert len(out) == 168
    return tuple(out)


def transport(src_idx, dst_idx):
    """Unique even bijection src-line -> dst-line fixing their intersection."""
    src, dst = LINES[src_idx], LINES[dst_idx]
    common = set(src) & set(dst)
    assert len(common) == 1
    shared = next(iter(common))
    choices = []
    for p in permutations(range(3)):
        if dst[p[src.index(shared)]] == shared and parity(p) == 0:
            choices.append(p)
    assert len(choices) == 1
    return choices[0]


def compose(p, q):
    """q after p, with permutations represented as source-index -> target-index."""
    return tuple(q[p[i]] for i in range(3))


def loop_holonomy(i, j, k, T):
    return compose(compose(T[i, j], T[j, k]), T[k, i])


def connected(vertices, edges):
    adj = {v: set() for v in vertices}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    seen = {vertices[0]}
    todo = [vertices[0]]
    while todo:
        v = todo.pop()
        for w in adj[v] - seen:
            seen.add(w)
            todo.append(w)
    return len(seen) == len(vertices)


def build():
    # The incidence graph: seven points, seven lines, 21 flags.
    vertices = tuple(("P", p) for p in POINTS) + tuple(
        ("L", i) for i in range(7))
    edges = tuple((("P", p), ("L", i))
                  for i, line in enumerate(LINES) for p in line)
    assert len(vertices) == 14 and len(edges) == 21
    assert connected(vertices, edges)
    degree = {v: 0 for v in vertices}
    for a, b in edges:
        degree[a] += 1
        degree[b] += 1
    assert set(degree.values()) == {3}

    # Certify girth >= 6: bipartite excludes odd cycles; no 4-cycle
    # because two distinct Fano points lie on exactly one Fano line.
    for p, q in combinations(POINTS, 2):
        common = [line for line in LINES if p in line and q in line]
        assert len(common) == 1
    girth_at_least_6 = True

    # No bridges: remove any one incidence edge and test connectivity.
    for edge in edges:
        assert connected(vertices, tuple(e for e in edges if e != edge))

    # GL(3,2) acts on the seven points and induces line permutations.
    GL = all_gl32()
    line_action = []
    for g in GL:
        perm = []
        for line in LINES:
            image = tuple(sorted(apply_g(g, p) for p in line))
            perm.append(LINE_INDEX[image])
        line_action.append(tuple(perm))

    # Stabilizer of a fixed line induces the full S3 on its three points.
    fixed_line = LINES[0]
    induced = set()
    for g in GL:
        image = tuple(sorted(apply_g(g, p) for p in fixed_line))
        if image == fixed_line:
            induced.add(tuple(fixed_line.index(apply_g(g, p))
                              for p in fixed_line))
    assert induced == set(permutations(range(3)))
    assert len(induced) == 6

    # A GL-equivariant choice of cyclic orientation on each line would
    # have to be fixed by its line stabilizer. But S3 reverses orientation,
    # so no such choice exists.
    no_GL_equivariant_line_orientation = True

    # Lexicographic gauge: local cyclic frame follows sorted point labels.
    T = {(i, j): transport(i, j)
         for i in range(7) for j in range(7) if i != j}
    for i, j in T:
        assert T[j, i] == tuple(T[i, j].index(k) for k in range(3))

    holonomy_counts = {"identity": 0, "positive_3cycle": 0,
                       "negative_3cycle": 0}
    concurrent_counts = {"identity": 0, "nontrivial": 0}
    nonconcurrent_counts = {"identity": 0, "nontrivial": 0}
    triangle_records = []
    identity = (0, 1, 2)
    cycle_a, cycle_b = (1, 2, 0), (2, 0, 1)
    for i, j, k in combinations(range(7), 3):
        h = loop_holonomy(i, j, k, T)
        assert h in (identity, cycle_a, cycle_b)
        kind = ("identity" if h == identity else
                "positive_3cycle" if h == cycle_a else "negative_3cycle")
        holonomy_counts[kind] += 1
        shared = set(LINES[i]) & set(LINES[j]) & set(LINES[k])
        concurrent = len(shared) == 1
        bucket = concurrent_counts if concurrent else nonconcurrent_counts
        bucket["identity" if h == identity else "nontrivial"] += 1
        triangle_records.append({
            "line_indices": [i, j, k],
            "concurrent": concurrent,
            "holonomy_permutation": list(h),
        })

    assert holonomy_counts == {
        "identity": 14, "positive_3cycle": 14, "negative_3cycle": 7
    }
    assert concurrent_counts == {"identity": 7, "nontrivial": 0}
    assert nonconcurrent_counts == {"identity": 7, "nontrivial": 21}

    # Euler obstruction to a planar crossing-free embedding.
    # Connected, bridgeless, bipartite, girth >= 6, V=14, E=21.
    # A planar embedding would have F=E-V+2=9, but 6F<=2E=42,
    # hence F<=7: contradiction. For orientable genus g, the same
    # inequality with Euler gives g>=1.
    V, E = len(vertices), len(edges)
    planar_faces_required = E - V + 2
    planar_faces_max = (2 * E) // 6
    assert planar_faces_required == 9 and planar_faces_max == 7
    genus_lower_bound = 1

    return {
        "status": "EXACT_COMBINATORIAL_CERTIFICATE",
        "heawood": {
            "vertices": V, "edges": E, "degree": 3,
            "connected": True, "girth_at_least": 6,
            "bridgeless": True,
            "planar_embedding": "IMPOSSIBLE",
            "planarity_euler_contradiction": {
                "faces_required_if_planar": planar_faces_required,
                "faces_max_from_girth": planar_faces_max
            },
            "orientable_genus_lower_bound": genus_lower_bound
        },
        "local_connection": {
            "gauge": "lexicographic order on each Fano line",
            "transport_rule": "unique even bijection fixing the shared point",
            "all_42_directed_line_transports_checked": len(T),
            "triangle_loops": 35,
            "holonomy_counts": holonomy_counts,
            "concurrent_line_triples": concurrent_counts,
            "nonconcurrent_line_triples": nonconcurrent_counts,
            "nontrivial_holonomy": "120-degree rotation on the local zero-sum plane",
            "gauge_warning": "lexicographic orientation is not GL(3,2)-equivariant"
        },
        "symmetry_obstruction": {
            "GL3_2_order": len(GL),
            "fixed_line_stabilizer_induced_permutations": len(induced),
            "induced_group": "S3",
            "GL_equivariant_cyclic_orientation": "IMPOSSIBLE"
        },
        "triangle_holonomies": triangle_records,
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))

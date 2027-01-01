#!/usr/bin/env python3
"""Exact audit of Fano incidence in Q6 and the toroidal Heawood map."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json

NONZERO = tuple(range(1, 8))


def apply_matrix(cols, x):
    y = 0
    for i, col in enumerate(cols):
        if (x >> i) & 1:
            y ^= col
    return y


def all_gl32():
    mats = []
    for cols in product(NONZERO, repeat=3):
        if len({apply_matrix(cols, x) for x in NONZERO}) == 7:
            mats.append(cols)
    assert len(mats) == 168
    return mats


def connected(vertices, edges):
    adj = {v: set() for v in vertices}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    seen, todo = {vertices[0]}, [vertices[0]]
    while todo:
        u = todo.pop()
        for v in adj[u] - seen:
            seen.add(v)
            todo.append(v)
    return len(seen) == len(vertices)


def audit_q6_fano():
    incidence = {(x, y) for x in NONZERO for y in NONZERO
                 if (x & y).bit_count() % 2 == 0}
    assert len(incidence) == 21
    assert all(sum((x, y) in incidence for y in NONZERO) == 3
               for x in NONZERO)
    assert all(sum((x, y) in incidence for x in NONZERO) == 3
               for y in NONZERO)
    for x1, x2 in combinations(NONZERO, 2):
        common = [y for y in NONZERO
                  if (x1 & y).bit_count() % 2 == 0
                  and (x2 & y).bit_count() % 2 == 0]
        assert len(common) == 1

    # For each A, construct its dual action A^{-T} by solving
    # (A x).z = x.y for all x in F_2^3.
    dual_actions = []
    for cols in all_gl32():
        images = [apply_matrix(cols, x) for x in range(8)]
        dual = []
        for y in range(8):
            candidates = [z for z in range(8)
                          if all(((images[x] & z).bit_count()
                                  - (x & y).bit_count()) % 2 == 0
                                 for x in range(8))]
            assert len(candidates) == 1
            dual.append(candidates[0])
        assert {(images[x], dual[y]) for x, y in incidence} == incidence
        dual_actions.append(dual)
    return {"selected_point_states": 7, "selected_line_states": 7,
            "incidences": 21, "degree_each_side": 3,
            "GL3_2_elements_checked": len(dual_actions),
            "pairing_preserved": True}


def audit_torus():
    faces, face_labels = [], []
    for i in range(7):
        faces.append((i, (i + 1) % 7, (i + 3) % 7))
        face_labels.append(("A", i))
        faces.append((i, (i + 3) % 7, (i + 2) % 7))
        face_labels.append(("B", i))

    edge_faces, edge_directions = defaultdict(list), defaultdict(list)
    for fi, face in enumerate(faces):
        for u, v in zip(face, face[1:] + face[:1]):
            e = tuple(sorted((u, v)))
            edge_faces[e].append(fi)
            edge_directions[e].append((u, v))

    assert len(faces) == 14 and len(edge_faces) == 21
    assert all(len(fs) == 2 for fs in edge_faces.values())
    assert all((a, b) == (d, c)
               for vals in edge_directions.values()
               for (a, b), (c, d) in [vals])

    # Every vertex link is a single 6-cycle: degree two, six edges,
    # six vertices, and connected.
    links = {}
    for v in range(7):
        le = []
        for a, b, c in faces:
            if v == a:
                le.append((b, c))
            elif v == b:
                le.append((c, a))
            elif v == c:
                le.append((a, b))
        lv = set(z for e in le for z in e)
        deg = Counter(z for e in le for z in e)
        assert len(le) == len(lv) == 6 and set(deg.values()) == {2}
        assert connected(tuple(sorted(lv)), le)
        links[v] = 6

    dual_edges = [tuple(fs) for fs in edge_faces.values()]
    dual_vertices = tuple(range(14))
    adj = {v: set() for v in dual_vertices}
    for a, b in dual_edges:
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(adj[v]) == 3 for v in dual_vertices)
    assert connected(dual_vertices, dual_edges)
    A = set(range(0, 14, 2))
    assert all((u in A) != (v in A) for u, v in dual_edges)
    # No 4-cycle: two vertices in the same part have at most one common neighbor.
    for u, v in combinations(sorted(A), 2):
        assert len(adj[u] & adj[v]) <= 1

    chi = 7 - 21 + 14
    assert chi == 0
    return {"vertices": 7, "edges": 21, "triangles": 14,
            "Euler_characteristic": chi, "orientable_genus": 1,
            "each_edge_in_two_faces": True,
            "opposite_edge_orientations": True,
            "all_vertex_links_are_6_cycles": True,
            "dual_vertices": 14, "dual_edges": 21,
            "dual_is_connected_cubic_bipartite_girth_at_least_6": True}


if __name__ == "__main__":
    print(json.dumps({
        "status": "EXACT_COMBINATORIAL_CERTIFICATE",
        "Q6_Fano_incidence": audit_q6_fano(),
        "Csaszar_torus_and_dual": audit_torus(),
        "limitations": [
            "The 21 incidence edges are not claimed to be Q6 Hamming edges.",
            "The selected torus embedding is not claimed to preserve all 168 Fano automorphisms.",
            "No BBGN or Cartan operator intertwining is certified."
        ]
    }, indent=2, sort_keys=True))

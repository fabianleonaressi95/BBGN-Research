#!/usr/bin/env python3
"""Exact combinatorial audit for the Csaszar torus and moment-curve parameters.

This checks the simplicial manifold input and nonvanishing of every facet
minor symbolically via the Vandermonde factorization. It does NOT compute the
Artinian reduction or prove the cited anisotropy theorem independently.
"""
from collections import Counter, defaultdict
from itertools import combinations
import json

N = 7
FACES = []
for i in range(N):
    FACES.append((i, (i + 1) % N, (i + 3) % N))
    FACES.append((i, (i + 3) % N, (i + 2) % N))


def connected(vertices, edges):
    adj = {v: set() for v in vertices}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    seen, todo = {vertices[0]}, [vertices[0]]
    while todo:
        v = todo.pop()
        for w in adj[v] - seen:
            seen.add(w); todo.append(w)
    return len(seen) == len(vertices)


def main():
    edge_faces = defaultdict(list)
    edge_dirs = defaultdict(list)
    for fi, (a, b, c) in enumerate(FACES):
        assert len({a, b, c}) == 3
        for u, v in ((a,b),(b,c),(c,a)):
            e = tuple(sorted((u,v)))
            edge_faces[e].append(fi)
            edge_dirs[e].append((u,v))

    assert len(FACES) == 14
    assert len(edge_faces) == 21
    assert all(len(fs) == 2 for fs in edge_faces.values())
    assert all(vals[0] == vals[1][::-1] for vals in edge_dirs.values())

    links = {}
    for v in range(N):
        link_edges = []
        for a,b,c in FACES:
            if v == a: link_edges.append((b,c))
            elif v == b: link_edges.append((c,a))
            elif v == c: link_edges.append((a,b))
        link_vertices = sorted({x for e in link_edges for x in e})
        deg = Counter(x for e in link_edges for x in e)
        assert len(link_vertices) == 6 and len(link_edges) == 6
        assert set(deg.values()) == {2}
        assert connected(link_vertices, link_edges)
        links[v] = {"vertices": 6, "edges": 6, "is_cycle_C6": True}

    # Every pair of distinct vertices occurs as an edge: 1-skeleton K7.
    edges = set(edge_faces)
    assert edges == {tuple(sorted(e)) for e in combinations(range(N), 2)}
    # Moment curve points (1,t,t^2): each facet minor is a Vandermonde
    # product of pairwise differences, nonzero for algebraically independent t_i.
    minors = []
    for face in FACES:
        i,j,k = face
        minors.append({"facet": face,
                       "determinant_factorization":
                       f"(t{j}-t{i})(t{k}-t{i})(t{k}-t{j})"})
    chi = N - len(edges) + len(FACES)
    assert chi == 0
    return {
        "status": "EXACT_COMBINATORIAL_AND_SYMBOLIC_PARAMETER_AUDIT",
        "f_vector": [N, len(edges), len(FACES)],
        "Euler_characteristic": chi,
        "orientable_genus": 1,
        "edge_in_two_facets": True,
        "oriented_edge_cancellation": True,
        "all_vertex_links_C6": links,
        "moment_curve": {
            "points": "(1,t_i,t_i^2)",
            "parameters": ["sum_i x_i", "sum_i t_i*x_i", "sum_i t_i^2*x_i"],
            "facet_minors_nonzero_over_rational_function_field": True,
            "facet_minor_count": len(minors),
            "factorizations": minors
        },
        "not_claimed": [
            "No Artinian quotient or Gorensteinification matrices computed.",
            "No numerical specialization certified.",
            "No canonical three-direction metric anisotropy established.",
            "No intertwining with BBGN torsion or Cartan transport established."
        ]
    }


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))

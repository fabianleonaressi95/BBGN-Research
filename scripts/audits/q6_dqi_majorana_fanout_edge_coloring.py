#!/usr/bin/env python3
"""Exact optimal edge-colouring of the 42-AND -> 12-output CNOT fanout graph.

The graph is bipartite: left vertices are the 42 AND-result ancillas and
right vertices are the 12 output bits. An edge is one CNOT from an AND result
to an output bit. A gate-disjoint CNOT layer is a matching. König's line
colouring theorem says the minimum number of such layers is the maximum
vertex degree. We construct a regular bipartite supergraph, decompose it into
perfect matchings, and restrict the colours to the real fanout edges.

This is an abstract logical CNOT schedule, not a routed hardware schedule.
"""
from collections import Counter, defaultdict, deque

from q6_dqi_mul_kk_k_ablation import (
    gf4_terms, precompose, tower_data, mat_inverse,
)

DEGREE = 26
N_LEFT_REAL = 42
N_RIGHT_REAL = 12
N = 72  # 42 real + 30 dummy on left; 12 real + 60 dummy on right.


class Dinic:
    def __init__(self, n):
        self.g = [[] for _ in range(n)]

    def add(self, u, v, cap):
        f = [v, cap, None]
        r = [u, 0, f]
        f[2] = r
        self.g[u].append(f)
        self.g[v].append(r)

    def flow(self, source, sink):
        total = 0
        while True:
            level = [-1] * len(self.g)
            level[source] = 0
            q = deque([source])
            while q:
                u = q.popleft()
                for v, cap, rev in self.g[u]:
                    if cap and level[v] < 0:
                        level[v] = level[u] + 1
                        q.append(v)
            if level[sink] < 0:
                return total
            it = [0] * len(self.g)

            def dfs(u, pushed):
                if u == sink:
                    return pushed
                while it[u] < len(self.g[u]):
                    edge = self.g[u][it[u]]
                    v, cap, rev = edge
                    if cap and level[v] == level[u] + 1:
                        got = dfs(v, min(pushed, cap))
                        if got:
                            edge[1] -= got
                            rev[1] += got
                            return got
                    it[u] += 1
                return 0

            while True:
                pushed = dfs(source, 10**9)
                if not pushed:
                    break
                total += pushed


def bipartite_b_matching(row_need, col_need):
    """Simple bipartite graph with the prescribed degree sequences."""
    nr, nc = len(row_need), len(col_need)
    source = 0
    row0 = 1
    col0 = row0 + nr
    sink = col0 + nc
    net = Dinic(sink + 1)
    for i, d in enumerate(row_need):
        net.add(source, row0 + i, d)
    refs = {}
    for i in range(nr):
        for j in range(nc):
            net.add(row0 + i, col0 + j, 1)
            refs[(i, j)] = net.g[row0 + i][-1]
    for j, d in enumerate(col_need):
        net.add(col0 + j, sink, d)
    required = sum(row_need)
    assert required == sum(col_need)
    assert net.flow(source, sink) == required
    edges = {(i, j) for (i, j), edge in refs.items() if edge[1] == 0}
    assert len(edges) == required
    assert [sum((i, j) in edges for j in range(nc)) for i in range(nr)] == row_need
    assert [sum((i, j) in edges for i in range(nr)) for j in range(nc)] == col_need
    return edges


def perfect_matching(adjacency, n):
    """Hopcroft-Karp perfect matching in an n-by-n bipartite graph."""
    pair_u = [-1] * n
    pair_v = [-1] * n
    dist = [0] * n
    inf = n + 1

    def bfs():
        q = deque()
        found = inf
        for u in range(n):
            if pair_u[u] < 0:
                dist[u] = 0
                q.append(u)
            else:
                dist[u] = inf
        while q:
            u = q.popleft()
            if dist[u] < found:
                for v in adjacency[u]:
                    mate = pair_v[v]
                    if mate < 0:
                        found = dist[u] + 1
                    elif dist[mate] == inf:
                        dist[mate] = dist[u] + 1
                        q.append(mate)
        return found != inf

    def dfs(u):
        for v in adjacency[u]:
            mate = pair_v[v]
            if mate < 0 or (dist[mate] == dist[u] + 1 and dfs(mate)):
                pair_u[u] = v
                pair_v[v] = u
                return True
        dist[u] = inf
        return False

    matched = 0
    while bfs():
        for u in range(n):
            if pair_u[u] < 0 and dfs(u):
                matched += 1
    assert matched == n, f"regular bipartite graph matching size {matched}, expected {n}"
    return {(u, pair_u[u]) for u in range(n)}


def regularize_and_colour(real_edges):
    """Extend to a 26-regular 72x72 simple bipartite graph, then 1-factor it."""
    left_real_degree = [sum((i, j) in real_edges for j in range(N_RIGHT_REAL))
                        for i in range(N_LEFT_REAL)]
    right_real_degree = [sum((i, j) in real_edges for i in range(N_LEFT_REAL))
                         for j in range(N_RIGHT_REAL)]
    assert max(left_real_degree) <= DEGREE
    assert max(right_real_degree) == DEGREE

    # Fill each real-left vertex to degree 26 using the 60 dummy-right vertices.
    dummy_right_load = [0] * 60
    extra_left_right = set()
    for i, d in enumerate(left_real_degree):
        need = DEGREE - d
        for _ in range(need):
            j = next(k for k, load in enumerate(dummy_right_load)\n                         if load < DEGREE and (i, k) not in extra_left_right)
            assert (i, j) not in extra_left_right
            extra_left_right.add((i, j))
            dummy_right_load[j] += 1

    # Fill each real-right vertex to degree 26 using the 30 dummy-left vertices.
    dummy_left_load = [0] * 30
    extra_left_dummy = set()
    for j, d in enumerate(right_real_degree):
        need = DEGREE - d
        for _ in range(need):
            i = next(k for k, load in enumerate(dummy_left_load)\n                         if load < DEGREE and (k, j) not in extra_left_dummy)
            assert (i, j) not in extra_left_dummy
            extra_left_dummy.add((i, j))
            dummy_left_load[i] += 1

    # Complete the dummy-left / dummy-right block by an exact b-matching.
    row_need = [DEGREE - d for d in dummy_left_load]
    col_need = [DEGREE - d for d in dummy_right_load]
    dummy_block = bipartite_b_matching(row_need, col_need)
    assert sum(row_need) == sum(col_need)

    # Global labels: real left 0..41, dummy left 42..71;
    # real right 0..11, dummy right 12..71.
    adjacency = [set() for _ in range(N)]
    for i, j in real_edges:
        adjacency[i].add(j)
    for i, j in extra_left_right:
        adjacency[i].add(N_RIGHT_REAL + j)
    for i, j in extra_left_dummy:
        adjacency[N_LEFT_REAL + i].add(j)
    for i, j in dummy_block:
        adjacency[N_LEFT_REAL + i].add(N_RIGHT_REAL + j)

    assert all(len(row) == DEGREE for row in adjacency)
    assert all(sum(v in row for row in adjacency) == DEGREE for v in range(N))
    remaining = [set(row) for row in adjacency]
    edge_colour = {}
    for colour in range(DEGREE):
        matching = perfect_matching(remaining, N)
        for u, v in matching:
            remaining[u].remove(v)
            edge_colour[(u, v)] = colour
    assert all(not row for row in remaining)
    assert len(edge_colour) == N * DEGREE

    real_colours = {}
    for edge in real_edges:
        assert edge in edge_colour
        real_colours[edge] = edge_colour[edge]
    return real_colours


def audit(name, terms):
    real_edges = {
        (i, bit)
        for i, (_, _, mask) in enumerate(terms)
        for bit in range(12)
        if (mask >> bit) & 1
    }
    assert len(terms) == N_LEFT_REAL
    assert len(real_edges) == 246
    left_degree = [sum((i, j) in real_edges for j in range(12))
                   for i in range(42)]
    right_degree = [sum((i, j) in real_edges for i in range(42))
                    for j in range(12)]
    delta = max(max(left_degree), max(right_degree))
    assert delta == DEGREE

    colours = regularize_and_colour(real_edges)
    layers = defaultdict(list)
    for edge, colour in colours.items():
        layers[colour].append(edge)
    assert len(colours) == len(real_edges)
    assert len(layers) == DEGREE
    for colour, edges in layers.items():
        assert len({i for i, _ in edges}) == len(edges)
        assert len({j for _, j in edges}) == len(edges)
    layer_loads = [len(layers[c]) for c in range(DEGREE)]
    assert sum(layer_loads) == 246
    assert max(layer_loads) <= 12
    print(f"{name}:")
    print(f"  real fanout edges / CNOTs: {len(real_edges)}")
    print(f"  maximum AND-source degree: {max(left_degree)}")
    print(f"  maximum output-bit degree: {max(right_degree)}")
    print(f"  edge-colouring layers: {len(layers)}")
    print(f"  layer CNOT loads: {layer_loads}")
    print("  gate-disjointness: PASS (each layer is a matching)")
    print(f"  optimality certificate: {len(layers)} = Delta = {delta}")
    return tuple(layer_loads)


def main():
    raw = gf4_terms()
    T = tuple(tower_data())
    Tinv = mat_inverse(T)
    tk = precompose(raw, ymap=Tinv, outmap=T)
    kk = precompose(raw, xmap=Tinv, ymap=Tinv, outmap=T)
    a = audit("MUL_TK_K", tk)
    b = audit("MUL_KK_K", kk)
    assert a == b
    print("EXACT_CERTIFICATE: each 246-edge bipartite fanout graph is coloured")
    print("with Delta colours; Delta is a lower bound, so the CNOT-layer count")
    print("is optimal in the gate-disjoint logical model.")
    print("LIMIT: no routing, parity-DAG depth, Toffoli scheduling, or hardware")
    print("connectivity is included.")


if __name__ == "__main__":
    main()

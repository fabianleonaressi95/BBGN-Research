#!/usr/bin/env python3
"""Exact B7 -> halved-Q6 clique-complex embedding and Singer obstruction."""

from itertools import product


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def mat_vec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def transpose(A):
    return tuple(tuple(A[i][j] for i in range(3)) for j in range(3))


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) % 2
                       for j in range(3)) for i in range(3))


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def mat_pow(A, n):
    out = eye(len(A))
    for _ in range(n):
        out = mat_mul(out, A)
    return out


def main():
    # Coordinates are written in the fixed channel order (l1,l2,l3|r1,r2,r3).
    image = {
        "A": (0, 0, 0, 0, 0, 0),
        "B": (1, 1, 0, 0, 0, 0),
        "E0": (1, 0, 1, 0, 0, 0),
        "E1": (1, 0, 0, 1, 0, 0),
        "E2": (1, 0, 0, 0, 1, 0),
        "E3": (0, 1, 0, 0, 1, 0),
        "E4": (0, 1, 0, 0, 0, 1),
        "E5": (0, 1, 0, 1, 0, 0),
        "E6": (0, 1, 1, 0, 0, 0),
    }
    assert len(set(image.values())) == 9
    assert all(sum(v) % 2 == 0 for v in image.values())

    edges = []
    for i in range(7):
        edges.extend([("A", f"E{i}"), ("B", f"E{i}")])
        edges.append((f"E{i}", f"E{(i + 1) % 7}"))
    assert len(edges) == 21
    assert len(set(tuple(sorted(e)) for e in edges)) == 21
    assert all(hamming(image[a], image[b]) == 2 for a, b in edges)

    faces = []
    for i in range(7):
        j = (i + 1) % 7
        faces.append(("A", f"E{i}", f"E{j}"))
        faces.append(("B", f"E{j}", f"E{i}"))
    assert len(faces) == 14
    assert len(set(frozenset(f) for f in faces)) == 14
    for face in faces:
        assert all(hamming(image[face[i]], image[face[j]]) == 2
                   for i, j in ((0, 1), (1, 2), (0, 2)))

    # Verify the oriented fundamental 2-cycle has zero boundary.
    boundary = {}
    def add_edge(a, b, coeff):
        key = tuple(sorted((a, b)))
        sign = 1 if (a, b) == key else -1
        boundary[key] = boundary.get(key, 0) + coeff * sign

    for face in faces:
        a, b, c = face
        add_edge(b, c, 1)
        add_edge(a, c, -1)
        add_edge(a, b, 1)
    assert all(coeff == 0 for coeff in boundary.values())
    assert len(boundary) == 21

    # Natural Singer point/dual action has exactly one fixed state in V + V*.
    S = (
        (0, 0, 1),
        (1, 0, 1),
        (0, 1, 0),
    )
    Sinv = mat_pow(S, 6)
    Sdual = transpose(Sinv)
    assert mat_pow(S, 7) == eye(3)
    allv = list(product((0, 1), repeat=3))
    fixed_v = [v for v in allv if mat_vec(S, v) == v]
    fixed_phi = [p for p in allv if mat_vec(Sdual, p) == p]
    assert fixed_v == [(0, 0, 0)]
    assert fixed_phi == [(0, 0, 0)]
    fixed_q6 = len(fixed_v) * len(fixed_phi)
    assert fixed_q6 == 1

    # B7's standard C7 rotation fixes both apices.
    fixed_b7_vertices = 2
    assert fixed_b7_vertices > fixed_q6

    print("PART XVII-C B7/HALVED-Q6 AUDIT: PASS")
    print("9 distinct even-parity Q6 images: PASS")
    print("21 B7 edges map to Hamming-distance-2 edges: PASS")
    print("14 B7 faces map to 2-simplices in the halved-Q6 clique complex: PASS")
    print("Oriented fundamental 2-cycle has zero boundary: PASS")
    print("Natural Singer action on V+V* has exactly one fixed state: PASS")
    print("B7 C7 rotation has two fixed apices: EXACT EQUIVARIANCE OBSTRUCTION")
    print("Scope: simplicial embedding into the derived clique complex, not standard cube graph.")


if __name__ == "__main__":
    main()

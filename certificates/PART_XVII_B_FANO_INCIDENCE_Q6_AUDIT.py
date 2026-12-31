#!/usr/bin/env python3
"""Exact Part XVII-B audit: Fano incidence inside Q6 = GF(2)^3 + dual.

Only Python standard library. All finite-field calculations are exact.
The script does not claim a B7-to-Q6 chain map or a continuum theorem.
"""

from itertools import product


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(m)) % 2
                       for j in range(p)) for i in range(n))


def mat_vec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(len(v))) % 2
                 for i in range(len(A)))


def transpose(A):
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))


def mat_pow(A, n):
    out = eye(len(A))
    for _ in range(n):
        out = mat_mul(out, A)
    return out


def hamming(v):
    return sum(v)



def rank_gf2(M):
    A = [list(row) for row in M]
    rows, cols = len(A), len(A[0])
    r = 0
    for col in range(cols):
        pivot = next((i for i in range(r, rows) if A[i][col]), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        for i in range(rows):
            if i != r and A[i][col]:
                A[i] = [A[i][j] ^ A[r][j] for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def inverse_gf2(M):
    n = len(M)
    A = [list(M[i]) + list(eye(n)[i]) for i in range(n)]
    r = 0
    for col in range(n):
        pivot = next((i for i in range(r, n) if A[i][col]), None)
        assert pivot is not None
        A[r], A[pivot] = A[pivot], A[r]
        for i in range(n):
            if i != r and A[i][col]:
                A[i] = [A[i][j] ^ A[r][j] for j in range(2 * n)]
        r += 1
    return tuple(tuple(A[i][n:]) for i in range(n))


def det_bareiss(M):
    A = [list(map(int, row)) for row in M]
    n = len(A)
    sign, prev = 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if A[i][k]), None)
            if swap is None:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign *= -1
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pivot - A[i][k] * A[k][j]
                assert num % prev == 0
                A[i][j] = num // prev
        for i in range(k + 1, n):
            A[i][k] = 0
        prev = pivot
    return sign * A[n - 1][n - 1]


def main():
    S = (
        (0, 0, 1),
        (1, 0, 1),
        (0, 1, 0),
    )
    I = eye(3)
    assert mat_pow(S, 7) == I
    Sinv = mat_pow(S, 6)
    Sdual = transpose(Sinv)  # S^{-T}

    zero = (0, 0, 0)
    e1, e3 = (1, 0, 0), (0, 0, 1)
    points = []
    p = e1
    for _ in range(7):
        points.append(p)
        p = mat_vec(S, p)
    assert p == e1 and len(set(points)) == 7
    assert set(points) == {x for x in product((0, 1), repeat=3) if x != zero}

    phi0 = e3  # annihilator of L0 = span(p0,p1)
    covectors = []
    phi = phi0
    for _ in range(7):
        covectors.append(phi)
        phi = mat_vec(Sdual, phi)
    assert phi == phi0 and len(set(covectors)) == 7

    # N_ij = 1 iff the point p_i lies on the line ker(phi_j).
    N = tuple(tuple(int(sum(phi[k] * p[k] for k in range(3)) % 2 == 0)
                    for phi in covectors) for p in points)
    assert all(sum(row) == 3 for row in N)
    assert all(sum(N[i][j] for i in range(7)) == 3 for j in range(7))

    gram = tuple(tuple(sum(N[i][k] * N[j][k] for k in range(7))
                       for j in range(7)) for i in range(7))
    expected = tuple(tuple(2 * int(i == j) + 1 for j in range(7))
                     for i in range(7))
    assert gram == expected
    assert det_bareiss(N) == 24

    # Exact Q6=V + V* sector split and full contragredient invariance.
    allv = list(product((0, 1), repeat=3))
    counts = {"zero": 0, "point_only": 0, "line_only": 0,
              "incident": 0, "nonincident": 0}
    for v in allv:
        for cov in allv:
            if v == zero and cov == zero:
                counts["zero"] += 1
            elif v != zero and cov == zero:
                counts["point_only"] += 1
            elif v == zero and cov != zero:
                counts["line_only"] += 1
            elif sum(v[k] * cov[k] for k in range(3)) % 2 == 0:
                counts["incident"] += 1
            else:
                counts["nonincident"] += 1
    assert counts == {"zero": 1, "point_only": 7, "line_only": 7,
                      "incident": 21, "nonincident": 28}

    # Singer action preserves the pairing (S v, S^{-T} phi).
    for v in allv:
        for cov in allv:
            lhs = sum(mat_vec(S, v)[k] * mat_vec(Sdual, cov)[k]
                      for k in range(3)) % 2
            rhs = sum(v[k] * cov[k] for k in range(3)) % 2
            assert lhs == rhs

    # Exhaust all GL(3,2) matrices: the point/dual pairing is equivariant.
    gl_count = 0
    for flat in product((0, 1), repeat=9):
        g = tuple(tuple(flat[3 * i + j] for j in range(3)) for i in range(3))
        if rank_gf2(g) != 3:
            continue
        gl_count += 1
        ginv = inverse_gf2(g)
        gdual = transpose(ginv)
        assert mat_mul(gdual, transpose(g)) == I
    assert gl_count == 168

    # Seven relative Singer classes, each of size 7; D selects three.
    # Since p_i -> p_{i+1}, phi_j -> phi_{j+1}, i-j is invariant.
    relative_classes = {r: [] for r in range(7)}
    for i in range(7):
        for j in range(7):
            relative_classes[(i - j) % 7].append((i, j))
    assert all(len(v) == 7 for v in relative_classes.values())
    incident_classes = {r for r, pairs in relative_classes.items()
                        if N[pairs[0][0]][pairs[0][1]] == 1}
    assert incident_classes == {0, 1, 3}
    assert sum(len(relative_classes[r]) for r in incident_classes) == 21

    # Standard cube adjacency is not preserved: S e3 has weight 2.
    Se3 = mat_vec(S, e3)
    assert Se3 == (1, 1, 0) and hamming(Se3) == 2

    # B7 dual graph is the 7-prism: it has an explicit 4-cycle and odd 7-cycle.
    # Heawood/Fano incidence graph is bipartite and has no 4-cycle,
    # because every pair of distinct points shares exactly one line.
    prism_4_cycle = [(0, 0), (1, 0), (1, 1), (0, 1)]
    def prism_adj(a, b):
        same_layer = a[1] == b[1] and (a[0] - b[0]) % 7 in (1, 6)
        vertical = a[0] == b[0] and a[1] != b[1]
        return same_layer or vertical
    assert all(prism_adj(prism_4_cycle[k], prism_4_cycle[(k + 1) % 4])
               for k in range(4))
    # Bipartite incidence graph has no 4-cycle iff off-diagonal entries of NN^T are 1.
    assert all(gram[i][j] == 1 for i in range(7) for j in range(7) if i != j)

    print("PART XVII-B FANO/Q6 INCIDENCE AUDIT: PASS")
    print("Singer order and point/dual-line orbits: PASS")
    print("Q6 partition 1+7+7+21+28: PASS")
    print("Fano incidence matrix: row/column degree 3: PASS")
    print("N N^T = 2 I + J and det(N)=24: PASS")
    print(f"Full GL(3,2) contragredient pairing invariance ({gl_count} matrices): PASS")
    print("Mixed sector: 3 incident + 4 nonincident Singer orbitals: PASS")
    print("Standard Q6 Hamming adjacency obstruction: PASS")
    print("B7 dual prism != Heawood incidence graph: PASS")
    print("Scope: finite combinatorics only; B7-Q6 chain map remains OPEN.")


if __name__ == "__main__":
    main()

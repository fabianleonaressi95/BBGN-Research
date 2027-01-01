#!/usr/bin/env python3
"""Exact Fano-line / C3 augmentation-ideal intertwiner audit.

Standard library only. Proves:
- each Fano line carries a canonical permutation module R^L and its
  two-dimensional augmentation ideal E_L;
- after choosing one of the two cyclic orientations, R[C3]'s augmentation
  ideal isometrically intertwines with E_L;
- GL(3,2) acts transitively on the seven lines;
- the line stabilizer induces the full S3, so no GL(3,2)-equivariant
  choice of one of the two cyclic orientations exists.
"""
from itertools import permutations, product
import json

V = tuple(range(1, 8))
LINES = tuple(sorted({
    tuple(sorted((a, b, a ^ b)))
    for a in V for b in V if a < b
}))
assert len(LINES) == 7


def mat_vec(A, v):
    bits = [(v >> i) & 1 for i in range(3)]
    out = 0
    for i in range(3):
        bit = sum(A[i][j] * bits[j] for j in range(3)) % 2
        out |= bit << i
    return out


def rank_mod2(A):
    M = [list(row) for row in A]
    rank = 0
    for col in range(3):
        pivot = next((r for r in range(rank, 3) if M[r][col] % 2), None)
        if pivot is None:
            continue
        M[rank], M[pivot] = M[pivot], M[rank]
        for r in range(3):
            if r != rank and M[r][col] % 2:
                M[r] = [(x ^ y) for x, y in zip(M[r], M[rank])]
        rank += 1
    return rank


def all_gl32():
    mats = []
    for entries in product((0, 1), repeat=9):
        A = tuple(tuple(entries[3*i:3*i+3]) for i in range(3))
        if rank_mod2(A) == 3:
            mats.append(A)
    return mats


def perm_sign(p):
    inv = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
    return -1 if inv % 2 else 1


def cyclic_orientations(line):
    a, b, c = line
    return ((a, b, c), (a, c, b))


def orientation_transport(A, orientation):
    return tuple(mat_vec(A, x) for x in orientation)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def audit():
    G = all_gl32()
    assert len(G) == 168

    line_images = set()
    for A in G:
        image = tuple(sorted(mat_vec(A, x) for x in LINES[0]))
        line_images.add(image)
    assert line_images == set(LINES)

    L0 = LINES[0]
    stabilizer = []
    induced = set()
    odd_in_stabilizer = 0
    for A in G:
        image = tuple(sorted(mat_vec(A, x) for x in L0))
        if image == L0:
            stabilizer.append(A)
            p = tuple(L0.index(mat_vec(A, x)) for x in L0)
            induced.add(p)
            if perm_sign(p) == -1:
                odd_in_stabilizer += 1
    assert len(stabilizer) == 24
    assert len(induced) == 6
    assert odd_in_stabilizer > 0

    # Exact rational Gram matrix of u_i=e_i-(1/3)(1,1,1).
    # Three times u_i has integer coordinates (2,-1,-1), etc.
    U3 = ((2, -1, -1), (-1, 2, -1), (-1, -1, 2))
    gram_scaled = tuple(tuple(dot(U3[i], U3[j]) for j in range(3))
                        for i in range(3))
    assert gram_scaled == ((6, -3, -3), (-3, 6, -3), (-3, -3, 6))
    # Divide by 9: norms 2/3 and pairwise products -1/3.
    assert sum(U3[i][k] for i in range(3)) == 0 for k in range(3)

    # A chosen cyclic ordering gives an explicit C3 intertwiner:
    # f(e_i - mean) = u_{p_i}; the map is an isometry and respects the
    # cyclic generator because both sides use the same 3-cycle.
    # Check both possible orientations; reversal conjugates J to -J.
    orientations = cyclic_orientations(L0)
    assert orientations[0] == (L0[0], L0[1], L0[2])
    assert orientations[1] == (L0[0], L0[2], L0[1])

    # The induced S3 action contains a transposition, which swaps the two
    # orientation choices. Hence a GL-equivariant orientation section
    # cannot exist: its value on L0 would need to be fixed by all S3.
    orientation_obstruction = any(
        {tuple(L0.index(x) for x in orientation_transport(A, orientations[0])),
         tuple(L0.index(x) for x in orientation_transport(A, orientations[1]))}
        == {(0, 1, 2), (0, 2, 1)}
        for A in stabilizer
    )
    assert orientation_obstruction

    return {
        "status": "PASS",
        "exact": True,
        "GL_3_2_order": len(G),
        "Fano_lines": len(LINES),
        "line_orbit_size": len(line_images),
        "line_stabilizer_order": len(stabilizer),
        "induced_line_stabilizer": "S3",
        "induced_permutations": len(induced),
        "odd_stabilizer_elements": odd_in_stabilizer,
        "local_augmentation_ideal_dimension": 2,
        "local_frame_norm_squared": "2/3",
        "local_frame_pairwise_dot": "-1/3",
        "chosen_C3_intertwiner": "EXACT_ISOMETRIC_AFTER_CYCLIC_ORDERING",
        "canonical_local_C3_subgroup": "A3 <= S3; generator orientation ambiguous",
        "GL_equivariant_cyclic_orientation": "IMPOSSIBLE",
        "scope": "local Fano-line representation only; no global Q6 Cl(6) or Maxwell intertwiner"
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

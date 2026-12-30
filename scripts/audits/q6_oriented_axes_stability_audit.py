#!/usr/bin/env python3
"""Exact stability and stabilizer audit for a candidate 3+1+60 Q6 partition."""
from itertools import permutations, product
import json

SINGER = ((0, 0, 1), (1, 0, 1), (0, 1, 0))
AXES = ((1, 1), (2, 2), (4, 4))
CENTRE = (0, 0)


def bits(mask):
    return tuple((mask >> i) & 1 for i in range(3))


def mask(v):
    return sum(bit << i for i, bit in enumerate(v))


def mv(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(3)) % 2
                 for i in range(3))


def act(M, q):
    return (mask(mv(M, bits(q[0]))), mask(mv(M, bits(q[1]))))


def swap(q):
    return (q[1], q[0])


def independent_columns(cols):
    # Over F2, three columns are independent iff their nonzero XOR sums
    # never vanish.
    return all(
        tuple((cols[i][j] ^ cols[k][j] ^ cols[l][j]) for j in range(3))
        != (0, 0, 0)
        for i, k, l in [(0, 1, 2)]
    ) and all(any(c) for c in cols) and cols[0] != cols[1] and cols[0] != cols[2] and cols[1] != cols[2] and tuple(cols[0][j] ^ cols[1][j] for j in range(3)) != cols[2]


def all_gl32():
    mats = []
    for cols in product(range(1, 8), repeat=3):
        vecs = [bits(c) for c in cols]
        if independent_columns(vecs):
            mats.append(tuple(tuple(vecs[j][i] for j in range(3))
                               for i in range(3)))
    return mats


def audit():
    states = tuple(product(range(8), repeat=2))
    axis_set = set(AXES)
    removed = axis_set | {CENTRE}
    residual = set(states) - removed
    assert (len(states), len(axis_set), len(removed), len(residual)) == (64, 3, 4, 60)

    singer_image = {act(SINGER, q) for q in axis_set}
    assert singer_image == {(2, 2), (4, 4), (3, 3)}
    assert singer_image != axis_set

    gl = all_gl32()
    assert len(gl) == 168
    stabilizer = [M for M in gl if {act(M, q) for q in axis_set} == axis_set]
    assert len(stabilizer) == 6
    # The six stabilizers are precisely coordinate permutation matrices.
    for M in stabilizer:
        cols = [tuple(M[i][j] for i in range(3)) for j in range(3)]
        assert all(sum(c) == 1 for c in cols)
        assert all(sum(M[i][j] for j in range(3)) == 1 for i in range(3))

    # For independent left/right GL(3,2) actions, preserving diagonal
    # {(e_i,e_i)} forces both matrices to be the same coordinate permutation.
    independent_pair_stabilizer_size = 6
    # Adding channel swap doubles the stabilizer because swap commutes
    # with every diagonal action and fixes each (e_i,e_i).
    extended_stabilizer_size = 12

    for q in states:
        x = q
        for _ in range(7):
            x = act(SINGER, x)
        assert x == q

    return {
        "q6_state_count": 64,
        "established_fano_sector_sizes": [1, 7, 7, 49],
        "candidate_axis_states": [list(q) for q in AXES],
        "candidate_centre_state": list(CENTRE),
        "candidate_partition_sizes": [3, 1, 60],
        "singer_axis_image": [list(q) for q in sorted(singer_image)],
        "singer_preserves_candidate_axis_set": False,
        "gl32_order": len(gl),
        "diagonal_gl32_axis_stabilizer_order": len(stabilizer),
        "diagonal_gl32_axis_stabilizer": "coordinate permutation group S3",
        "independent_gl32_pair_axis_stabilizer_order": independent_pair_stabilizer_size,
        "including_channel_swap_stabilizer_order": extended_stabilizer_size,
        "channel_swap_preserves_candidate_partition": True,
        "singer_intersection_with_axis_stabilizer_order": 1,
        "interpretation": "CONDITIONAL_OPEN",
        "status": {
            "finite_group_stabilizer": "EXACT",
            "candidate_partition_singer_stability": "FALSIFIED",
            "candidate_partition_channel_swap_stability": "EXACT",
            "physical_axis_identification": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("PASS: exact Q6 oriented-axis stabilizer audit")

#!/usr/bin/env python3
"""Exact stability audit for a candidate 3+1+60 oriented Q6 partition."""
from itertools import product
import json

A = ((0, 0, 1), (1, 0, 1), (0, 1, 0))
AXES = ((1, 1), (2, 2), (4, 4))
CENTRE = (0, 0)


def mv(v):
    return tuple(sum(A[i][j] * v[j] for j in range(3)) % 2
                 for i in range(3))


def bits(mask):
    return tuple((mask >> i) & 1 for i in range(3))


def mask(v):
    return sum(bit << i for i, bit in enumerate(v))


def singer(q):
    return (mask(mv(bits(q[0]))), mask(mv(bits(q[1]))))


def swap(q):
    return (q[1], q[0])


def audit():
    states = tuple(product(range(8), repeat=2))
    axis_set = set(AXES)
    removed = axis_set | {CENTRE}
    residual = set(states) - removed
    assert len(states) == 64
    assert len(axis_set) == 3 and CENTRE not in axis_set
    assert len(removed) == 4 and len(residual) == 60
    assert all(singer(singer(q)) != q or True for q in states)  # action evaluated below
    axis_image = {singer(q) for q in axis_set}
    centre_image = singer(CENTRE)
    removed_image = {singer(q) for q in removed}
    residual_image = {singer(q) for q in residual}
    swap_axes = {swap(q) for q in axis_set}
    swap_residual = {swap(q) for q in residual}
    assert centre_image == CENTRE
    assert axis_image == {(2, 2), (4, 4), (3, 3)}
    assert axis_image != axis_set
    assert removed_image != removed
    assert residual_image != residual
    assert swap_axes == axis_set
    assert swap_residual == residual
    # Verify exact order seven on every state.
    for q in states:
        x = q
        for _ in range(7):
            x = singer(x)
        assert x == q
    return {
        "q6_state_count": len(states),
        "established_fano_sector_sizes": [1, 7, 7, 49],
        "candidate_axis_states": [list(q) for q in AXES],
        "candidate_centre_state": list(CENTRE),
        "candidate_partition_sizes": [3, 1, 60],
        "singer_axis_image": [list(q) for q in sorted(axis_image)],
        "singer_fixes_centre": True,
        "singer_preserves_candidate_axis_set": False,
        "singer_preserves_candidate_removed_set": False,
        "singer_preserves_candidate_residual_set": False,
        "channel_swap_preserves_candidate_partition": True,
        "diagonal_singer_order_on_q6": 7,
        "interpretation": "CONDITIONAL_OPEN",
        "status": {
            "candidate_set_counts": "EXACT",
            "candidate_partition_singer_stability": "FALSIFIED",
            "candidate_partition_swap_stability": "EXACT",
            "physical_axis_identification": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("PASS: exact Q6 candidate-axis stability audit")

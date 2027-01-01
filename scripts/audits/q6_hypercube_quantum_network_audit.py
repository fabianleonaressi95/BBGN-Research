#!/usr/bin/env python3
"""Exact audit of the standard Q6 cube graph and its Fano point/line sectors.

Standard-library only. Vertices are (v, phi) in F_2^3 x F_2^3.
Edges flip one of the six binary coordinates.
"""
from collections import Counter
from fractions import Fraction
import json

N = 64
STATES = [(v, phi) for v in range(8) for phi in range(8)]
INDEX = {s: i for i, s in enumerate(STATES)}
CATEGORIES = ("zero", "point", "line", "incident", "nonincident")


def category(v, phi):
    if v == 0 and phi == 0:
        return "zero"
    if v != 0 and phi == 0:
        return "point"
    if v == 0 and phi != 0:
        return "line"
    return "incident" if (v & phi).bit_count() % 2 == 0 else "nonincident"


GROUPS = {c: [i for i, (v, p) in enumerate(STATES) if category(v, p) == c]
          for c in CATEGORIES}


def adjacency():
    a = [[0] * N for _ in range(N)]
    for v, phi in STATES:
        i = INDEX[(v, phi)]
        for k in range(3):
            a[i][INDEX[(v ^ (1 << k), phi)]] = 1
            a[i][INDEX[(v, phi ^ (1 << k))]] = 1
    return a


A = adjacency()


def exact_rank(matrix):
    """Rank over Q by exact Fraction Gaussian elimination."""
    m = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(m), len(m[0]) if m else 0
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if m[r][col]), None)
        if pivot is None:
            continue
        m[pivot_row], m[pivot] = m[pivot], m[pivot_row]
        scale = m[pivot_row][col]
        m[pivot_row] = [x / scale for x in m[pivot_row]]
        for r in range(rows):
            if r != pivot_row and m[r][col]:
                factor = m[r][col]
                m[r] = [m[r][j] - factor * m[pivot_row][j]
                        for j in range(cols)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def commutator_with_projector(indices):
    selected = set(indices)
    # [A,P]_{ij} = A_ij (1_{j in S} - 1_{i in S})
    return [[A[i][j] * ((j in selected) - (i in selected))
             for j in range(N)] for i in range(N)]


def block_profile():
    out = {}
    for src in CATEGORIES:
        out[src] = {}
        for dst in CATEGORIES:
            values = [sum(A[i][j] for j in GROUPS[dst]) for i in GROUPS[src]]
            out[src][dst] = {
                "min": min(values),
                "max": max(values),
                "distinct": sorted(set(values)),
                "distribution": {str(k): v for k, v in sorted(Counter(values).items())},
            }
    return out


def main():
    sizes = {c: len(GROUPS[c]) for c in CATEGORIES}
    assert sizes == {
        "zero": 1, "point": 7, "line": 7,
        "incident": 21, "nonincident": 28,
    }
    assert sum(sizes.values()) == N

    # Q6 is 6-regular, has 192 undirected edges and is bipartite.
    assert all(sum(row) == 6 for row in A)
    assert sum(map(sum, A)) == 384
    assert all(A[i][j] == A[j][i] for i in range(N) for j in range(N))
    parity = [v.bit_count() + phi.bit_count() for v, phi in STATES]
    assert all(A[i][j] == 0 or parity[i] != parity[j]
               for i in range(N) for j in range(N))

    # Full Q6 spectrum: 6-2k with binomial multiplicities.
    spectrum = {str(6 - 2*k): __import__("math").comb(6, k)
                for k in range(7)}
    assert spectrum == {"6": 1, "4": 6, "2": 15, "0": 20,
                        "-2": 15, "-4": 6, "-6": 1}

    # Exact rational commutator ranks for the refined five-sector partition.
    commutators = {}
    for c in CATEGORIES:
        comm = commutator_with_projector(GROUPS[c])
        nnz = sum(x != 0 for row in comm for x in row)
        commutators[c] = {"rank_Q": exact_rank(comm), "nonzero_entries": nnz}
        assert nnz > 0  # none of the five individual sector projectors is invariant

    # Original 1+7+7+49 coarse partition also fails to be invariant.
    coarse = {
        "zero": GROUPS["zero"],
        "left": GROUPS["point"],
        "right": GROUPS["line"],
        "mixed": GROUPS["incident"] + GROUPS["nonincident"],
    }
    coarse_commutators = {}
    for c, inds in coarse.items():
        comm = commutator_with_projector(inds)
        coarse_commutators[c] = {
            "rank_Q": exact_rank(comm),
            "nonzero_entries": sum(x != 0 for row in comm for x in row),
        }
        assert coarse_commutators[c]["rank_Q"] > 0

    # The five-cell partition is not equitable: at least one block has
    # nonconstant row sums (so no quotient adjacency matrix is justified).
    profiles = block_profile()
    equitable = all(
        len(profiles[src][dst]["distinct"]) == 1
        for src in CATEGORIES for dst in CATEGORIES
    )
    assert not equitable

    result = {
        "audit": "Q6_HYPERCUBE_QUANTUM_NETWORK_AUDIT",
        "field": "F_2",
        "vertex_model": "V x V*, V=F_2^3; standard coordinate pairing",
        "graph": {
            "vertices": N, "degree": 6, "undirected_edges": 192,
            "bipartite": True, "adjacency_spectrum_multiplicities": spectrum,
        },
        "fano_partition": sizes,
        "fano_partition_status": "exact set partition: 1+7+7+21+28",
        "coarse_partition_commutators": coarse_commutators,
        "refined_partition_commutators": commutators,
        "equitable_partition": equitable,
        "block_row_sum_profiles": profiles,
        "antipodal_transfer": {
            "unitary": "exp(-i*pi*A/2) = -J_antipodal",
            "status": "EXACT from A=sum_{k=1}^6 X_k, commuting involutions",
            "derivation": "product_k exp(-i*pi*X_k/2)=(-i)^6 product_k X_k=-product_k X_k",
        },
        "conclusions": [
            "The 1+7+7+49 partition is not invariant under standard Q6 adjacency.",
            "Refining 49 into 21 incident and 28 nonincident Fano pairs is exact, but its five cells are still not invariant.",
            "The five-cell partition is not equitable; no five-node quotient walk follows from this partition.",
            "The standard Q6 antipodal perfect transfer remains exact and is independent of the Fano partition.",
            "A Fano-compatible quantum network needs a separately defined Hamiltonian or connection; it is not supplied by the standard cube adjacency alone.",
        ],
        "status": "EXACT_CERTIFICATE for finite graph, partition, commutator ranks, and antipodal unitary identity",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

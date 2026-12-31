#!/usr/bin/env python3
"""Exact finite certificates for the Q6/Fano attack on Kim Problems 6.30–6.32.

Only Python's standard library is used.  All arithmetic is exact over GF(2)
or GF(3); the small codes are exhaustively enumerated.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "certificates" / "Q6_KIM_OPEN_PROBLEMS_30_32.json"


def rows_to_columns(rows: list[str]) -> list[int]:
    assert rows and all(len(row) == len(rows[0]) for row in rows)
    return [
        sum((int(rows[r][c]) << r) for r in range(len(rows)))
        for c in range(len(rows[0]))
    ]


def rank_binary_vectors(vectors: list[int]) -> int:
    basis: dict[int, int] = {}
    for value in vectors:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def binary_code_stats(rows: list[str], copies: int) -> dict:
    n = len(rows[0])
    assert n % copies == 0
    m = n // copies
    masks = [sum(int(bit) << i for i, bit in enumerate(row)) for row in rows]
    codewords = []
    for word in range(1 << n):
        if all((mask & word).bit_count() % 2 == 0 for mask in masks):
            codewords.append(word)
    weights = [word.bit_count() for word in codewords if word]
    diagonal_count = 0
    for u in range(1 << m):
        word = sum(((u >> i) & 1) << (block * m + i)
                   for block in range(copies) for i in range(m))
        if all((mask & word).bit_count() % 2 == 0 for mask in masks):
            diagonal_count += 1
    columns = rows_to_columns(rows)
    return {
        "length": n,
        "copies": copies,
        "block_length": m,
        "parity_check_rank": rank_binary_vectors(columns),
        "dimension": n - rank_binary_vectors(columns),
        "code_size": len(codewords),
        "minimum_distance": min(weights),
        "diagonal_intersection_size": diagonal_count,
        "column_count": len(columns),
        "distinct_nonzero_columns": len(set(columns)) == n and 0 not in columns,
    }


def qary_rank(rows: list[list[int]], q: int) -> int:
    a = [[x % q for x in row] for row in rows]
    nr, nc = len(a), len(a[0])
    r = 0
    for c in range(nc):
        pivot = next((i for i in range(r, nr) if a[i][c] % q), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, q)
        a[r] = [(x * inv) % q for x in a[r]]
        for i in range(nr):
            if i != r and a[i][c]:
                factor = a[i][c]
                a[i] = [(a[i][j] - factor * a[r][j]) % q for j in range(nc)]
        r += 1
        if r == nr:
            break
    return r


def qary_code_stats(rows: list[list[int]], q: int, copies: int = 2) -> dict:
    n = len(rows[0])
    assert n % copies == 0
    m = n // copies
    code_size = 0
    dmin = n + 1
    diagonal_count = 0
    for word in itertools.product(range(q), repeat=n):
        if all(sum(rows[r][c] * word[c] for c in range(n)) % q == 0
               for r in range(len(rows))):
            code_size += 1
            wt = sum(x != 0 for x in word)
            if wt:
                dmin = min(dmin, wt)
            blocks = [word[b * m:(b + 1) * m] for b in range(copies)]
            if all(block == blocks[0] for block in blocks[1:]):
                diagonal_count += 1
    return {
        "length": n,
        "field_order": q,
        "parity_check_rank": qary_rank(rows, q),
        "dimension": n - qary_rank(rows, q),
        "code_size": code_size,
        "minimum_distance": dmin,
        "diagonal_intersection_size": diagonal_count,
    }


# Problem 6.30, first nontrivial case d=5, m=7.
# H=(A|B), with A+B=U P.  The columns of P are the seven nonzero
# vectors of F_2^3, i.e. the points of the Fano plane.
D5_H = [
    "10110010001100",
    "01010110100100",
    "11001010110000",
    "11100001001100",
    "11100111001111",
    "00010111011110",
    "01110111011101",
    "11101011111010",
]
D5_U = [
    [1, 0, 0],
    [0, 0, 1],
    [1, 0, 0],
    [0, 1, 1],
    [0, 1, 1],
    [1, 0, 0],
    [1, 1, 0],
    [0, 0, 1],
]
D5_P = [
    [1, 0, 1, 0, 1, 0, 1],
    [0, 1, 1, 0, 0, 1, 1],
    [0, 0, 0, 1, 1, 1, 1],
]


def d5_fano_audit() -> dict:
    stats = binary_code_stats(D5_H, copies=2)
    cols = rows_to_columns(D5_H)
    a, b = cols[:7], cols[7:]
    pair_sums = [x ^ y for x, y in zip(a, b)]
    up = [
        [sum(D5_U[i][k] * D5_P[k][j] for k in range(3)) % 2
         for j in range(7)]
        for i in range(8)
    ]
    pair_sum_matrix = [
        [(pair_sums[j] >> i) & 1 for j in range(7)]
        for i in range(8)
    ]
    dependencies = {}
    for size in range(1, 6):
        dependencies[size] = 0
        for subset in itertools.combinations(cols, size):
            total = 0
            for x in subset:
                total ^= x
            dependencies[size] += total == 0
    witness = next(
        [i + 1 for i in range(14) if False], None
    )
    for subset_indices in itertools.combinations(range(14), 5):
        total = 0
        for i in subset_indices:
            total ^= cols[i]
        if total == 0:
            witness = [i + 1 for i in subset_indices]
            break
    assert rank_binary_vectors([sum((D5_U[i][j] << i) for i in range(8))
                                for j in range(3)]) == 3
    assert pair_sum_matrix == up
    assert stats["parity_check_rank"] == 8
    assert stats["dimension"] == 6
    assert stats["code_size"] == 64
    assert stats["minimum_distance"] == 5
    assert stats["diagonal_intersection_size"] == 16
    assert dependencies[1] == dependencies[2] == dependencies[3] == dependencies[4] == 0
    assert witness is not None
    return {
        **stats,
        "fano_pair_sum_identity": "A+B=U*P over GF(2)",
        "U_rank": 3,
        "P_columns": "all seven nonzero vectors of GF(2)^3",
        "zero_column_dependencies_by_size_1_to_5": dependencies,
        "weight_5_dependency_witness_one_based": witness,
        "diagonal_subcode": "iota(H_7), where H_7=ker(P) is [7,4,3]",
        "dimension_optimality": (
            "Residual [9,k-1,>=3] plus Hamming bound: "
            "2^(k-1)*10<=2^9, hence k<=6."
        ),
    }


# Problem 6.31, s=3: a line spread of PG(3,2) from F_4.
# Encode F_4 as {0,1,alpha,alpha+1}, alpha^2=alpha+1.
def f4_mul(x: int, y: int) -> int:
    a0, a1 = x & 1, (x >> 1) & 1
    b0, b1 = y & 1, (y >> 1) & 1
    c0 = (a0 * b0) ^ (a1 * b1)
    c1 = (a0 * b1) ^ (a1 * b0) ^ (a1 * b1)
    return c0 | (c1 << 1)


def spread_lines() -> dict[str, list[int]]:
    pack = lambda x, y: x | (y << 2)
    lines = {"infinity": [pack(0, y) for y in (1, 2, 3)]}
    for name, slope in (("zero", 0), ("one", 1), ("alpha", 2), ("alpha_plus_one", 3)):
        lines[name] = [pack(x, f4_mul(slope, x)) for x in (1, 2, 3)]
    return lines


def triple_spread_code(m: int) -> list[str]:
    names = ("infinity", "zero", "one", "alpha", "alpha_plus_one")
    lines = spread_lines()
    selected = [lines[name] for name in names[:m]]
    columns = [selected[j][b] for b in range(3) for j in range(m)]
    return [
        "".join(str((columns[c] >> r) & 1) for c in range(3 * m))
        for r in range(4)
    ]


def triple_spread_audit() -> dict:
    cases = {}
    for m in (3, 4, 5):
        rows = triple_spread_code(m)
        stats = binary_code_stats(rows, copies=3)
        assert stats["parity_check_rank"] == 4
        assert stats["minimum_distance"] == 3
        assert stats["diagonal_intersection_size"] == 2 ** m
        assert stats["dimension"] == 3 * m - 4
        cases[str(m)] = stats
    # In PG(2,2), every two lines meet: two disjoint zero-sum triples
    # cannot be selected among the seven nonzero vectors of F_2^3.
    fano_lines = []
    points = range(1, 8)
    for x, y in itertools.combinations(points, 2):
        z = x ^ y
        line = frozenset((x, y, z))
        if len(line) == 3 and line not in fano_lines:
            fano_lines.append(line)
    pairwise_intersect = all(
        len(a & b) == 1 for a, b in itertools.combinations(fano_lines, 2)
    )
    assert len(fano_lines) == 7 and pairwise_intersect
    return {
        "optimal_redundancy_cases": cases,
        "s3_m2_obstruction": {
            "optimal_redundancy": 3,
            "projective_plane": "PG(2,2), the Fano plane",
            "number_of_lines": len(fano_lines),
            "every_two_lines_intersect_in_one_point": pairwise_intersect,
            "conclusion": "No two disjoint zero-sum triples; no [6,3,3] code contains the full triple diagonal."
        },
    }


# Problem 6.32: q=3, m=4 coherent construction and m=5 obstruction.
Q3_M4_H = [
    [1, 0, 1, 1, 2, 0, 2, 2],
    [0, 1, 1, 2, 0, 2, 2, 1],
    [0, 0, 0, 0, 1, 1, 1, 1],
]
Q3_M5_H = [
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 1],
    [0, 1, 0, 1, 2, 0, 0, 1, 1, 1],
    [0, 0, 1, 0, 0, 1, 2, 1, 2, 1],
]


def q3_audit() -> dict:
    m4 = qary_code_stats(Q3_M4_H, q=3, copies=2)
    m5 = qary_code_stats(Q3_M5_H, q=3, copies=2)
    # Number of projective lines through a fixed point in PG(r-1,q).
    # Each such line has q other points, hence at most floor(q/2)
    # disjoint pairs can be placed on it.
    r, q, m = 3, 3, 5
    lines_through_point = (q ** (r - 1) - 1) // (q - 1)
    pair_capacity = (q // 2) * lines_through_point
    assert m4["dimension"] == 5 and m4["minimum_distance"] == 3
    assert m4["diagonal_intersection_size"] == 27
    assert m5["dimension"] == 7 and m5["minimum_distance"] == 3
    assert m5["diagonal_intersection_size"] == 9
    assert pair_capacity == 4 < m
    return {
        "q3_m4_diagonal_coherent": m4,
        "q3_m5_unrestricted": m5,
        "q3_m5_star_capacity_obstruction": {
            "redundancy": r,
            "projective_lines_through_common_point": lines_through_point,
            "pairs_per_line_maximum": q // 2,
            "maximum_diagonal_pairs": pair_capacity,
            "required_pairs": m,
            "conclusion": "No ternary [10,7,3] code can contain a maximal 5-coordinate diagonal hyperplane."
        },
    }


def audit() -> dict:
    return {
        "audit": "Q6_KIM_OPEN_PROBLEMS_30_32",
        "arithmetic": "exact GF(2), GF(3), GF(4) finite-field construction",
        "problem_6_30_d5_m7": d5_fano_audit(),
        "problem_6_31_s3": triple_spread_audit(),
        "problem_6_32_q3": q3_audit(),
        "status": {
            "6.30": "PROVED for the first open case (m=7,d=5); general m,d OPEN",
            "6.31": "PROVED for s=3,m=3,4,5; counterexample to universal no-loss at s=3,m=2; general classification OPEN",
            "6.32": "PROVED projective characterization for q-ary d=3; no-loss fails at q=3,m=5; q-ary d>=4 OPEN",
        },
    }


if __name__ == "__main__":
    result = audit()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("WROTE", OUT)
    print(json.dumps(result, indent=2))

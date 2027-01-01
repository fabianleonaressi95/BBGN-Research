#!/usr/bin/env python3
"""Deterministic CNOT-count search for the Q6 <-> DQI 12-bit linear map.

This is a small synthesis experiment, not a quantum compiler or an optimality
proof. It compares ordinary Gauss-Jordan elimination with 50,000 seeded input
wire permutations. Every wire permutation is charged as SWAP = 3 CNOTs.
"""
import random

# Columns of the tower-coordinate -> Q6-coordinate map M.
COLS = (
    0x001, 0x024, 0x02f, 0x039, 0x031, 0x036,
    0xd08, 0x847, 0xe3e, 0x2ad, 0xb8c, 0x074,
)
N = 12
SEED = 20270101
TRIALS = 50_000


def rows_from_columns(cols):
    return [
        sum(((cols[j] >> i) & 1) << j for j in range(N))
        for i in range(N)
    ]


def permute_columns(rows, permutation):
    return [
        sum(((row >> permutation[j]) & 1) << j for j in range(N))
        for row in rows
    ]


def permutation_swaps(permutation):
    """Minimum number of transpositions implementing this permutation."""
    seen = set()
    cycles = 0
    for start in range(N):
        if start not in seen:
            cycles += 1
            j = start
            while j not in seen:
                seen.add(j)
                j = permutation[j]
    return N - cycles


def gauss_jordan(rows):
    """Return row-XOR count, row-SWAP count, and reduced identity matrix."""
    work = rows[:]
    xors = 0
    swaps = 0
    for col in range(N):
        pivot = next(
            (r for r in range(col, N) if (work[r] >> col) & 1),
            None,
        )
        if pivot is None:
            raise ValueError("singular matrix")
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            swaps += 1
        for row in range(N):
            if row != col and ((work[row] >> col) & 1):
                work[row] ^= work[col]
                xors += 1
    assert work == [1 << i for i in range(N)]
    return xors, swaps


def invert_binary_matrix(rows):
    work = [[rows[i], 1 << i] for i in range(N)]
    for col in range(N):
        pivot = next(
            (r for r in range(col, N) if (work[r][0] >> col) & 1),
            None,
        )
        if pivot is None:
            raise ValueError("singular matrix")
        work[col], work[pivot] = work[pivot], work[col]
        for row in range(N):
            if row != col and ((work[row][0] >> col) & 1):
                work[row][0] ^= work[col][0]
                work[row][1] ^= work[col][1]
    return [entry[1] for entry in work]


def multiply_binary_matrices(left, right):
    """Rows of left/right; return rows of left*right over GF(2)."""
    out = []
    for row in left:
        value = 0
        for j in range(N):
            if (row >> j) & 1:
                value ^= right[j]
        out.append(value)
    return out


def evaluate(rows, permutation):
    permuted = permute_columns(rows, permutation)
    xors, row_swaps = gauss_jordan(permuted)
    input_swaps = permutation_swaps(permutation)
    # Row and input-wire swaps are each charged at three CNOTs.
    cost = xors + 3 * row_swaps + 3 * input_swaps
    return cost, xors, row_swaps, input_swaps, permuted


def main():
    matrix = rows_from_columns(COLS)
    inverse = invert_binary_matrix(matrix)
    identity = [1 << i for i in range(N)]
    assert multiply_binary_matrices(matrix, inverse) == identity
    assert multiply_binary_matrices(inverse, matrix) == identity

    natural = evaluate(matrix, tuple(range(N)))
    best = (natural[0], tuple(range(N)), natural)
    best_nonidentity = None

    rng = random.Random(SEED)
    for _ in range(TRIALS):
        permutation = list(range(N))
        rng.shuffle(permutation)
        result = evaluate(matrix, tuple(permutation))
        if result[0] < best[0]:
            best = (result[0], tuple(permutation), result)
        if tuple(permutation) != tuple(range(N)):
            if best_nonidentity is None or result[0] < best_nonidentity[0]:
                best_nonidentity = (result[0], tuple(permutation), result)

    cost, permutation, result = best
    _, xors, row_swaps, input_swaps, permuted = result

    # Check the exact factorization M = (M P) P^{-1}.
    # The row-reduction sequence certifies that M P is invertible;
    # reversing those row operations realizes M P.
    p_inverse_rows = [
        sum((1 << j) for j in range(N) if permutation[j] == i)
        for i in range(N)
    ]
    reconstructed = multiply_binary_matrices(permuted, p_inverse_rows)
    assert reconstructed == matrix

    print(f"BASELINE identity input order: {natural[0]} CNOT")
    print(f"  row XOR={natural[1]}, row SWAP={natural[2]}, input SWAP=0")
    print(f"SEARCH: {TRIALS} seeded input permutations (seed={SEED})")
    print(f"BEST FOUND: {cost} CNOT")
    print(f"  row XOR={xors}, row SWAP={row_swaps}, input SWAP={input_swaps}")
    print(f"  permutation={list(permutation)}")
    if best_nonidentity is not None:
        nc, np, nr = best_nonidentity
        print(f"BEST NON-IDENTITY SAMPLE: {nc} CNOT")
        print(f"  row XOR={nr[1]}, row SWAP={nr[2]}, input SWAP={nr[3]}")
        print(f"  permutation={list(np)}")
    print("PASS: exact 12x12 matrix factorization reconstructed")
    print("LIMIT: heuristic sample only; no global optimality claim")


if __name__ == "__main__":
    main()

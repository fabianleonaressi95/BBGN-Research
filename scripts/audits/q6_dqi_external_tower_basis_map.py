#!/usr/bin/env python3
"""Exact basis isomorphism: GF(((2^3)^2)^2) tower -> Q6 GF(64)^2.

Standard-library only; independent arithmetic audit, not a circuit implementation.
"""
from itertools import product

MOD12 = (1 << 12) | (1 << 6) | (1 << 4) | (1 << 1) | 1
PRIME_FACTORS = (3, 5, 7, 13)


def mul_poly(a, b, mod, degree):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & (1 << degree):
            a ^= mod
    return out


def mul12(a, b):
    return mul_poly(a, b, MOD12, 12)


def pow12(a, n):
    out = 1
    while n:
        if n & 1:
            out = mul12(out, a)
        a = mul12(a, a)
        n >>= 1
    return out


def mul8(a, b):
    return mul_poly(a, b, 0b1011, 3)


def trace8(x):
    out, term = 0, x
    for _ in range(3):
        out ^= term
        term = mul8(term, term)
    return out


LAMBDA = next(x for x in range(1, 8) if trace8(x) == 1)


def mul64_tower(x, y):
    x0, x1, y0, y1 = x & 7, x >> 3, y & 7, y >> 3
    p0, p1 = mul8(x0, y0), mul8(x1, y1)
    p2 = mul8(x0 ^ x1, y0 ^ y1)
    return (p0 ^ mul8(LAMBDA, p1)) | ((p2 ^ p0) << 3)


def trace64(x):
    out, term = 0, x
    for _ in range(6):
        out ^= term
        term = mul64_tower(term, term)
    return out


MU = next(x for x in range(1, 64) if trace64(x) == 1)


def mul_tower(x, y):
    x0, x1, y0, y1 = x & 63, x >> 6, y & 63, y >> 6
    p0, p1 = mul64_tower(x0, y0), mul64_tower(x1, y1)
    p2 = mul64_tower(x0 ^ x1, y0 ^ y1)
    return (p0 ^ mul64_tower(MU, p1)) | ((p2 ^ p0) << 6)


def pow_tower(x, n):
    out = 1
    while n:
        if n & 1:
            out = mul_tower(out, x)
        x = mul_tower(x, x)
        n >>= 1
    return out


def apply_cols(cols, value):
    out = 0
    bit = 0
    while value:
        if value & 1:
            out ^= cols[bit]
        value >>= 1
        bit += 1
    return out


def inverse_cols(cols, n):
    rows = []
    for i in range(n):
        left = sum(((cols[j] >> i) & 1) << j for j in range(n))
        rows.append([left, 1 << i])
    for c in range(n):
        pivot = next((i for i in range(c, n) if (rows[i][0] >> c) & 1), None)
        assert pivot is not None, "singular binary basis matrix"
        rows[c], rows[pivot] = rows[pivot], rows[c]
        for i in range(n):
            if i != c and ((rows[i][0] >> c) & 1):
                rows[i][0] ^= rows[c][0]
                rows[i][1] ^= rows[c][1]
    result = [0] * n
    for i in range(n):
        for j in range(n):
            if (rows[i][1] >> j) & 1:
                result[j] |= 1 << i
    return result


def main():
    # Q6 coordinates: a + b*alpha, with a,b in basis (1,beta,...,beta^5).
    alpha = 0x02
    assert pow12(alpha, 4095) == 1
    assert all(pow12(alpha, 4095 // p) != 1 for p in PRIME_FACTORS)
    beta = pow12(alpha, 65)
    assert pow12(beta, 63) == 1
    assert pow12(beta, 21) != 1 and pow12(beta, 9) != 1
    q6_basis = [pow12(beta, i) for i in range(6)]
    q6_basis += [mul12(alpha, pow12(beta, i)) for i in range(6)]
    q6_from_field = inverse_cols(q6_basis, 12)

    # Same deterministic primitive element and root convention as the public tower.
    g = next(x for x in range(2, 4096)
             if all(pow_tower(x, 4095 // p) != 1 for p in PRIME_FACTORS))
    g_powers = [1]
    for _ in range(12):
        g_powers.append(mul_tower(g_powers[-1], g))
    relation = apply_cols(inverse_cols(g_powers[:12], 12), g_powers[12])

    def is_root(candidate):
        acc, power = 0, 1
        for k in range(12):
            if (relation >> k) & 1:
                acc ^= power
            power = mul12(power, candidate)
        return acc == power

    root = next(x for x in range(2, 4096) if is_root(x))
    logarithm, value = {}, 1
    for exponent in range(4095):
        logarithm[value] = exponent
        value = mul_tower(value, g)
    assert len(logarithm) == 4095

    tower_to_polynomial = [
        pow12(root, logarithm[1 << j]) for j in range(12)
    ]
    tower_to_q6 = [apply_cols(q6_from_field, col)
                   for col in tower_to_polynomial]
    q6_to_tower = inverse_cols(tower_to_q6, 12)

    assert LAMBDA == 1 and MU == 8
    assert len({apply_cols(tower_to_q6, x) for x in range(4096)}) == 4096
    assert all(apply_cols(q6_to_tower, apply_cols(tower_to_q6, 1 << j))
               == (1 << j) for j in range(12))

    # Multiplication is GF(2)-bilinear: all 12x12 basis pairs suffice.
    for i, j in product(range(12), repeat=2):
        x, y = 1 << i, 1 << j
        lhs = apply_cols(tower_to_q6, mul_tower(x, y))
        fx = apply_cols(tower_to_polynomial, x)
        fy = apply_cols(tower_to_polynomial, y)
        rhs = apply_cols(q6_from_field, mul12(fx, fy))
        assert lhs == rhs

    print("PASS: deterministic tower parameters lambda=1, mu=8")
    print(f"PASS: primitive tower generator g=0x{g:03x}; polynomial root=0x{root:03x}")
    print("PASS: invertible 12x12 map and all 4096 distinct coordinate images")
    print("PASS: field-multiplication homomorphism on all 144 binary basis pairs")
    # Register-scheduling audit: expose the 6+6 block structure of the map.
    matrix_rows = [
        sum(((tower_to_q6[j] >> i) & 1) << j for j in range(12))
        for i in range(12)
    ]
    lower_left = [
        [(matrix_rows[i] >> j) & 1 for j in range(6)]
        for i in range(6, 12)
    ]
    assert all(not any(row) for row in lower_left), (
        "the selected map unexpectedly mixes the GF(64) subfield into "
        "the quotient coordinate"
    )

    def binary_rank(block):
        work = [sum(bit << j for j, bit in enumerate(row)) for row in block]
        rank = 0
        for col in range(len(block[0])):
            pivot = next((r for r in range(rank, len(work))
                          if (work[r] >> col) & 1), None)
            if pivot is None:
                continue
            work[rank], work[pivot] = work[pivot], work[rank]
            for r in range(len(work)):
                if r != rank and ((work[r] >> col) & 1):
                    work[r] ^= work[rank]
            rank += 1
        return rank

    def row_reduction_cost(rows):
        work = rows[:]
        swaps = xors = 0
        for col in range(len(work)):
            pivot = next((r for r in range(col, len(work))
                          if (work[r] >> col) & 1), None)
            assert pivot is not None
            if pivot != col:
                work[col], work[pivot] = work[pivot], work[col]
                swaps += 1
            for r in range(len(work)):
                if r != col and ((work[r] >> col) & 1):
                    work[r] ^= work[col]
                    xors += 1
        assert work == [1 << i for i in range(len(work))]
        return xors, swaps

    upper_left = [[(matrix_rows[i] >> j) & 1 for j in range(6)]
                  for i in range(6)]
    upper_right = [[(matrix_rows[i] >> (j + 6)) & 1 for j in range(6)]
                   for i in range(6)]
    lower_right = [[(matrix_rows[i] >> (j + 6)) & 1 for j in range(6)]
                   for i in range(6, 12)]
    assert binary_rank(upper_left) == 6
    assert binary_rank(upper_right) == 6
    assert binary_rank(lower_right) == 6
    xor_count, swap_count = row_reduction_cost(matrix_rows)

    print("PASS: 6+6 block structure; lower-left block is zero")
    print("PASS: subfield, cross-coupling, and quotient blocks each have rank 6")
    print(f"LINEAR SYNTHESIS BASELINE: {xor_count} row-XORs + {swap_count} wire swaps")
    print("This is a Gaussian-elimination synthesis count, not a CNOT optimum.")
\n    print("tower-coordinate basis vector -> Q6-coordinate image:")
    for j, col in enumerate(tower_to_q6):
        print(f"  e{j:02d} -> 0x{col:03x}")
    print("inverse columns:")
    for j, col in enumerate(q6_to_tower):
        print(f"  e{j:02d} -> 0x{col:03x}")


if __name__ == "__main__":
    main()

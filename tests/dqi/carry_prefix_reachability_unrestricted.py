#!/usr/bin/env python3
"""Exact arithmetic supporting prefix reachability on unrestricted DQI registers.

This is not a legal-challenge-sample witness. It certifies the exact group-6
pole coefficient for a chosen prefix head bank and the rank of the pinned
70x70 initial map. The companion dossier explains the source-level
bijectivity argument for groups 0..5 and the L6 preimage.
"""

MOD = 0x1053
K = 2048


def gf12_mul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0x1000:
            a ^= MOD
    return out & 0xFFF


def gf12_pow(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1:
            out = gf12_mul(out, a)
        a = gf12_mul(a, a)
        n >>= 1
    return out


def kappa(i: int) -> int:
    c = 2 * i
    return gf12_mul(c, c) ^ c ^ K


def gf24_mul(x: int, y: int) -> int:
    a, b = x & 0xFFF, x >> 12
    c, d = y & 0xFFF, y >> 12
    bd = gf12_mul(b, d)
    low = gf12_mul(a, c) ^ gf12_mul(K, bd)
    high = gf12_mul(a, d) ^ gf12_mul(b, c) ^ bd
    return low | (high << 12)


def gf24_inv(x: int) -> int:
    a, b = x & 0xFFF, x >> 12
    norm = gf12_mul(a, a) ^ gf12_mul(a, b) ^ gf12_mul(K, gf12_mul(b, b))
    assert norm
    ni = gf12_pow(norm, 4094)
    return gf12_mul(a ^ b, ni) | (gf12_mul(b, ni) << 12)


def scale24(x: int, q: int) -> int:
    return gf12_mul(x & 0xFFF, q) | (gf12_mul(x >> 12, q) << 12)


def pole_chain(group: int, heads: list[int], initial_n: int) -> tuple[int, int]:
    """Return (D,N) after the exact pole-relevant external-chain recurrence."""
    D, N = 1, initial_n
    for j, H in enumerate(heads):
        q = kappa(j // 2) ^ kappa(group)
        a, b = H & 0xFFF, H >> 12
        h_eff = (a ^ gf12_mul(2 * group, b)) | (b << 12)
        N ^= h_eff if j == 0 else gf24_mul(h_eff, D)
        D, N = N, D
        N = scale24(N, q)
    return D, N


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] ^= gf24_mul(x, y)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def synthetic(poly: list[int], gamma: int) -> tuple[list[int], int]:
    q = [0] * (len(poly) - 1)
    q[-1] = poly[-1]
    for i in reversed(range(len(q) - 1)):
        q[i] = poly[i + 1] ^ gf24_mul(gamma, q[i + 1])
    remainder = poly[0] ^ gf24_mul(gamma, q[0])
    return q, remainder


def initial_matrix_rank() -> int:
    """Rebuild the pinned q18 geometry matrix and compute rank over GF(2^12)."""
    P = [0, 0, 1]
    groups = []
    for i in range(17):
        c = 2 * i
        kap = kappa(i)
        gamma = c | 4096
        groups.append((gamma, kap))
        P = poly_mul(P, [kap, 1, 1])
        P = poly_mul(P, [kap, 1, 1])

    rows = []
    for gamma, _ in groups:
        Q = P[:]
        for _ in range(2):
            Q, remainder = synthetic(Q, gamma)
            assert remainder == 0
            padded = Q + [0] * (70 - len(Q))
            rows.append([x & 0xFFF for x in padded])
            rows.append([x >> 12 for x in padded])
    rows.append(P[1:] + [0] * (71 - len(P)))
    rows.append(P[2:] + [0] * (72 - len(P)))
    assert len(rows) == 70 and all(len(row) == 70 for row in rows)

    a = [row[:] for row in rows]
    rank = 0
    for col in range(70):
        pivot = next((r for r in range(rank, 70) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = gf12_pow(a[rank][col], 4094)
        a[rank] = [gf12_mul(x, inv) for x in a[rank]]
        for r in range(70):
            if r != rank and a[r][col]:
                factor = a[r][col]
                a[r] = [x ^ gf12_mul(factor, y) for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def main() -> None:
    # Groups 0..5 have no zero q_{j,g}; all their data maps are invertible
    # compositions of nonzero scalings, shears, zero-safe jets and inverse24.
    assert all(kappa(j // 2) ^ kappa(g) for g in range(1, 6) for j in range(2 * g))

    # Group 6 can be forced onto its pole branch with H_1=1 and other heads 0.
    heads6 = [0] * 12
    heads6[1] = 1
    d6_at_zero, _ = pole_chain(6, heads6, 0)
    d6_at_one, _ = pole_chain(6, heads6, 1)
    alpha = d6_at_zero ^ d6_at_one
    alpha_inverse = gf24_inv(alpha)
    n6_input = gf24_mul(d6_at_zero, alpha_inverse)
    d6, n6_before_cswap = pole_chain(6, heads6, n6_input)

    q6 = [kappa(j // 2) ^ kappa(6) for j in range(12)]
    q6_product = 1
    for q in q6:
        assert q != 0
        q6_product = gf12_mul(q6_product, q)

    assert (d6_at_zero, d6_at_one, alpha, alpha_inverse) == (
        0x083C, 0x008A, 0x08B6, 0x03DE
    )
    assert n6_input == 0x005C
    assert (d6, n6_before_cswap) == (0, 0x04C2)
    assert q6_product == 0x0D2C

    # P6=1, so the source cswap puts D6=0 into N6. The zero-preserving
    # normalization and local shear therefore make H_12=N6_out=0.
    n6_after_cswap = d6
    assert n6_after_cswap == 0

    # The group-6 L map is affine with nonzero linear coefficient q6_product;
    # normalization and inverse24/local shears are bijections for D_after=0x4C2.
    # Hence an L6 input exists giving H_13=L6_out=0.

    # Rebuild the 70x70 initial geometry matrix: its rank proves that every
    # unrestricted pre-extraction 70-word bank has an S preimage.
    rank = initial_matrix_rank()
    assert rank == 70

    print("EXACT UNRESTRICTED PREFIX REACHABILITY SUPPORT")
    print(f"D6(N6=0)          = 0x{d6_at_zero:06x}")
    print(f"D6(N6=1)          = 0x{d6_at_one:06x}")
    print(f"affine coefficient = 0x{alpha:06x}")
    print(f"inverse coefficient= 0x{alpha_inverse:06x}")
    print(f"chosen N6 input    = 0x{n6_input:06x}")
    print(f"D6                = 0x{d6:06x}")
    print(f"N6 before cswap   = 0x{n6_before_cswap:06x}")
    print(f"N6 after cswap    = 0x{n6_after_cswap:06x}")
    print(f"product q_j,6     = 0x{q6_product:03x}")
    print(f"initial matrix rank = {rank}/70")
    print("Conclusion: the sequential witness is reachable on the unrestricted 70-word register domain.")
    print("Legal challenge-sample reachability remains a separate question.")


if __name__ == "__main__":
    main()

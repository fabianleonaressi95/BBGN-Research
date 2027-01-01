#!/usr/bin/env python3
"""Exact unrestricted-prefix support aligned to q18 source indexing.

Groups gi=0..7 are ordinary nodes; homogeneous pole chains begin at gi=8.
This certifies unrestricted register reachability only, not a legal
RS-syndrome preimage.
"""
MOD = 0x1053
K = 2048

def gf12_mul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1: out ^= a
        b >>= 1
        a <<= 1
        if a & 0x1000: a ^= MOD
    return out & 0xFFF

def gf12_pow(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1: out = gf12_mul(out, a)
        a = gf12_mul(a, a)
        n >>= 1
    return out

def kappa(i: int) -> int:
    c = 2 * i
    return gf12_mul(c, c) ^ c ^ K

def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] ^= gf12_mul(x, y)
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out

def synthetic(poly: list[int], gamma: int) -> tuple[list[int], int]:
    q = [0] * (len(poly) - 1)
    q[-1] = poly[-1]
    for i in reversed(range(len(q) - 1)): q[i] = poly[i + 1] ^ gf12_mul(gamma, q[i + 1])
    return q, poly[0] ^ gf12_mul(gamma, q[0])

def initial_matrix_rank() -> int:
    P = [0, 0, 1]
    groups = []
    for i in range(17):
        c = 2 * i
        kap = kappa(i)
        gamma = c | 4096
        groups.append(gamma)
        P = poly_mul(P, [kap, 1, 1])
        P = poly_mul(P, [kap, 1, 1])
    rows = []
    for gamma in groups:
        Q = P[:]
        for _ in range(2):
            Q, remainder = synthetic(Q, gamma)
            assert remainder == 0
            padded = Q + [0] * (70 - len(Q))
            rows.extend([[x & 0xFFF for x in padded], [x >> 12 for x in padded]])
    rows.append(P[1:] + [0] * (71 - len(P)))
    rows.append(P[2:] + [0] * (72 - len(P)))
    assert len(rows) == 70 and all(len(row) == 70 for row in rows)
    a, rank = [row[:] for row in rows], 0
    for col in range(70):
        pivot = next((r for r in range(rank, 70) if a[r][col]), None)
        if pivot is None: continue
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
    for g in range(1, 8):
        qs = [kappa(j // 2) ^ kappa(g) for j in range(2 * g)]
        assert all(q != 0 for q in qs)
        correction = 0
        for q in qs: correction ^= gf12_pow(q, 4094)
        assert correction == 0

    # Each ordinary node gi=0..7 is invertible for fixed earlier heads:
    # reversible translations/shears, jet_forward with jet_reverse, and
    # nonzero field scalings. It writes only its own four words. Therefore
    # H_0..H_15 (the first 32 words after the prefix) are freely prescribable
    # by backward inversion; words 32..35 (N8,L8) are untouched.
    rank = initial_matrix_rank()
    assert rank == 70
    print("EXACT UNRESTRICTED PREFIX SUPPORT")
    print("ordinary-node groups gi=0..7: all q nonzero; inverse correction sum = 0")
    print(f"initial 70x70 map rank = {rank}/70")
    print("Conclusion: group-8 local witness has an unrestricted S-register preimage.")
    print("Legal RS-syndrome reachability remains OPEN.")

if __name__ == "__main__":
    main()

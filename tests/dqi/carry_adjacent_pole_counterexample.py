#!/usr/bin/env python3
"""Exact sequential counterexample on the first two q18 homogeneous nodes.

The pinned source has EXTERNAL_HOMOGENEOUS = frozenset(range(8, 17));
therefore the first two homogeneous nodes are zero-based groups 8 and 9.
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

def gf24_mul(x: int, y: int) -> int:
    a, b = x & 0xFFF, x >> 12
    c, d = y & 0xFFF, y >> 12
    bd = gf12_mul(b, d)
    return (gf12_mul(a, c) ^ gf12_mul(K, bd)) | ((gf12_mul(a, d) ^ gf12_mul(b, c) ^ bd) << 12)

def gf24_inv(x: int) -> int:
    a, b = x & 0xFFF, x >> 12
    norm = gf12_mul(a, a) ^ gf12_mul(a, b) ^ gf12_mul(K, gf12_mul(b, b))
    assert norm
    ni = gf12_pow(norm, 4094)
    return gf12_mul(a ^ b, ni) | (gf12_mul(b, ni) << 12)

def scale24(x: int, q: int) -> int:
    return gf12_mul(x & 0xFFF, q) | (gf12_mul(x >> 12, q) << 12)

def pole_chain(group: int, heads: list[int], initial_n: int) -> tuple[int, int]:
    D, N = 1, initial_n
    for j, H in enumerate(heads):
        q = kappa(j // 2) ^ kappa(group)
        a, b = H & 0xFFF, H >> 12
        h_eff = (a ^ gf12_mul(2 * group, b)) | (b << 12)
        N ^= h_eff if j == 0 else gf24_mul(h_eff, D)
        D, N = N, D
        N = scale24(N, q)
    return D, N

def main() -> None:
    heads8 = [0] * 16
    heads8[1] = 1
    d8_at_zero, _ = pole_chain(8, heads8, 0)
    d8_at_one, _ = pole_chain(8, heads8, 1)
    alpha = d8_at_zero ^ d8_at_one
    n8_in = gf24_mul(d8_at_zero, gf24_inv(alpha))
    d8, n8_pre_cswap = pole_chain(8, heads8, n8_in)
    p8 = int(d8 == 0)
    n8_out = d8 if p8 else n8_pre_cswap
    assert (d8_at_zero, d8_at_one, alpha, n8_in) == (0x6AC, 0x2BE, 0x412, 0x110)
    assert (d8, n8_pre_cswap, p8, n8_out) == (0, 0xBE7, 1, 0)

    h17_values = [0, 1, 0x123456, 0xABCDEF, 0xFFFFFF]
    d9_values = [pole_chain(9, heads8 + [n8_out, l8], 0)[0] for l8 in h17_values]
    assert d9_values == [0x7BB] * len(h17_values)
    p9, z_n8 = int(d9_values[0] == 0), int(n8_out == 0)
    rhs = p9 & z_n8
    assert (p8, n8_out, p9, z_n8, rhs) == (1, 0, 0, 1, 0)
    assert kappa(0) ^ kappa(8) == 0x412
    assert kappa(0) ^ kappa(9) == 0x7BB

    print("EXACT SOURCE-ALIGNED SEQUENTIAL COUNTEREXAMPLE")
    print("homogeneous node indices = 8 -> 9")
    print(f"D8(N8=0)           = 0x{d8_at_zero:06x}")
    print(f"D8(N8=1)           = 0x{d8_at_one:06x}")
    print(f"affine coefficient = 0x{alpha:06x}")
    print(f"chosen N8 input    = 0x{n8_in:06x}")
    print(f"D8                = 0x{d8:06x}")
    print(f"N8 before cswap   = 0x{n8_pre_cswap:06x}")
    print(f"P8                = {p8}")
    print(f"N8 after cswap    = 0x{n8_out:06x}")
    print(f"D9                = 0x{d9_values[0]:06x}")
    print(f"P9                = {p9}")
    print(f"Z24(N8)           = {z_n8}")
    print(f"P9 AND Z24(N8)    = {rhs}")
    print(f"H17 invariance    = {len(set(d9_values)) == 1}")
    print("Conclusion: adjacent-pole recurrence fails on the first two homogeneous nodes.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact local counterexample to the unrestricted adjacent-pole carry identity.

This models only the pole-relevant (D,N) state of the recovered
DQI-39 external_node_chain. The 24-bit Frobenius square and inverse-square
surrounding the L update cancel on D; external_corrected_product changes L
only. Therefore the pole recurrence below is exact for that source-level
transition.

Important boundary: this is a counterexample on the unrestricted local
register domain. It does NOT by itself prove that the witness is reachable
after the preceding extraction prefix (groups 0..6). That prefix-image
question remains open and is stated explicitly in the accompanying dossier.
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
    """Multiply a+b*y and c+d*y, with y^2+y=K."""
    a, b = x & 0xFFF, x >> 12
    c, d = y & 0xFFF, y >> 12
    bd = gf12_mul(b, d)
    low = gf12_mul(a, c) ^ gf12_mul(K, bd)
    high = gf12_mul(a, d) ^ gf12_mul(b, c) ^ bd
    return low | (high << 12)


def scale24(x: int, q: int) -> int:
    return gf12_mul(x & 0xFFF, q) | (gf12_mul(x >> 12, q) << 12)


def pole_after_chain(group: int, heads: list[int], initial_n: int) -> int:
    """Return final D for the recovered external_chain_step pole path."""
    D, N = 1, initial_n
    for j, H in enumerate(heads):
        q = kappa(j // 2) ^ kappa(group)
        a, b = H & 0xFFF, H >> 12
        ct = 2 * group
        h_eff = (a ^ gf12_mul(ct, b)) | (b << 12)
        # For j=0, D=1, so N += H_eff is H_eff*D.
        # For j>0, external_mul_head accumulates H_eff*D into N.
        N ^= h_eff if j == 0 else gf24_mul(h_eff, D)
        D, N = N, D
        N = scale24(N, q)
    return D


def main() -> None:
    heads7 = [0] * 14
    heads7[1] = 1
    n7 = 0x05A
    l7 = 0
    heads8 = heads7 + [n7, l7]
    n8 = 0

    d7 = pole_after_chain(7, heads7, n7)
    d8 = pole_after_chain(8, heads8, n8)

    assert kappa(0) ^ kappa(7) == 0x05A
    assert kappa(7) ^ kappa(8) == 0x14A
    # The post-node shear a <- a + 14*b leaves this marker unchanged.
    marker_after_local_shear = (n7 & 0xFFF) ^ gf12_mul(14, n7 >> 12)
    marker_after_local_shear |= (n7 >> 12) << 12

    assert d7 == 0x000000
    assert d8 == 0x0006AC
    assert n7 != 0
    assert marker_after_local_shear == n7

    p7 = int(d7 == 0)
    p8 = int(d8 == 0)
    z_n7 = int(marker_after_local_shear == 0)
    rhs = p8 & z_n7

    assert (p7, p8, z_n7, rhs) == (1, 0, 0, 0)
    print("EXACT LOCAL COUNTEREXAMPLE")
    print(f"kappa(0)^kappa(7) = 0x{kappa(0)^kappa(7):03x}")
    print(f"kappa(7)^kappa(8) = 0x{kappa(7)^kappa(8):03x}")
    print(f"N_7 marker         = 0x{marker_after_local_shear:06x}")
    print(f"D_7               = 0x{d7:06x}")
    print(f"D_8               = 0x{d8:06x}")
    print(f"P_7               = {p7}")
    print(f"P_8               = {p8}")
    print(f"Z24(N_7)          = {z_n7}")
    print(f"P_8 AND Z24(N_7)  = {rhs}")
    print("Conclusion: the unrestricted local identity fails.")


if __name__ == "__main__":
    main()

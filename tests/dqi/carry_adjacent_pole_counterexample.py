#!/usr/bin/env python3
"""Exact sequential local witness against the DQI-893 adjacent-pole carry rule.

The witness follows the source order at groups 7 and 8. In particular, it
uses the *post-cswap, post-normalization* N_7 as group 8's H_14 marker.
This corrects the earlier unrestricted test, which mistakenly reused the
pre-node N_7 as the next group's marker.

Only the pole-relevant (D,N) recurrence is simulated. L affects neither D
nor N in external_chain_step; H_15 is therefore varied to check that the
group-8 pole is independent of the actual post-group-7 L marker.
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


def pole_chain(group: int, heads: list[int], initial_n: int) -> tuple[int, int]:
    """Return (D,N) after the pole-relevant external_chain_step sequence."""
    D, N = 1, initial_n
    for j, H in enumerate(heads):
        q = kappa(j // 2) ^ kappa(group)
        a, b = H & 0xFFF, H >> 12
        h_eff = (a ^ gf12_mul(2 * group, b)) | (b << 12)
        # j=0 has D=1; later heads contribute H_eff*D.
        N ^= h_eff if j == 0 else gf24_mul(h_eff, D)
        D, N = N, D
        N = scale24(N, q)
    return D, N


def main() -> None:
    heads7 = [0] * 14
    heads7[1] = 1  # H_1 = 1; all other group-7 heads are zero.
    initial_n7 = 0x05A

    d7, n7_before_cswap = pole_chain(7, heads7, initial_n7)
    p7 = int(d7 == 0)

    # The pinned q18 external_node_chain does:
    # pole=zero_flag24(D); cswap(pole,N,D); normalize(N,D,L).
    # If P7=1, the cswap puts D7=0 into N7. The normalization is
    # zero-preserving on N (swaps, homogeneous products and scalings only).
    n7_after_cswap = d7 if p7 else n7_before_cswap
    assert n7_after_cswap == 0

    # The subsequent local shear a <- a + 14*b also fixes zero.
    a, b = n7_after_cswap & 0xFFF, n7_after_cswap >> 12
    marker_n7 = (a ^ gf12_mul(14, b)) | (b << 12)
    assert marker_n7 == 0

    # Group 8 sees the *post-group-7* marker as H_14, not initial_n7.
    # H_15 is the post-group-7 L marker. Its value is immaterial here:
    # before the last head, D is zero, so H_15*D=0.
    h15_values = [0, 1, 0x123456, 0xABCDEF, 0xFFFFFF]
    d8_values = []
    for l7 in h15_values:
        heads8 = heads7 + [marker_n7, l7]
        d8, _ = pole_chain(8, heads8, initial_n=0)
        d8_values.append(d8)
    assert d8_values == [0x0006AC] * len(h15_values)

    p8 = int(d8_values[0] == 0)
    z_n7 = int(marker_n7 == 0)
    rhs = p8 & z_n7

    assert kappa(0) ^ kappa(7) == 0x05A
    assert kappa(7) ^ kappa(8) == 0x14A
    assert kappa(0) ^ kappa(8) == 0x110
    assert d7 == 0
    assert n7_before_cswap == 0x0BD1
    assert (p7, marker_n7, p8, z_n7, rhs) == (1, 0, 0, 1, 0)

    print("EXACT SEQUENTIAL LOCAL COUNTEREXAMPLE")
    print(f"kappa(0)^kappa(7) = 0x{kappa(0)^kappa(7):03x}")
    print(f"kappa(7)^kappa(8) = 0x{kappa(7)^kappa(8):03x}")
    print(f"kappa(0)^kappa(8) = 0x{kappa(0)^kappa(8):03x}")
    print(f"D_7               = 0x{d7:06x}")
    print(f"N_7 before cswap  = 0x{n7_before_cswap:06x}")
    print(f"P_7               = {p7}")
    print(f"N_7 after cswap   = 0x{marker_n7:06x}")
    print(f"D_8               = 0x{d8_values[0]:06x}")
    print(f"P_8               = {p8}")
    print(f"Z24(N_7)          = {z_n7}")
    print(f"P_8 AND Z24(N_7)  = {rhs}")
    print(f"H_15 invariance   = {len(set(d8_values)) == 1}")
    print("Conclusion: the sequential two-group local recurrence fails.")


if __name__ == "__main__":
    main()

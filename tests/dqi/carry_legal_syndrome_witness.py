#!/usr/bin/env python3
"""A legal RS syndrome that violates the adjacent homogeneous pole identity.

The error is e_0=1 and all other e_j=0, so wt(e)=1 and every syndrome
coordinate S_i=sum_j e_j*alpha^((i+1)j) equals 1. The source-aligned
initial map, ordinary nodes gi=0..7, and homogeneous nodes gi=8,9 are
evaluated over exact finite fields.
"""
MOD = 0x1053
K = 2048

def m12(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1: out ^= a
        b >>= 1
        a <<= 1
        if a & 0x1000: a ^= MOD
    return out & 0xFFF

def p12(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1: out = m12(out, a)
        a = m12(a, a)
        n >>= 1
    return out

def i12(a: int) -> int:
    assert a
    return p12(a, 4094)

def kap(i: int) -> int:
    c = 2 * i
    return m12(c, c) ^ c ^ K

def m24(x: int, y: int) -> int:
    a, b = x & 4095, x >> 12
    c, d = y & 4095, y >> 12
    bd = m12(b, d)
    return (m12(a, c) ^ m12(K, bd)) | ((m12(a, d) ^ m12(b, c) ^ bd) << 12)

def n24(x: int) -> int:
    a, b = x & 4095, x >> 12
    return m12(a, a) ^ m12(a, b) ^ m12(K, m12(b, b))

def i24(x: int) -> int:
    if x == 0: return 0
    a, b = x & 4095, x >> 12
    t = i12(n24(x))
    return m12(a ^ b, t) | (m12(b, t) << 12)

def s24(x: int, q: int) -> int:
    return m12(x & 4095, q) | (m12(x >> 12, q) << 12)

def pair(a: int, b: int) -> int:
    return a | (b << 12)

def low_shear(x: int, c: int) -> int:
    return (x & 4095) ^ m12(c, x >> 12) | (x & 0xFFF000)

def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] ^= m24(x, y)
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out

def synthetic(poly: list[int], gamma: int) -> tuple[list[int], int]:
    q = [0] * (len(poly) - 1)
    q[-1] = poly[-1]
    for i in reversed(range(len(q) - 1)): q[i] = poly[i + 1] ^ m24(gamma, q[i + 1])
    return q, poly[0] ^ m24(gamma, q[0])

def initial_matrix() -> list[list[int]]:
    P = [0, 0, 1]
    gammas = []
    for i in range(17):
        c = 2 * i
        kk = kap(i)
        gammas.append(c | 4096)
        P = poly_mul(P, [kk, 1, 1])
        P = poly_mul(P, [kk, 1, 1])
    rows = []
    for gamma in gammas:
        Q = P[:]
        for _ in range(2):
            Q, rem = synthetic(Q, gamma)
            assert rem == 0
            padded = Q + [0] * (70 - len(Q))
            rows.extend([[x & 4095 for x in padded], [x >> 12 for x in padded]])
    rows.append(P[1:] + [0] * (71 - len(P)))
    rows.append(P[2:] + [0] * (72 - len(P)))
    assert len(rows) == 70 and all(len(r) == 70 for r in rows)
    return rows

def ordinary_node(g: int, words: list[int]) -> None:
    c = 2 * g
    u = pair(words[4*g], words[4*g+1])
    v = pair(words[4*g+2], words[4*g+3])
    for h in range(2*g):
        a, d = words[2*h], words[2*h+1]
        ul, uh = u & 4095, u >> 12
        vl, vh = v & 4095, v >> 12
        u = pair(ul ^ a ^ m12(c, d), uh ^ d)
        v = pair(vl ^ d, vh)
        uj = i24(u)
        v = m24(v, m24(uj, uj))
        q = kap(h // 2) ^ kap(g)
        v = s24(v, q)
        v ^= uj
        u = s24(uj, q)
    words[4*g], words[4*g+1] = u & 4095, u >> 12
    words[4*g+2], words[4*g+3] = v & 4095, v >> 12
    a, d = words[4*g], words[4*g+1]
    a ^= m12(c, d)
    v = pair(words[4*g+2], words[4*g+3]) ^ d
    v = low_shear(i24(v), c)
    words[4*g] = a
    words[4*g+2], words[4*g+3] = v & 4095, v >> 12

def homogeneous_node(g: int, words: list[int]) -> tuple[int, int, int, int]:
    N = pair(words[4*g], words[4*g+1])
    L = pair(words[4*g+2], words[4*g+3])
    D = 1
    correction = 0
    heads = [pair(words[2*j], words[2*j+1]) for j in range(2*g)]
    for j, H in enumerate(heads):
        q = kap(j // 2) ^ kap(g)
        a, b = H & 4095, H >> 12
        he = low_shear(H, 2*g)
        if j == 0:
            L ^= b
        else:
            hc = s24(he, correction) ^ b
            L ^= m24(hc, D)
        L = s24(L, q)
        N ^= he if j == 0 else m24(he, D)
        D, N = N, D
        N = s24(N, q)
        correction ^= i12(q)
    pole = int(D == 0)
    if pole: N, D = D, N
    ni = i12(n24(D))
    N = s24(N, ni)
    L = s24(L, m12(ni, ni))
    N = low_shear(N, 2*g)
    L ^= N >> 12
    L = low_shear(i24(L), 2*g)
    words[4*g], words[4*g+1] = N & 4095, N >> 12
    words[4*g+2], words[4*g+3] = L & 4095, L >> 12
    return pole, D, N, L

def main() -> None:
    # Legal RS error: e_0=1, wt(e)=1 <= 35.
    errors = [(0, 1)]
    S = [0] * 70
    alpha = 2
    for j, value in errors:
        for i in range(70):
            S[i] ^= m12(value, p12(alpha, (i + 1) * j % 4095))
    assert S == [1] * 70

    A = initial_matrix()
    words = []
    for row in A:
        value = 0
        for a, s in zip(row, S): value ^= m12(a, s)
        words.append(value)
    for g in range(8): ordinary_node(g, words)

    p8, d8, n8, l8 = homogeneous_node(8, words)
    p9, d9, n9, l9 = homogeneous_node(9, words)
    z_n8 = int(pair(words[32], words[33]) == 0)
    assert (p8, p9, z_n8) == (1, 0, 1)
    assert (d8, n8, d9) == (0xB7056D, 0, 0x8A6963)
    assert pair(words[32], words[33]) == 0

    print("EXACT LEGAL RS-SYNDROME COUNTEREXAMPLE")
    print("error support = {0}; error value = 0x001; wt(e)=1")
    print("S_i = sum_j e_j * alpha^((i+1)j) = 1 for every i=0..69")
    print(f"D8 after pole swap = 0x{d8:06x}")
    print(f"N8 out             = 0x{n8:06x}")
    print(f"L8 out             = 0x{l8:06x}")
    print(f"D9                 = 0x{d9:06x}")
    print(f"P8                 = {p8}")
    print(f"P9                 = {p9}")
    print(f"Z24(N8 out)        = {z_n8}")
    print(f"P9 AND Z24(N8 out) = {p9 & z_n8}")
    print("Conclusion: the adjacent-pole identity fails on a legal wt-1 RS syndrome.")

if __name__ == "__main__":
    main()

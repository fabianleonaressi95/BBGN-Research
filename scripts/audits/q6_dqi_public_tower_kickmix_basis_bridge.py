#!/usr/bin/env python3
"""Exact Q6 / public-DQI tower / kickmix basis bridge.

Reconstructs MaricelPS/dqi/tower.py's GF(2^12) tower basis over the
polynomial field x^12+x^6+x^4+x+1, verifies the existing tower->Q6 map,
and derives the direct Q6->kickmix polynomial-basis map.

Standard library only. This is a coordinate certificate and linear-synthesis
baseline, not a compiled DQI-circuit optimization.
"""
P = 0x1053
N = 12
MASK = (1 << N) - 1
EXPECTED_M = (
    0x001, 0x024, 0x02f, 0x039, 0x031, 0x036,
    0xd08, 0x847, 0xe3e, 0x2ad, 0xb8c, 0x074,
)

def poly_mul(a, b, mod, degree):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if (a >> degree) & 1:
            a ^= mod
    return out

def gf_mul(a, b):
    return poly_mul(a, b, P, 12) & MASK

def gf_pow(a, n):
    out = 1
    while n:
        if n & 1:
            out = gf_mul(out, a)
        a = gf_mul(a, a)
        n >>= 1
    return out

def mat_apply(cols, value):
    out = bit = 0
    while value:
        if value & 1:
            out ^= cols[bit]
        value >>= 1
        bit += 1
    return out

def mat_inverse(cols):
    rows = []
    for i in range(N):
        left = sum(((cols[j] >> i) & 1) << j for j in range(N))
        rows.append([left, 1 << i])
    for c in range(N):
        pivot = next((i for i in range(c, N)
                      if (rows[i][0] >> c) & 1), None)
        assert pivot is not None, "singular matrix"
        rows[c], rows[pivot] = rows[pivot], rows[c]
        for i in range(N):
            if i != c and ((rows[i][0] >> c) & 1):
                rows[i][0] ^= rows[c][0]
                rows[i][1] ^= rows[c][1]
    inverse = [0] * N
    for i in range(N):
        for j in range(N):
            if (rows[i][1] >> j) & 1:
                inverse[j] |= 1 << i
    return tuple(inverse)

def mat_comp(left, right):
    """Columns of left(right(x))."""
    return tuple(mat_apply(left, col) for col in right)

def gauss_jordan_cost(cols):
    rows = [sum(((cols[j] >> i) & 1) << j for j in range(N))
            for i in range(N)]
    xors = swaps = 0
    for c in range(N):
        pivot = next((i for i in range(c, N)
                      if (rows[i] >> c) & 1), None)
        assert pivot is not None
        if pivot != c:
            rows[c], rows[pivot] = rows[pivot], rows[c]
            swaps += 1
        for i in range(N):
            if i != c and ((rows[i] >> c) & 1):
                rows[i] ^= rows[c]
                xors += 1
    assert rows == [1 << i for i in range(N)]
    return xors + 3 * swaps, xors, swaps

def tower_data():
    # Exact transcription of the public nested tower GF(((2^3)^2)^2).
    gf8_mod = 0b1011
    def mul8(a, b):
        return poly_mul(a, b, gf8_mod, 3)
    def trace8(x):
        x2 = mul8(x, x)
        return (x ^ x2 ^ mul8(x2, x2)) & 1
    lam = next(v for v in range(1, 8) if trace8(v) == 1)

    def mul64(x, y):
        x0, x1, y0, y1 = x & 7, x >> 3, y & 7, y >> 3
        p0, p1 = mul8(x0, y0), mul8(x1, y1)
        p2 = mul8(x0 ^ x1, y0 ^ y1)
        return (p0 ^ mul8(lam, p1)) | ((p2 ^ p0) << 3)

    def trace64(x):
        total, cur = 0, x
        for _ in range(6):
            total ^= cur
            cur = mul64(cur, cur)
        return total
    mu = next(v for v in range(1, 64) if trace64(v) == 1)

    def mul_tower(x, y):
        x0, x1, y0, y1 = x & 63, x >> 6, y & 63, y >> 6
        p0, p1 = mul64(x0, y0), mul64(x1, y1)
        p2 = mul64(x0 ^ x1, y0 ^ y1)
        return (p0 ^ mul64(mu, p1)) | ((p2 ^ p0) << 6)

    def pow_tower(x, exponent):
        out = 1
        while exponent:
            if exponent & 1:
                out = mul_tower(out, x)
            x = mul_tower(x, x)
            exponent >>= 1
        return out

    order = (1 << N) - 1
    prime_factors = (3, 5, 7, 13)
    primitive = next(v for v in range(2, 1 << N)
                     if all(pow_tower(v, order // p) != 1
                            for p in prime_factors))
    powers = [1]
    for _ in range(N):
        powers.append(mul_tower(powers[-1], primitive))

    # Solve primitive^12 as a GF(2)-linear combination of lower powers.
    lower = tuple(powers[:N])
    lower_inv = mat_inverse(lower)
    minimal_tail = mat_apply(lower_inv, powers[N])

    def is_root(candidate):
        acc, power = 0, 1
        for k in range(N):
            if (minimal_tail >> k) & 1:
                acc ^= power
            power = gf_mul(power, candidate)
        return acc == power

    root = next(v for v in range(2, 1 << N) if is_root(v))
    logarithm = {}
    value = 1
    for k in range(order):
        logarithm[value] = k
        value = mul_tower(value, primitive)
    T = tuple(gf_pow(root, logarithm[1 << j]) for j in range(N))
    assert (lam, mu, primitive, minimal_tail, root) == (1, 8, 66, 0x34D, 180)
    return T

def main():
    alpha = 0x002
    beta = gf_pow(alpha, 65)
    assert beta == 0x18C
    q6_basis = tuple(gf_pow(beta, i) for i in range(6)) + tuple(
        gf_mul(alpha, gf_pow(beta, i)) for i in range(6))
    q6_inverse = mat_inverse(q6_basis)

    tower_to_kickmix = tower_data()       # T: public tower -> polynomial basis
    tower_to_q6 = mat_comp(q6_inverse, tower_to_kickmix)  # M
    assert tower_to_q6 == EXPECTED_M
    q6_to_tower = mat_inverse(tower_to_q6)
    q6_to_kickmix = mat_comp(tower_to_kickmix, q6_to_tower)

    # The direct map must equal the Q6 basis columns in the polynomial field.
    assert q6_to_kickmix == q6_basis
    # Exhaustively certify direct-vs-two-step coordinate semantics.
    for x in range(1 << N):
        direct = mat_apply(q6_to_kickmix, x)
        via_tower = mat_apply(tower_to_kickmix,
                              mat_apply(q6_to_tower, x))
        assert direct == via_tower
        assert mat_apply(q6_inverse, mat_apply(q6_basis, x)) == x

    t_cost = gauss_jordan_cost(tower_to_kickmix)
    m_cost = gauss_jordan_cost(tower_to_q6)
    minv_cost = gauss_jordan_cost(q6_to_tower)
    direct_cost = gauss_jordan_cost(q6_to_kickmix)
    sequential = minv_cost[0] + t_cost[0]

    print("Q6 / public DQI tower / kickmix basis bridge")
    print(f"beta=0x{beta:03x}; exhaustive inputs={1 << N}")
    print(f"tower -> kickmix T: {t_cost[0]} ({t_cost[1]} XOR, {t_cost[2]} SWAP)")
    print(f"tower -> Q6 M:      {m_cost[0]} ({m_cost[1]} XOR, {m_cost[2]} SWAP)")
    print(f"Q6 -> tower M^-1:   {minv_cost[0]} ({minv_cost[1]} XOR, {minv_cost[2]} SWAP)")
    print(f"Q6 -> kickmix direct:{direct_cost[0]} ({direct_cost[1]} XOR, {direct_cost[2]} SWAP)")
    print(f"Q6 -> tower -> kickmix: {sequential}")
    print(f"two-step minus direct: {sequential - direct_cost[0]}")
    print("PASS: public tower matrix matches the stored exact tower-to-Q6 map;")
    print("      direct and two-step maps agree on all 4096 inputs.")
    print("LIMIT: Gauss-Jordan costs only; not a compiled DQI resource result.")

if __name__ == "__main__":
    main()

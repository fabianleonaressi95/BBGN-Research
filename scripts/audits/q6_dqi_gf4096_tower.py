#!/usr/bin/env python3
"""Exact GF(2^12) = GF(2^6)[u]/(u^2 + T*u + N) audit.

Standard-library only. All field arithmetic is exact bit-polynomial arithmetic.
"""
from itertools import product

# f(X) = X^12 + X^6 + X^4 + X + 1
MOD12 = (1 << 12) | (1 << 6) | (1 << 4) | (1 << 1) | 1
PRIME_FACTORS_4095 = (3, 5, 7, 13)


def mul12(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & (1 << 12):
            a ^= MOD12
    return out


def pow12(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1:
            out = mul12(out, a)
        a = mul12(a, a)
        n >>= 1
    return out


def mul64(a: int, b: int) -> int:
    # beta^6 + beta^5 + 1 = 0, hence beta^6 = beta^5 + 1.
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0x40:
            a ^= 0x61
    return out


def main() -> None:
    alpha = 0x02
    assert pow12(alpha, 4095) == 1
    assert all(pow12(alpha, 4095 // p) != 1 for p in PRIME_FACTORS_4095)
    print("PASS: alpha has order 4095")

    beta = pow12(alpha, 65)
    assert pow12(beta, 63) == 1
    assert pow12(beta, 63 // 3) != 1
    assert pow12(beta, 63 // 7) != 1
    assert pow12(beta, 6) ^ pow12(beta, 5) ^ 1 == 0
    print("PASS: beta has order 63 and minimal polynomial X^6+X^5+1")

    beta_basis = [pow12(beta, i) for i in range(6)]
    basis12 = beta_basis + [mul12(z, alpha) for z in beta_basis]

    # Build the exact coordinate map (a,b) -> a + b*alpha.
    coordinate_to_field = {}
    for packed in range(1 << 12):
        value = 0
        for bit in range(12):
            if (packed >> bit) & 1:
                value ^= basis12[bit]
        coordinate_to_field[packed] = value
    assert len(set(coordinate_to_field.values())) == 4096
    field_to_coordinate = {v: k for k, v in coordinate_to_field.items()}
    assert len(field_to_coordinate) == 4096
    print("PASS: (1,beta,...,beta^5, alpha,...,alpha*beta^5) is a GF(2)-basis")

    trace = alpha ^ pow12(alpha, 64)
    norm = mul12(alpha, pow12(alpha, 64))
    T = field_to_coordinate[trace] & 0x3F
    N = field_to_coordinate[norm] & 0x3F
    assert T == 0x36 and N == 0x02
    assert mul12(alpha, alpha) ^ mul12(trace, alpha) ^ norm == 0
    print("PASS: relative equation u^2 + 0x36*u + 0x02 = 0")

    # Verify the listed conversion table.
    expected = [
        (0x01, 0x00), (0x00, 0x01), (0x02, 0x36), (0x0D, 0x0E),
        (0x1C, 0x2E), (0x3D, 0x2D), (0x3B, 0x37), (0x0F, 0x01),
        (0x02, 0x39), (0x13, 0x1B), (0x36, 0x15), (0x2A, 0x13),
    ]
    for i, pair in enumerate(expected):
        packed = field_to_coordinate[1 << i]
        assert (packed & 0x3F, packed >> 6) == pair
    print("PASS: all 12 polynomial-basis conversion columns match the dossier")

    def tower_mul(x: int, y: int) -> int:
        a, b = x & 0x3F, (x >> 6) & 0x3F
        c, d = y & 0x3F, (y >> 6) & 0x3F
        p = mul64(a, c)
        q = mul64(b, d)
        r = mul64(a ^ b, c ^ d)
        const = p ^ mul64(N, q)
        ucoef = r ^ p ^ q ^ mul64(T, q)
        return const | (ucoef << 6)

    # Bilinearity means equality on these 12x12 basis pairs proves equality
    # for all 4096^2 input pairs.
    for i, j in product(range(12), repeat=2):
        x = 1 << i
        y = 1 << j
        x_field = coordinate_to_field[x]
        y_field = coordinate_to_field[y]
        expected_product = field_to_coordinate[mul12(x_field, y_field)]
        assert tower_mul(x, y) == expected_product
    print("PASS: tower multiplication agrees on all 144 basis pairs")
    print("PASS: exact GF(2^12) tower-field audit complete")


if __name__ == "__main__":
    main()

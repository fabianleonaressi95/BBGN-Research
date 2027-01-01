#!/usr/bin/env python3
"""Small exact recurrence audit for kickmix Karatsuba product counts.

Counts only nonlinear GF(2) AND/Toffoli leaves in the recursive polynomial
multiplier. It deliberately excludes CNOTs, controls, workspace, and circuit
scheduling; it is not a substitute for the official verifier.
"""


def poly_product_toffolis(n: int) -> int:
    if n == 1:
        return 1
    k = (n + 1) // 2
    # For even n used by GF(4), GF(16), and GF(64), all three branches
    # have n/2 coefficients.
    if n % 2:
        return 2 * poly_product_toffolis(k) + poly_product_toffolis(n - k)
    return 3 * poly_product_toffolis(k)


def main() -> None:
    expected = {1: 1, 2: 3, 4: 9, 6: 27, 12: 81}
    for n, count in expected.items():
        got = poly_product_toffolis(n)
        assert got == count, (n, got, count)
        print(f"PASS: size-{n} polynomial product = {count} nonlinear leaves")

    q6_tower = 3 * poly_product_toffolis(6)
    cubic_tower = 5 * poly_product_toffolis(4)
    print(f"Q6 quadratic tower: {q6_tower} GF(2) AND leaves")
    print(f"GF(16) five-evaluation tower: {cubic_tower} GF(2) AND leaves")
    assert q6_tower == 81 and cubic_tower == 45
    assert q6_tower > cubic_tower
    print("PASS: naive Q6 tower product is structurally dominated in this model")


if __name__ == "__main__":
    main()

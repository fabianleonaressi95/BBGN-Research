#!/usr/bin/env python3
"""Exact recurrence audit for kickmix Karatsuba product counts.

Counts only nonlinear GF(2) AND/Toffoli leaves in the recursive polynomial
multiplier. It excludes CNOTs, controls, workspace, and circuit scheduling.
"""


def poly_product_toffolis(n: int) -> int:
    if n == 1:
        return 1
    k = (n + 1) // 2
    # gen_gf2_poly_mul_impl makes two products of size k and one of size n-k.
    return 2 * poly_product_toffolis(k) + poly_product_toffolis(n - k)


def main() -> None:
    expected = {1: 1, 2: 3, 3: 7, 4: 9, 6: 21, 12: 63}
    for n, count in expected.items():
        got = poly_product_toffolis(n)
        assert got == count, (n, got, count)
        print(f"PASS: size-{n} polynomial product = {count} nonlinear leaves")

    q6_tower = 3 * poly_product_toffolis(6)
    cubic_tower = 5 * poly_product_toffolis(4)
    direct = poly_product_toffolis(12)
    crt_gf4 = 14 * poly_product_toffolis(2)
    print(f"Q6 quadratic tower: {q6_tower} GF(2) AND leaves")
    print(f"GF(16) five-evaluation tower: {cubic_tower} GF(2) AND leaves")
    print(f"Direct GF(2^12) multiplier: {direct} GF(2) AND leaves")
    print(f"Reported GF(4^6) CRT multiplier: {crt_gf4} GF(2) AND leaves")
    assert q6_tower == direct == 63
    assert cubic_tower == 45
    assert crt_gf4 == 42
    assert q6_tower > cubic_tower > crt_gf4
    print("PASS: naive Q6 tower is not a nonlinear-cost improvement")


if __name__ == "__main__":
    main()

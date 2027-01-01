#!/usr/bin/env python3
"""Exact exterior-square character check for the two SL(2,7) half-spinors.

Uses only fractions.Fraction and the published conjugacy-class character data.
Arithmetic is exact in Q(sqrt(-7)); no floating-point approximations.
"""
from fractions import Fraction as Q

# Pair (a,b) denotes a + b*sqrt(-7).
def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def neg(x):
    return (-x[0], -x[1])

def sub(x, y):
    return add(x, neg(y))

def mul(x, y):
    a, b = x
    c, d = y
    return (a*c - 7*b*d, a*d + b*c)

def half(x):
    return (x[0] / 2, x[1] / 2)

# class, size, chi_+(g), class(g^2), expected inflated vector character
DATA = [
    ("1",   1,  (Q(4), Q(0)),       "1",   Q(6)),
    ("2",   1,  (Q(-4), Q(0)),      "1",   Q(6)),
    ("3",  56,  (Q(1), Q(0)),       "3",   Q(0)),
    ("4",  42,  (Q(0), Q(0)),       "2",   Q(2)),
    ("6",  56,  (Q(-1), Q(0)),      "3",   Q(0)),
    ("7A", 24, (Q(1,2), Q(1,2)),   "7A",  Q(-1)),
    ("7B", 24, (Q(1,2), Q(-1,2)),  "7B",  Q(-1)),
    ("8A", 42, (Q(0), Q(0)),       "4",   Q(0)),
    ("8B", 42, (Q(0), Q(0)),       "4",   Q(0)),
    ("14A",24, (Q(-1,2), Q(-1,2)),"7A",  Q(-1)),
    ("14B",24, (Q(-1,2), Q(1,2)), "7B",  Q(-1)),
]

def main():
    chars = {name: chi for name, _, chi, _, _ in DATA}
    assert sum(size for _, size, _, _, _ in DATA) == 336
    computed = {}
    for name, size, chi, square_class, expected in DATA:
        chi_g2 = chars[square_class]
        exterior_square = half(sub(mul(chi, chi), chi_g2))
        assert exterior_square == (expected, Q(0)), (
            name, exterior_square, expected
        )
        computed[name] = exterior_square[0]

    assert [computed[row[0]] for row in DATA] == [
        Q(6), Q(6), Q(0), Q(2), Q(0), Q(-1), Q(-1),
        Q(0), Q(0), Q(-1), Q(-1)
    ]
    # The character of S^- is the complex conjugate of S^+.
    # Since the computed exterior-square values are rational, it has
    # the same exterior-square character class by class.
    print("SL(2,7) conjugacy classes:", len(DATA))
    print("Total group order:", sum(row[1] for row in DATA))
    print("Coefficient field: Q(sqrt(-7)); exact Fraction arithmetic")
    print("Exterior-square character agrees on all 11 classes.")
    print("Both conjugate degree-4 characters induce the same 6D vector character.")
    print("STATUS: EXACT_CERTIFICATE (character-table verification)")

if __name__ == "__main__":
    main()

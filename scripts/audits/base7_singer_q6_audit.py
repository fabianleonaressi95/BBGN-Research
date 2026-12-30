#!/usr/bin/env python3
"""Exact base-7 / Singer / Fano / Q6 audit; standard library only."""
from itertools import combinations, product
import json

MODULUS = 0b1011
ALPHA = 0b010
A = ((0, 0, 1), (1, 0, 1), (0, 1, 0))
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
D = (0, 1, 3)


def gf8_mul(x, y):
    out = 0
    while y:
        if y & 1:
            out ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= MODULUS
    return out


def gf8_pow(x, n):
    out = 1
    for _ in range(n % 7):
        out = gf8_mul(out, x)
    return out


def vec(x):
    return tuple((x >> i) & 1 for i in range(3))


def mv(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) % 2
                       for j in range(3)) for i in range(3))


def mpow(a, n):
    out = I3
    for _ in range(n):
        out = mm(out, a)
    return out


def base7_digits(n):
    if n == 0:
        return (0,)
    out = []
    while n:
        n, d = divmod(n, 7)
        out.append(d)
    return tuple(reversed(out))


def shell(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    return range(7**n, 7**(n + 1))


def shift_tail(digits, r=1):
    if not digits or not 1 <= digits[0] <= 6:
        raise ValueError("expected a positive base-7 shell numeral")
    return (digits[0],) + tuple((d + r) % 7 for d in digits[1:])


def encode_tail(digits):
    return tuple(gf8_pow(ALPHA, d) for d in digits[1:])


def fano_lines():
    return tuple(tuple(sorted((j, (j + 1) % 7, (j + 3) % 7)))
                 for j in range(7))


def incidence():
    return tuple(tuple(int((i - j) % 7 in D) for j in range(7))
                 for i in range(7))


def det_bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]
    n, sign, prev = len(a), 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            r = next((r for r in range(k + 1, n) if a[r][k]), None)
            if r is None:
                return 0
            a[k], a[r] = a[r], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q = a[i][j] * pivot - a[i][k] * a[k][j]
                assert q % prev == 0
                a[i][j] = q // prev
        for i in range(k + 1, n):
            a[i][k] = 0
        prev = pivot
    return sign * a[-1][-1]


def imul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def ipow(a, n):
    size = len(a)
    out = tuple(tuple(int(i == j) for j in range(size)) for i in range(size))
    for _ in range(n):
        out = imul(out, a)
    return out


def cycle7():
    return tuple(tuple(int(i == (j + 1) % 7) for j in range(7))
                 for i in range(7))


def q6_action(v):
    return mv(A, v[:3]) + mv(A, v[3:])


def swap(v):
    return v[3:] + v[:3]


def audit():
    powers = tuple(gf8_pow(ALPHA, k) for k in range(7))
    coords = tuple(map(vec, powers))
    assert len(set(powers)) == 7 and gf8_pow(ALPHA, 7) == 1
    assert coords == ((1,0,0),(0,1,0),(0,0,1),(1,1,0),
                      (0,1,1),(1,1,1),(1,0,1))
    assert mpow(A, 7) == I3 and A != I3
    for k in range(7):
        assert mv(A, coords[k]) == coords[(k + 1) % 7]

    lines = fano_lines()
    assert len(set(lines)) == 7
    for line in lines:
        assert tuple(coords[line[0]][i] ^ coords[line[1]][i] ^
                     coords[line[2]][i] for i in range(3)) == (0,0,0)
    pair_counts = [sum(set(pair).issubset(line) for line in lines)
                   for pair in combinations(range(7), 2)]
    assert pair_counts == [1] * 21

    N = incidence()
    gram = imul(N, tuple(zip(*N)))
    assert gram == tuple(tuple(3 if i == j else 1 for j in range(7))
                         for i in range(7))
    det_n = det_bareiss(N)
    assert abs(det_n) == 24
    P = cycle7()
    assert imul(P, N) == imul(N, P)
    identity7 = tuple(tuple(int(i == j) for j in range(7)) for i in range(7))
    assert ipow(P, 7) == identity7 and P != identity7

    counts = []
    for n in range(6):
        values = tuple(shell(n))
        assert len(values) == 6 * 7**n
        assert values[0] == 7**n and values[-1] == 7**(n+1)-1
        assert all(len(base7_digits(x)) == n+1 for x in values)
        assert all(1 <= base7_digits(x)[0] <= 6 for x in values)
        counts.append(len(values))
        if n:
            digits = base7_digits(values[len(values)//3])
            enc = encode_tail(digits)
            shifted = shift_tail(digits)
            assert shifted[0] == digits[0]
            assert encode_tail(shifted) == tuple(gf8_mul(ALPHA, x) for x in enc)
            cur = digits
            for _ in range(7):
                cur = shift_tail(cur)
            assert cur == digits

    for v in product((0, 1), repeat=6):
        x = v
        for _ in range(7):
            x = q6_action(x)
        assert x == v
        assert q6_action(swap(v)) == swap(q6_action(v))
    edge = (0,0,0,0,0,1)
    image = q6_action(edge)
    assert image == (0,0,0,1,1,0)
    assert sum(edge) == 1 and sum(image) == 2

    return {
        "field": "F_8=F_2[a]/(a^3+a+1)",
        "singer_order": 7,
        "fano_lines": [list(x) for x in lines],
        "incidence_gram": [list(x) for x in gram],
        "abs_det_incidence": abs(det_n),
        "base7_shell_counts_n0_to_n5": counts,
        "q6_diagonal_singer_order": 7,
        "block_swap_commutes": True,
        "standard_q6_graph_automorphism": False,
        "counterexample": {"input": list(edge), "image": list(image),
                           "input_weight": 1, "image_weight": 2},
        "status": {"digit_labeling_to_fano_points": "EXACT_BIJECTION",
                   "tail_shift_singer_equivariance": "EXACT",
                   "fano_incidence": "EXACT",
                   "q6_vector_space_action": "EXACT",
                   "q6_cubical_compatibility": "FALSIFIED",
                   "continuous_spiral_bridge": "OPEN",
                   "bbgn_torsion_compatibility": "OPEN"}
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("PASS: exact base-7 / Singer / Fano / Q6 audit")

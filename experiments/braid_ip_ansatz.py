"""Exact group-algebra expansion for g_i = alpha*I + beta*s_i in S_3."""
from fractions import Fraction


def compose(p, q):
    return tuple(p[q[i]] for i in range(3))


def multiply(x, y):
    out = {}
    for p, a in x.items():
        for q, b in y.items():
            r = compose(p, q)
            out[r] = out.get(r, 0) + a * b
    return {p: v for p, v in out.items() if v != 0}


def subtract(x, y):
    out = dict(x)
    for p, v in y.items():
        out[p] = out.get(p, 0) - v
    return {p: v for p, v in out.items() if v != 0}


def braid_difference(alpha, beta):
    e = (0, 1, 2)
    s1 = (1, 0, 2)
    s2 = (0, 2, 1)
    g1 = {e: alpha, s1: beta}
    g2 = {e: alpha, s2: beta}
    return subtract(multiply(multiply(g1, g2), g1),
                    multiply(multiply(g2, g1), g2))


def test_symbolic_coefficient_pattern():
    # Evaluate at several exact rational points; only s1 and s2 occur,
    # with opposite coefficients alpha**2 * beta.
    for alpha, beta in [
        (Fraction(2), Fraction(3)),
        (Fraction(-1, 2), Fraction(5, 3)),
        (Fraction(0), Fraction(7)),
        (Fraction(4), Fraction(0)),
    ]:
        diff = braid_difference(alpha, beta)
        e = (0, 1, 2)
        s1 = (1, 0, 2)
        s2 = (0, 2, 1)
        expected = {}
        if alpha * alpha * beta:
            expected = {s1: alpha * alpha * beta,
                        s2: -alpha * alpha * beta}
        assert diff == expected


if __name__ == "__main__":
    test_symbolic_coefficient_pattern()
    print("PASS: exact S3 group-algebra braid-difference checks")

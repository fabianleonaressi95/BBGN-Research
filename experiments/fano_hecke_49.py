"""Exact finite checks for the four-orbit Q6 mixed-sector Hecke ansatz.

The symbolic proof is in docs/research/Q6_FANO_49_HECKE_SPECTRAL_AUDIT.md.
This dependency-free script checks all 16 assignments at q=2.
"""
from fractions import Fraction
from itertools import product


def eigenvalues_from_coefficients(a, b, c, d):
    return (
        a + 6*b + 6*c + 36*d,
        a - b + 6*c - 6*d,
        a + 6*b - c - 6*d,
        a - b - c + d,
    )


def coefficients_from_eigenvalues(lam):
    l00, l01, l10, l11 = lam
    d = (l00 - l10 - l01 + l11) / 49
    c = (l01 - l11) / 7 + d
    b = (l10 - l11) / 7 + d
    a = l11 + b + c - d
    return a, b, c, d


def check_all_16_assignments(q=Fraction(2, 1)):
    q = Fraction(q)
    roots = (q, -1 / q)
    checked = 0
    for bits in product((0, 1), repeat=4):
        lam = tuple(roots[bit] for bit in bits)
        coeffs = coefficients_from_eigenvalues(lam)
        assert eigenvalues_from_coefficients(*coeffs) == lam
        for value in eigenvalues_from_coefficients(*coeffs):
            assert (value - q) * (value + 1 / q) == 0
        checked += 1
    assert checked == 16
    return checked


if __name__ == "__main__":
    print(f"PASS: {check_all_16_assignments()} spectral assignments at q=2")

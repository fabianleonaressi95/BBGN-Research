import unittest
from fractions import Fraction

from fano_hecke_49 import (
    check_all_16_assignments,
    coefficients_from_eigenvalues,
    eigenvalues_from_coefficients,
)


class FanoHecke49Tests(unittest.TestCase):
    def test_all_sixteen_quadratic_assignments(self):
        self.assertEqual(check_all_16_assignments(Fraction(2, 1)), 16)

    def test_inverse_transform(self):
        lam = (Fraction(2), Fraction(-1, 2), Fraction(2), Fraction(-1, 2))
        coeffs = coefficients_from_eigenvalues(lam)
        self.assertEqual(eigenvalues_from_coefficients(*coeffs), lam)


if __name__ == "__main__":
    unittest.main()

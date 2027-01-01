import sys
import unittest
from itertools import combinations, product
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_ybe_support4_coefficient_grid_search import COEFFICIENTS, Q_VALUES


class FanoSupportFourCoefficientGridTests(unittest.TestCase):
    def test_exact_candidate_count(self):
        count = (len(tuple(combinations(range(25), 4))) *
                 len(tuple(product(COEFFICIENTS, repeat=4))) *
                 len(Q_VALUES))
        self.assertEqual(count, 12953600)

    def test_exact_rational_q_grid(self):
        self.assertEqual(set(Q_VALUES), {
            Fraction(2), Fraction(-2), Fraction(1, 2), Fraction(-1, 2)
        })

    def test_coefficient_grid(self):
        self.assertEqual(set(COEFFICIENTS), {-2, -1, 1, 2})


if __name__ == "__main__":
    unittest.main()

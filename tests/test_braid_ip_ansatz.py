import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from braid_ip_ansatz import braid_difference


class RestrictedBraidAnsatzTests(unittest.TestCase):
    def test_exact_braid_difference(self):
        alpha, beta = Fraction(2), Fraction(3)
        s1 = (1, 0, 2)
        s2 = (0, 2, 1)
        self.assertEqual(
            braid_difference(alpha, beta),
            {s1: alpha * alpha * beta, s2: -alpha * alpha * beta},
        )

    def test_flip_and_scalar_branches(self):
        self.assertEqual(braid_difference(Fraction(0), Fraction(1)), {})
        self.assertEqual(braid_difference(Fraction(1), Fraction(0)), {})


if __name__ == "__main__":
    unittest.main()

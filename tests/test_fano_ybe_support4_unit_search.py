import sys
import unittest
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_ybe_support4_unit_search import Q_VALUES


class FanoSupportFourUnitTests(unittest.TestCase):
    def test_candidate_count(self):
        self.assertEqual(
            len(tuple(combinations(range(25), 4))) *
            len(tuple(product((-1, 1), repeat=4))) *
            len(Q_VALUES),
            809600,
        )

    def test_q_grid_is_exact(self):
        self.assertEqual(set(Q_VALUES), {
            2, -2, 1/2, -1/2
        })


if __name__ == "__main__":
    unittest.main()

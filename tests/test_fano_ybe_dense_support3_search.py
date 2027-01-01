import sys
import unittest
from itertools import combinations, product
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_ybe_support4_unit_search import Q_VALUES as SUPPORT4_Q_VALUES
from fano_ybe_dense_support3_search import (
    GRID_COEFFICIENTS, Q_VALUES, candidate_vectors,
)


class FanoDenseSupportThreeTests(unittest.TestCase):
    def test_unit_coefficient_candidate_domain(self):
        candidates = list(candidate_vectors())
        self.assertEqual(len(candidates), 18400)
        self.assertTrue(all(sum(x != 0 for x in v) == 3 for v in candidates))
        self.assertTrue(all(set(v) <= {-1, 0, 1} for v in candidates))
        self.assertEqual({str(q) for q in Q_VALUES}, {"2", "-2", "1/2", "-1/2"})

    def test_support_four_unit_grid_cardinality(self):
        self.assertEqual(len(tuple(combinations(range(25), 4))) *
                         len(tuple(product((-1, 1), repeat=4))) *
                         len(SUPPORT4_Q_VALUES), 809600)

    def test_four_value_grid_cardinality(self):
        self.assertEqual(len(tuple(combinations(range(25), 3))) *
                         len(tuple(product(GRID_COEFFICIENTS, repeat=3))) *
                         len(Q_VALUES), 588800)


if __name__ == "__main__":
    unittest.main()

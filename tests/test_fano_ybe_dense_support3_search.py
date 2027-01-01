import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_ybe_dense_support3_search import candidate_vectors, Q_VALUES


class FanoDenseSupportThreeTests(unittest.TestCase):
    def test_exact_candidate_domain(self):
        candidates = list(candidate_vectors())
        self.assertEqual(len(candidates), 18400)
        self.assertTrue(all(sum(x != 0 for x in v) == 3 for v in candidates))
        self.assertTrue(all(set(v) <= {-1, 0, 1} for v in candidates))
        self.assertEqual({str(q) for q in Q_VALUES}, {"2", "-2", "1/2", "-1/2"})

if __name__ == "__main__":
    unittest.main()

import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_ybe_sparse_search import run_search


class FanoSparseSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = run_search()

    def test_exact_finite_search_size(self):
        self.assertEqual(self.report["candidate_count"], 7506)

    def test_search_recovers_elementary_solutions(self):
        self.assertTrue(self.report["braid_solutions"])
        self.assertGreaterEqual(self.report["hecke_survivors"], len(self.report["braid_solutions"]))


if __name__ == "__main__":
    unittest.main()

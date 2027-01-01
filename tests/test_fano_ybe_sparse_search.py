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
        self.assertEqual(self.report["hecke_survivors"], 32)

    def test_all_braid_solutions_are_at_q_pm_one(self):
        solutions = self.report["braid_solutions"]
        self.assertEqual(len(solutions), 12)
        self.assertEqual({s["q"] for s in solutions}, {"1", "-1"})

    def test_solutions_use_only_the_diagonal_and_flip_orbitals(self):
        reps = self.report["orbital_representatives"]
        self.assertEqual(reps[0], [1, 1, 1, 1])
        self.assertEqual(reps[7], [1, 2, 1, 2])
        self.assertEqual(reps[10], [1, 2, 2, 1])
        for solution in self.report["braid_solutions"]:
            self.assertEqual({x["orbital"] for x in solution["support"]} <= {0, 7, 10}, True)


if __name__ == "__main__":
    unittest.main()

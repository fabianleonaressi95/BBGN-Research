import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_known_coefficient_reconciliation import KNOWN, run_audit


class KnownCoefficientReconciliationTests(unittest.TestCase):
    def test_canonical_supports(self):
        self.assertEqual(KNOWN["identity"], {0: 1, 7: 1})
        self.assertEqual(KNOWN["flip"], {0: 1, 10: 1})
        self.assertEqual(KNOWN["diagonal_projector_D"], {0: 1, 3: 1})
        self.assertEqual(KNOWN["signed_Fano_flip_2D_minus_P"],
                         {0: 1, 3: 2, 10: -1})

    def test_exact_hecke_and_braid_reconciliation(self):
        report = run_audit()
        self.assertEqual(report["group_order"], 168)
        self.assertEqual(report["orbital_count"], 25)
        for name in ("identity", "flip", "signed_Fano_flip_2D_minus_P"):
            for result in report["known_operators"][name]["q_checks"].values():
                self.assertTrue(result["hecke"], name)
                self.assertTrue(result["braid"], name)
        for result in report["known_operators"]["diagonal_projector_D"]["q_checks"].values():
            self.assertTrue(result["hecke"])
            self.assertFalse(result["braid"])


if __name__ == "__main__":
    unittest.main()

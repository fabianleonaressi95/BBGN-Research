import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_49_spectral_coefficient_reconciliation import run_audit


class SpectralCoefficientReconciliationTests(unittest.TestCase):
    def test_all_sixteen_exact_hecke_assignments(self):
        report = run_audit()
        self.assertEqual(report["assignments_checked"], 16)
        self.assertTrue(all(row["hecke"] for row in report["assignments"]))
        self.assertIn("no YBE/braid test", report["scope"])


if __name__ == "__main__":
    unittest.main()

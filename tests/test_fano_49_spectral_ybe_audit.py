import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from fano_49_spectral_ybe_audit import run_audit

class SpectralYbeAuditTests(unittest.TestCase):
    def test_all_sixteen_points_are_checked(self):
        report=run_audit()
        self.assertEqual(report["assignments_checked"],16)
        self.assertEqual(len(report["assignments"]),16)
        self.assertTrue(all(row["hecke"] for row in report["assignments"]))
        self.assertEqual(len(report["triple_equality_orbits_checked"]),5)
        self.assertEqual(report["braid_survivors"],sum(row["braid"] for row in report["assignments"]))
    def test_braid_results_are_boolean(self):
        report=run_audit()
        self.assertTrue(all(isinstance(row["braid"],bool) for row in report["assignments"]))

if __name__=="__main__":
    unittest.main()

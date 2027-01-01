import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from fano_25_orbital_idempotent_ybe import run_audit

class IdempotentYbeTransformTests(unittest.TestCase):
    def test_exact_transformed_system(self):
        report=run_audit()
        self.assertEqual(report["group_order"],168)
        self.assertEqual(report["orbital_count"],25)
        self.assertEqual(report["triple_orbit_count"],13)
        self.assertEqual(report["braid_equation_count"],2058)
        self.assertEqual(report["transformed_braid_equation_count"],2058)
        self.assertGreater(report["transformed_braid_monomial_terms"],0)
        self.assertEqual(len(report["sample_checks"]),5)
        self.assertTrue(all(x["braid"] for x in report["sample_checks"]))

if __name__=="__main__":
    unittest.main()

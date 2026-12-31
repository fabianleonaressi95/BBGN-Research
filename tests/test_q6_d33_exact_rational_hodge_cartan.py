"""Unit tests for D33 exact rational Hodge-Cartan & BBGN torsion extension."""
import json
import unittest
from fractions import Fraction as F
from pathlib import Path

from scripts.audits.q6_d33_exact_rational_hodge_cartan import OUT_JSON, main as run_d33


class D33ExactRationalHodgeCartanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        run_d33()
        cls.data = json.loads(Path(OUT_JSON).read_text(encoding="utf-8"))

    def test_exact_rational_identities_hold_over_Q(self):
        self.assertEqual(self.data["rational_so3_edges_verified"], 384)
        self.assertTrue(self.data["exact_curvature_identity_over_Q"])
        self.assertTrue(self.data["exact_modified_curl_identity_over_Q"])
        self.assertEqual(self.data["nonzero_bbgn_torsion_squares"], 96)

    def test_rank_conservation_under_invertible_bbgn_torsion(self):
        self.assertGreater(self.data["rank_R_A_over_Q"], 0)
        self.assertEqual(self.data["rank_R_A_over_Q"], self.data["rank_R_A_tau_over_Q"])
        self.assertGreater(F(self.data["exact_norm2_D_A1_FL_plus_FR"]), 0)
        self.assertGreater(F(self.data["exact_norm2_D_Atau1_FL_plus_FR"]), 0)


if __name__ == "__main__":
    unittest.main()

import json
import unittest
from pathlib import Path

from scripts.audits.q6_geom15_16_exact_audit import OUT, main


class GEOM1516ExactAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        main()
        cls.data = json.loads(Path(OUT).read_text(encoding="utf-8"))

    def test_geom15_exact_invariant_bgn_extension(self):
        r = self.data["GEOM15"]
        self.assertEqual(r["status"], "EXACT_CERTIFICATE_Q")
        self.assertEqual(r["ambient_dimension"], 64)
        self.assertEqual(r["anti_diagonal_exterior_dimension"], 8)
        self.assertEqual(r["invariant_closure_dimension"], 18)
        self.assertEqual(r["auxiliary_dimension"], 10)
        self.assertTrue(r["self_adjoint_in_gram_metric"])
        self.assertTrue(r["intertwining_identity_KT_C_eq_C_M"])

    def test_geom16_exact_curved_acyclic_dilation(self):
        r = self.data["GEOM16"]
        self.assertEqual(r["status"], "EXACT_CERTIFICATE_Q")
        self.assertEqual(r["original_dimensions"], [192, 576, 720])
        self.assertTrue(r["original_curvature_nonzero"])
        self.assertEqual(r["augmented_differential_dimensions"]["Q0"], [768, 192])
        self.assertEqual(r["augmented_differential_dimensions"]["Q1"], [1296, 768])
        self.assertEqual(r["augmented_differential_dimensions"]["Q2"], [720, 1296])
        self.assertTrue(r["Q1_Q0_zero_all_entries"])
        self.assertTrue(r["Q2_Q1_zero_all_entries"])
        self.assertEqual(r["exactness_ranks"], [192, 576, 720])
        self.assertIn("not a nontrivial BGG detour", r["warning"])


if __name__ == "__main__":
    unittest.main()

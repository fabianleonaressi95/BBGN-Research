"""Unit tests for D34 true SE(3; Q) Cartan torsion & 3-component Hodge decomposition."""
import json
import unittest
from pathlib import Path

from scripts.audits.q6_d34_cartan_torsion_hodge import OUT_JSON, main as run_d34


class D34CartanTorsionHodgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        run_d34()
        cls.data = json.loads(Path(OUT_JSON).read_text(encoding="utf-8"))

    def test_flat_teleparallel_preserves_orthogonal_hodge_split(self):
        r = self.data["regimes"][0]
        self.assertEqual(r["nonzero_curvature_squares"], 0)
        self.assertGreater(r["nonzero_cartan_torsion_squares"], 0)
        # In flat Q6 with R^3 fibers, betti_1(Q6) = 0, so harm = 0 and ex + coex = 576
        #Wait: on Q6 2-skeleton, 1-cohomology H^1(Q6) = 0 (since Q6 2-skeleton is simply connected)!
        self.assertEqual(r["rank_method"], "exact_Q_sparse_gaussian")
        self.assertEqual(r["dim_exact_im_D_A"], 189)
        self.assertEqual(r["dim_coexact_im_D_AT1_T"], 387)
        self.assertEqual(r["dim_intersection_exact_cap_coexact"], 0)
        self.assertEqual(r["dim_exact_im_D_A"] + r["dim_coexact_im_D_AT1_T"] + r["dim_harmonic_ker_Delta1"], 576)

    def test_curved_se3_cartan_has_nonzero_exact_coexact_intersection_and_harmonic_shift(self):
        r = self.data["regimes"][1]
        self.assertGreater(r["nonzero_curvature_squares"], 0)
        self.assertGreater(r["nonzero_cartan_torsion_squares"], 0)
        self.assertEqual(r["dim_sum_exact_plus_coexact"] + r["dim_harmonic_ker_Delta1"], 576)
        self.assertEqual(r["rank_method"], "exact_Q_sparse_gaussian")
        self.assertEqual(r["dim_exact_im_D_A"], 192)
        self.assertEqual(r["dim_coexact_im_D_AT1_T"], 532)
        self.assertEqual(r["dim_intersection_exact_cap_coexact"], 148)


if __name__ == "__main__":
    unittest.main()

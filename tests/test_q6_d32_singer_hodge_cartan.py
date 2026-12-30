"""Unit tests for D32 Singer-Hodge-Cartan covariant extension of D31."""
import json
import unittest
from pathlib import Path
import numpy as np

from scripts.audits.q6_d32_singer_hodge_cartan import (
    OUT_JSON,
    main as run_d32,
    singer_q6_cubical_obstruction,
)


class D32SingerHodgeCartanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        run_d32()
        cls.data = json.loads(Path(OUT_JSON).read_text(encoding="utf-8"))

    def test_flat_bundle_preserves_d31_cancellation(self):
        flat = self.data["flat_bundle_regime"]
        self.assertLess(flat["D_A1_D_A_frobenius"], 1e-12)
        self.assertAlmostEqual(flat["D_A1_F_L_norm"], 1.0 / 24.0, places=12)
        self.assertLess(flat["D_A1_F_L_plus_D_A1_F_R_frobenius"], 1e-12)
        self.assertTrue(flat["d31_cancellation_preserved"])

    def test_curved_cartan_breaks_d31_by_exact_holonomy_curvature(self):
        curv = self.data["curved_cartan_regime"]
        self.assertEqual(curv["D0_shape"], [576, 192])
        self.assertEqual(curv["D1_shape"], [720, 576])
        self.assertGreater(curv["D_A1_D_A_frobenius"], 10.0)
        self.assertLess(curv["curvature_formula_max_error"], 1e-12)
        self.assertGreater(curv["D_A1_F_L_plus_D_A1_F_R_frobenius"], 0.05)
        self.assertFalse(curv["d31_cancellation_preserved"])

    def test_singer_is_not_a_q6_cubical_automorphism(self):
        obs = singer_q6_cubical_obstruction()
        self.assertEqual(obs["total_q6_edges"], 192)
        self.assertGreater(obs["broken_edges_S_left_only"], 0)
        self.assertGreater(obs["broken_edges_S_both_sectors"], 0)
        self.assertFalse(obs["preserves_q6_cube_graph"])


if __name__ == "__main__":
    unittest.main()

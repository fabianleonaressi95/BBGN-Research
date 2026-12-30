import json
import unittest
from pathlib import Path

from scripts.audits.q6_geom12_13_14_audit import audit

REPO = Path(__file__).resolve().parents[1]
CERT_PATH = REPO / "certificates" / "Q6_GEOM12_13_14_AUDIT.json"


class Q6Geom121314Tests(unittest.TestCase):
    def test_geom12_13_14(self):
        res = audit()
        g12 = res["geom12_antidiagonal_bgn"]
        self.assertEqual(g12["pullback_antidiagonal_H_tau_coeff"], 2)
        self.assertEqual(g12["pullback_diagonal_H_tau_coeff"], 0)
        self.assertEqual(g12["total_edges_matched_up_to_sector_sign"], 192)

        g13 = res["geom13_curved_bianchi_and_ym"]
        self.assertEqual(g13["non_abelian_bianchi_3cubes_verified"], 160)
        self.assertFalse(g13["satisfies_yang_mills_vacuum"])

        g14 = res["geom14_schur_sturm_uniform"]
        self.assertTrue(g14["sturm_discriminant_negative"])
        self.assertLess(g14["schur_remainder_uniform_upper_bound"], g14["alpha_R"])
        self.assertEqual(g14["uniform_inertia_on_window"], [1127, 1, 0])

    def test_certificate_json_exists(self):
        self.assertTrue(CERT_PATH.exists())
        data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["geom13_curved_bianchi_and_ym"]["non_abelian_bianchi_3cubes_verified"], 160)


if __name__ == "__main__":
    unittest.main()

import json
import unittest
from pathlib import Path

from scripts.audits.q6_t105_mixed_gauge_and_geom_audit import audit

REPO = Path(__file__).resolve().parents[1]
CERT_PATH = REPO / "certificates" / "Q6_T105_MIXED_GAUGE_GEOM.json"


class Q6T105MixedGaugeAndGeomTests(unittest.TestCase):
    def test_geom02_and_t105_mixed_gauge(self):
        res = audit()
        g2 = res["geom02_decomposition"]
        self.assertEqual(g2["epistemic_status"], "EXACT_CERTIFICATE")
        self.assertEqual(g2["total_mixed_LR_squares"], 144)

        t105 = res["t105_mixed_gauge_coupling"]
        self.assertEqual(t105["epistemic_status"], "EXACT_CERTIFICATE")
        self.assertEqual(t105["separable_vertex_lift_nonzero_flux_squares"], 0)
        self.assertEqual(t105["mixed_1form_nonzero_flux_squares"], {"mixed_same_axis": 48})
        self.assertTrue(t105["exact_hermiticity_over_Qi"])
        self.assertTrue(t105["exact_matrix_gauge_covariance_L_prime_eq_G_L_G_dagger"])
        self.assertEqual(t105["geom08_j_invariant_mixed_1form_flux_squares"], {"mixed_same_axis": 48})
        self.assertTrue(t105["geom08_exact_J_commutation_over_Qi"])
        self.assertTrue(t105["geom09_coupled_128_J_invariant_with_J_sym_K"])
        self.assertEqual(t105["geom09_j_breaking_K_mismatches"], 64)
        self.assertTrue(t105["gauge_invariance_tr1_and_tr2_exact"])
        self.assertTrue(t105["separable_kirchhoff_recovery_exact"])

        g4 = res["geom04_block_gershgorin_xyz"]
        self.assertTrue(g4["all_eigenvalues_contained"])

    def test_certificate_json_exists(self):
        self.assertTrue(CERT_PATH.exists())
        data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["t105_mixed_gauge_coupling"]["coupled_operator_dim"], 128)


if __name__ == "__main__":
    unittest.main()

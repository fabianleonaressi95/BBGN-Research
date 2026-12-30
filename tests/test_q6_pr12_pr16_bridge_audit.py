import json
import unittest
from pathlib import Path

from scripts.audits.q6_pr12_pr16_bridge_audit import (
    A_VECS,
    B_VECS,
    EPS,
    MU,
    audit_cartan_diagonal_transport,
    audit_cochain_map_and_schur,
    audit_correspondence_and_dimensions,
    certify_endpoint_inertia,
)

REPO = Path(__file__).resolve().parents[1]
CERT_PATH = REPO / "certificates" / "Q6_PR12_PR16_BRIDGE_AUDIT.json"


class Q6PR12PR16BridgeAuditTests(unittest.TestCase):
    def test_correspondence_and_dimensions(self):
        res = audit_correspondence_and_dimensions()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        self.assertEqual(res["freudenthal_simplex_counts"], [64, 592, 1440, 960])
        self.assertEqual(res["pr12_family_A_dims"], [64, 1720, 5136, 3696])
        self.assertEqual(res["pr12_family_B_dims"], [64, 1712, 5088, 3648])
        self.assertEqual(res["pr16_cubical_dims"], {"C0": 192, "C1": 576, "C2": 720})
        self.assertTrue(res["inclusion_maps_strictly_block_diagonal"])

    def test_cartan_diagonal_transport(self):
        res = audit_cartan_diagonal_transport()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        flat = res["regimes"]["flat_teleparallel"]
        self.assertEqual(flat["both_zero"], 144)
        self.assertEqual(flat["torsion_only"], 96)
        self.assertEqual(flat["curvature_only"], 0)
        self.assertEqual(flat["curvature_and_torsion_nonzero"], 0)

        curved = res["regimes"]["curved_cayley_bbgn"]
        self.assertEqual(curved["both_zero"], 0)
        self.assertEqual(curved["torsion_only"], 16)
        self.assertEqual(curved["curvature_only"], 0)
        self.assertEqual(curved["curvature_and_torsion_nonzero"], 224)

    def test_cochain_map_and_schur(self):
        res = audit_cochain_map_and_schur()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        self.assertEqual(res["flat_torsion_free_cochain_map_mismatches"], 0)
        self.assertEqual(res["curved_cartan_residual_identity_matches"], 240)
        self.assertEqual(res["schur_diagonal_elimination_mismatches"], 0)
        self.assertFalse(res["pr16_is_schur_or_restriction_of_pr12"])

    def test_exact_inertia_endpoints(self):
        a_left = certify_endpoint_inertia("A_left", A_VECS, EPS[0], MU[0])
        a_right = certify_endpoint_inertia("A_right", A_VECS, EPS[1], MU[1])
        b_left = certify_endpoint_inertia("B_left", B_VECS, EPS[0], MU[0])
        b_right = certify_endpoint_inertia("B_right", B_VECS, EPS[1], MU[1])
        self.assertEqual(
            [a_left["inertia"]["negative"], a_right["inertia"]["negative"], b_left["inertia"]["negative"], b_right["inertia"]["negative"]],
            [7, 6, 6, 7],
        )
        for ep in (a_left, a_right, b_left, b_right):
            for comp in ep["components"]:
                self.assertEqual(comp["failed_gershgorin_rows"], 0)

    def test_certificate_json_matches_expected(self):
        self.assertTrue(CERT_PATH.exists())
        data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["exact_inertia_endpoints"]["negative_eigenvalue_pattern"], [7, 6, 6, 7])


if __name__ == "__main__":
    unittest.main()

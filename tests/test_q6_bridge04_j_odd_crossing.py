import json
import unittest
from pathlib import Path

from scripts.audits.q6_bridge04_j_odd_crossing import audit

REPO = Path(__file__).resolve().parents[1]
CERT_PATH = REPO / "certificates" / "Q6_BRIDGE04_J_ODD_CROSSING.json"


class Q6Bridge04Tests(unittest.TestCase):
    def test_j_odd_crossing_isolation(self):
        res = audit()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        self.assertEqual(res["inertia_eps0_mu_left"]["neg"], 0)
        self.assertEqual(res["inertia_A_left"]["neg"], 1)
        self.assertEqual(res["inertia_A_right"]["neg"], 0)
        self.assertEqual(res["inertia_A_left_minus_shift"]["neg"], 1)
        self.assertEqual(res["inertia_A_right_minus_shift"]["neg"], 1)
        self.assertTrue(res["lambda_2_strictly_positive_along_segment"])
        self.assertTrue(res["critical_mode_simple_and_isolated"])
        self.assertEqual(res["geom10_coupled_kappa"], "1/100")
        self.assertEqual(res["geom10_coupled_inertia_1128"]["neg"], 1)
        self.assertEqual(res["geom10_coupled_inertia_1128"]["pos"], 1127)
        self.assertEqual(res["geom11_j_odd_neg_pattern"], [1, 0, 0, 1])

    def test_certificate_json_exists(self):
        self.assertTrue(CERT_PATH.exists())
        data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["j_odd_dim"], 564)


if __name__ == "__main__":
    unittest.main()

import json
import unittest
from pathlib import Path

from scripts.audits.q6_bridge03_diagonal_coherent_codes import audit

REPO = Path(__file__).resolve().parents[1]
CERT_PATH = REPO / "certificates" / "Q6_BRIDGE03_DIAGONAL_COHERENT_CODES.json"


class Q6Bridge03Tests(unittest.TestCase):
    def test_diagonal_coherent_cases(self):
        res = audit()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        c = res["cases"]
        self.assertEqual(c["baseline_hexagram_q2_m3_d3"]["diagonal_intersection_size"], 4)
        self.assertEqual(c["problem_6_32_q3_m4_d3"]["code_size"], 243)
        self.assertEqual(c["problem_6_32_q3_m4_d3"]["d_min"], 3)
        self.assertEqual(c["problem_6_32_q3_m4_d3"]["diagonal_intersection_size"], 27)
        self.assertEqual(c["problem_6_30_q2_m4_d4"]["code_size"], 16)
        self.assertEqual(c["problem_6_30_q2_m4_d4"]["d_min"], 4)
        self.assertEqual(c["problem_6_30_q2_m4_d4"]["diagonal_intersection_size"], 8)
        self.assertEqual(c["problem_6_31_k3_q2_m3_d3"]["d_min"], 3)
        self.assertEqual(c["problem_6_31_k3_q2_m3_d3"]["diagonal_intersection_size"], 8)

    def test_certificate_json_exists(self):
        self.assertTrue(CERT_PATH.exists())
        data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["cases"]["problem_6_32_q3_m4_d3"]["diagonal_intersection_size"], 27)


if __name__ == "__main__":
    unittest.main()

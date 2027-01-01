import copy
import json
import unittest
from pathlib import Path

from geocert.producer import produce
from geocert.verify import verify


class GeoCertTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parents[1] / "examples" / "filled_triangle.json").read_text())
        self.cert = produce(self.data)

    def test_triangle_certificate(self):
        self.assertEqual(self.cert["boundary_ranks"], {"1": 2, "2": 1})
        self.assertEqual(self.cert["betti_numbers"], {"0": 1, "1": 0, "2": 0})
        self.assertEqual(self.cert["chain_checks"], {"2": True})
        self.assertTrue(verify(self.data, self.cert))

    def test_tampered_rank_rejected(self):
        bad = copy.deepcopy(self.cert)
        bad["boundary_ranks"]["1"] = 3
        self.assertFalse(verify(self.data, bad))

    def test_tampered_matrix_rejected(self):
        bad_data = copy.deepcopy(self.data)
        bad_data["boundaries"]["2"][0][0] = 2
        self.assertFalse(verify(bad_data, self.cert))

    def test_tampered_digest_rejected(self):
        bad = copy.deepcopy(self.cert)
        bad["input_sha256"] = "0" * 64
        self.assertFalse(verify(self.data, bad))

    def test_non_chain_complex_rejected(self):
        bad_data = copy.deepcopy(self.data)
        bad_data["boundaries"]["2"][0][0] = 2
        bad_cert = produce(bad_data)
        self.assertFalse(verify(bad_data, bad_cert))

    def test_gf2_rank(self):
        data = {"schema": "geocert.input.v1", "coefficient_domain": "GF2", "groups": {"0": 2, "1": 1}, "boundaries": {"1": [[1], [1]]}}
        cert = produce(data)
        self.assertEqual(cert["boundary_ranks"], {"1": 1})
        self.assertTrue(verify(data, cert))


if __name__ == "__main__":
    unittest.main()

"""Unit tests for exact dyadic congruence + integer Gershgorin inertia certifier."""
import json
import unittest
from fractions import Fraction as F
from pathlib import Path

from scripts.audits.matrix_1720_dyadic_gershgorin_inertia import (
    OUT_JSON,
    certify_component_exact,
    certify_2x2_block_gershgorin,
)


class DyadicGershgorinInertiaTests(unittest.TestCase):
    def test_zero_diagonal_indefinite_2x2_block(self):
        # Eigenvalues of [[0,3,1],[3,0,1],[1,1,5]]:
        # diag(2x2) has det=-9, schur = 5 - [1,1][[0,1/3],[1/3,0]][1,1] = 5 - 2/3 = 13/3 > 0 => (2 pos, 1 neg)
        M = {
            (0, 1): F(3), (1, 0): F(3),
            (0, 2): F(1), (2, 0): F(1),
            (1, 2): F(1), (2, 1): F(1),
            (2, 2): F(5),
        }
        res = certify_component_exact(M, 3, 1, k_bits=24)
        self.assertEqual(res["failed_gershgorin_rows"], 0)
        self.assertGreaterEqual(res["blocks_2x2"], 1)
        self.assertEqual((res["pos"], res["neg"], res["zero"]), (2, 1, 0))

    def test_symmetric_block_uses_max_row_radius_not_sum(self):
        # D=[[0,3],[3,0]] has eigenvalues +/-3. The full symmetric
        # off-block remainder has global maximum absolute row sum 2,
        # so ||E||_2 <= 2 < 3 and inertia is stable.
        self.assertTrue(certify_2x2_block_gershgorin(0, 3, 0, 2, 2))
        # At global radius 3, strict separation from zero is not certified.
        self.assertFalse(certify_2x2_block_gershgorin(0, 3, 0, 3, 3))

    def test_four_endpoint_certificate_exists_and_matches_7_6_6_7(self):
        data = json.loads(Path(OUT_JSON).read_text(encoding="utf-8"))
        status = data.get("status")
        self.assertIsInstance(status, str)
        self.assertTrue(status.startswith("EXACT_CERTIFICATE"), status)
        self.assertEqual(data["endpoint_negative_counts"], [7, 6, 6, 7])
        self.assertIn("global max_i", data["block_gershgorin"]["external_row_radius"])
        for ep in data["endpoints"]:
            self.assertEqual(ep["inertia"]["zero"], 0)
            for comp in ep["components"]:
                self.assertEqual(comp["failed_gershgorin_rows"], 0)
                self.assertGreater(comp["global_offblock_row_radius"], 0)


if __name__ == "__main__":
    unittest.main()

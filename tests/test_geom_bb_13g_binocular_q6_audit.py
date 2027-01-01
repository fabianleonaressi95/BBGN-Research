import unittest
from certificates.geom_bb_13g_binocular_q6_audit import audit


class BinocularQ6AuditTests(unittest.TestCase):
    def test_exact_binocular_and_clifford_checks(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertTrue(result["exact"])
        self.assertTrue(result["common_frame_relative_Q_invariant"])
        self.assertTrue(result["independent_eye_frame_changes_alter_Q_generically"])
        self.assertTrue(result["Clifford_anticommutator_preserved"])
        self.assertEqual(result["rectified_pinhole_example"]["disparity_px"], 50)


if __name__ == "__main__":
    unittest.main()

import unittest
from certificates.geom_bb_13h_common_relative_q6 import run_audit

class CommonRelativeQ6Tests(unittest.TestCase):
    def test_exact_lie_algebra_and_clifford_preservation(self):
        result=run_audit()
        self.assertEqual(result["status"],"PASS")
        self.assertTrue(result["left_right_commute"])
        self.assertTrue(result["common_relative_brackets"])
        self.assertTrue(result["clifford_preserved"])

if __name__=="__main__":
    unittest.main()

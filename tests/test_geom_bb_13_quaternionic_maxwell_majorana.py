import unittest

from certificates.geom_bb_13_quaternionic_maxwell_majorana_audit import audit


class GeomBB13AuditTest(unittest.TestCase):
    def test_exact_algebra(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertIs(result["exact"], True)
        self.assertTrue(all(value == "PASS" for value in result["checks"].values()))


if __name__ == "__main__":
    unittest.main()

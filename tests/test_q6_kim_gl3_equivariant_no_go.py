import unittest

from scripts.audits.q6_kim_gl3_equivariant_no_go import audit


class Q6KimGL3EquivarianceNoGoTests(unittest.TestCase):
    def test_full_gl3_equivariant_m7_d5_extension_is_impossible(self):
        result = audit()
        self.assertEqual(result["coinvariant_difference_span_rank"], 9)
        self.assertEqual(result["coinvariant_dimension"], 1)
        self.assertIn("NO-GO", result["conclusion"])
        orbit = result["orbit_equivariant_lift"]
        self.assertEqual(orbit["orbit_size"], 84)
        self.assertEqual(orbit["stabilizer_order"], 2)
        self.assertEqual(orbit["induced_direct_sum_parameters"], [1176, 504, 5])


if __name__ == "__main__":
    unittest.main()

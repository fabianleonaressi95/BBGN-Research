import unittest

from certificates.geom_bb_13_fano_c3_intertwiner import audit


class FanoC3IntertwinerTest(unittest.TestCase):
    def test_exact_fano_c3_intertwiner_and_obstruction(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertIs(result["exact"], True)
        self.assertEqual(result["GL_3_2_order"], 168)
        self.assertEqual(result["line_stabilizer_order"], 24)
        self.assertEqual(result["induced_permutations"], 6)
        self.assertEqual(result["induced_line_stabilizer"], "S3")
        self.assertEqual(result["GL_equivariant_cyclic_orientation"], "IMPOSSIBLE")


if __name__ == "__main__":
    unittest.main()

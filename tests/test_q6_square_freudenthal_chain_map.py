import unittest

from scripts.audits.q6_square_freudenthal_chain_map import audit


class Q6SquareFreudenthalChainMapTests(unittest.TestCase):
    def test_exact_square_to_two_triangle_chain_map(self):
        result = audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["square_checks"], 240)
        self.assertEqual(result["freudenthal_geometric_simplices"]["distinct_triangles_used_by_squares"], 480)
        self.assertTrue(result["all_two_triangle_boundaries_equal_cubical_boundary"])
        self.assertTrue(result["all_internal_diagonals_cancel_with_opposite_sign"])

    def test_geometric_edge_counts(self):
        result = audit()
        cells = result["freudenthal_geometric_simplices"]
        self.assertEqual(cells["square_boundary_axis_edges_used"], 192)
        self.assertEqual(cells["square_diagonals_used"], 240)


if __name__ == "__main__":
    unittest.main()

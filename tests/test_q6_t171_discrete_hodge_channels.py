import unittest
from scripts.audits.q6_t171_discrete_hodge_channels import audit

class T171Q6DiscreteHodgeChannelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_full_q6_two_skeleton(self):
        self.assertEqual(self.result["q6_cells"], {"vertices": 64, "edges": 192, "squares": 240})

    def test_t171_barycentre_response_is_exact_covariance_response(self):
        result = self.result["t171"]
        self.assertTrue(result["probability_tangent_mass_zero"])
        self.assertTrue(result["covariance_identity_exact"])
        self.assertEqual(result["barycentre_response"], ["1/4", "0", "0", "0", "0", "0"])
        self.assertEqual(result["barycentre_response"], result["covariance_times_gradient"])

    def test_total_edge_response_is_exact_and_closed(self):
        result = self.result["discrete_gradient"]
        self.assertEqual(result["edge_response"], "F = d_0(p_dot)")
        self.assertEqual(result["left_edge_count"], 96)
        self.assertEqual(result["right_edge_count"], 96)
        self.assertTrue(result["total_d1F_zero_on_all_240_squares"])

    def test_left_right_curls_are_nonzero_and_cancel_exactly(self):
        result = self.result["directional_curl"]
        self.assertEqual(result["nonzero_left_sector_faces"], 16)
        self.assertTrue(result["all_nonzero_faces_are_mixed_LR_(0,3)"])
        self.assertEqual(result["left_curl_value"], "-1/96")
        self.assertEqual(result["right_curl_value_on_same_faces"], "+1/96")
        self.assertTrue(result["opposite_curls_cancel_exactly"])

    def test_hodge_projection_consequence_is_scoped_correctly(self):
        result = self.result["hodge_consequence"]
        self.assertTrue(result["total_response_is_exact"])
        self.assertTrue(result["total_coexact_projection_zero"])
        self.assertTrue(result["left_and_right_coexact_projections_are_opposites"])
        self.assertTrue(result["each_sector_has_nonzero_coexact_component"])
        self.assertEqual(result["status"], "PROVED_BY_ORTHOGONAL_HODGE_DECOMPOSITION")

if __name__ == "__main__":
    unittest.main()
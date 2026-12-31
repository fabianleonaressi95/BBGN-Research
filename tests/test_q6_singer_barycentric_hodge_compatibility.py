import unittest

from scripts.audits.q6_singer_barycentric_hodge_compatibility import audit


class SingerBarycentricHodgeCompatibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_t171_covariance_and_affine_response_exactly(self):
        self.assertEqual(self.result["t171"]["status"], "EXACT_CERTIFICATE")
        self.assertTrue(self.result["t171"]["exact_covariance_identity"])
        self.assertTrue(self.result["t171"]["exact_affine_specialization_sigma_g"])

    def test_singer_permutation_representation_is_natural_for_t171(self):
        result = self.result["singer_t171_naturality"]
        self.assertEqual(result["fano_point_cycle_order"], 7)
        self.assertTrue(result["permutation_representation_orthogonal"])
        self.assertTrue(result["barycentre_naturality"])
        self.assertTrue(result["covariance_congruence"])
        self.assertTrue(result["response_equivariance"])
        self.assertFalse(result["geometric_embedding_in_R2_or_R3_claimed"])

    def test_singer_is_not_a_standard_cubical_symmetry(self):
        result = self.result["t253_cubical_obstruction"]
        self.assertEqual(result["weights"], [1, 2])
        self.assertFalse(result["standard_Q3_graph_automorphism"])
        self.assertFalse(result["standard_Q6_cubical_chain_map_from_diagonal_action"])

    def test_hodge_claims_keep_their_correct_scope(self):
        t173 = self.result["t173_gradient_curl_split"]
        self.assertEqual(t173["gradient_cluster"]["dimension"], 6)
        self.assertEqual(t173["coexact_curl_cluster"]["dimension"], 15)
        self.assertEqual(t173["left_right_identification"], "NOT_ESTABLISHED")
        t354 = self.result["t354_split_hodge"]
        self.assertEqual(t354["adapted_metric_parameter"], "lambda > 0")
        self.assertEqual(t354["hodge_intertwining"], "PROVED_UNDER_T354_HYPOTHESES")
        self.assertEqual(t354["singer_equivariance"], "NOT_ESTABLISHED")

    def test_overall_open_bridges_are_not_promoted(self):
        overall = self.result["overall"]
        self.assertEqual(overall["conditional_singer_barycentre_naturality"], "PROVED")
        self.assertEqual(overall["standard_Q6_singer_hodge_compatibility"],
                         "OPEN_BLOCKED_BY_NON_CUBICAL_ACTION")
        self.assertEqual(overall["T171_to_discrete_gradient_curl_coupling"], "OPEN")
        self.assertEqual(overall["bbgn_torsion_coupling"], "OPEN")


if __name__ == "__main__":
    unittest.main()

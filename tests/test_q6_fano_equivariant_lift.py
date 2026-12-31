import unittest

from neural_network.q6_fano_equivariance import (
    apply_matrix,
    audit,
    evaluation_word,
    fano14_action,
    fano_covector_permutation,
    gl3_matrices,
    globally_channel_preserving_slot_permutations,
    interleaved_to_channel_order,
    channel_to_interleaved_order,
    paired_slot_permutations,
    q6_action,
    q6_product_action,
    fano14_product_action,
    q6_to_fano,
    simplex_syndrome,
)


class Q6FanoEquivarianceTests(unittest.TestCase):
    def test_exact_group_orders(self):
        self.assertEqual(len(gl3_matrices()), 168)
        self.assertEqual(len(paired_slot_permutations()), 48)
        self.assertEqual(len(globally_channel_preserving_slot_permutations()), 12)

    def test_fano_evaluation_is_simplex_code(self):
        words = {evaluation_word(u) for u in range(8)}
        self.assertEqual(len(words), 8)
        self.assertEqual({sum(w) for w in words}, {0, 4})
        self.assertTrue(all(simplex_syndrome(w) == 0 for w in words))

    def test_intertwining_all_gl3_and_channel_exchange(self):
        for matrix in gl3_matrices():
            fano_covector_permutation(matrix)
            for q_int in range(64):
                q = tuple((q_int >> i) & 1 for i in range(3))
                r = tuple((q_int >> (i + 3)) & 1 for i in range(3))
                state = q + r
                for swap in (False, True):
                    self.assertEqual(
                        fano14_action(q6_to_fano(state), matrix, swap),
                        q6_to_fano(q6_action(state, matrix, swap)),
                    )

    def test_independent_left_and_right_GL_actions(self):
        identity = (1, 2, 4)
        for matrix in gl3_matrices():
            for q_int in range(64):
                left = tuple((q_int >> i) & 1 for i in range(3))
                right = tuple((q_int >> (i + 3)) & 1 for i in range(3))
                state = left + right
                for swap in (False, True):
                    self.assertEqual(
                        fano14_product_action(
                            q6_to_fano(state), matrix, identity, swap
                        ),
                        q6_to_fano(
                            q6_product_action(state, matrix, identity, swap)
                        ),
                    )
                    self.assertEqual(
                        fano14_product_action(
                            q6_to_fano(state), identity, matrix, swap
                        ),
                        q6_to_fano(
                            q6_product_action(state, identity, matrix, swap)
                        ),
                    )

    def test_channel_exchange_and_diagonal_are_distinct_from_antipode(self):
        matrix = (1, 2, 4)
        q = (1, 0, 0, 0, 0, 0)
        swapped = q6_action(q, matrix, True)
        self.assertEqual(swapped, q[3:] + q[:3])
        self.assertNotEqual(swapped, tuple(1 - bit for bit in q))

    def test_diagonal_simplex_is_inside_hamming_core(self):
        for u in range(8):
            word = evaluation_word(u)
            self.assertEqual(simplex_syndrome(word), 0)
            self.assertEqual(q6_to_fano(
                tuple((u >> i) & 1 for i in range(3)) * 2
            ), word + word)

    def test_interleaved_channel_order_round_trip(self):
        for q_int in range(64):
            interleaved = tuple((q_int >> i) & 1 for i in range(6))
            channel = interleaved_to_channel_order(interleaved)
            self.assertEqual(channel_to_interleaved_order(channel), interleaved)

    def test_audit_summary(self):
        result = audit()
        self.assertEqual(result["full_channel_basis_group_order"], 56448)
        self.assertEqual(result["diagonal_stabilizer_order"], 336)
        self.assertEqual(result["q6_action_order_including_channel_exchange"], 336)
        self.assertEqual(result["canonical_lift_rank"], 6)
        self.assertEqual(result["two_channel_lift_parameters"], "[14,6,4]_2")
        self.assertFalse(result["global_antipode_central_under_GL3"])


if __name__ == "__main__":
    unittest.main()

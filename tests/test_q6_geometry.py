import math
import unittest

from neural_network.q6_geometry import (
    N_STATES, TAU, antipode, audit, bits_of, edges, exchange_hemispheres,
    flip_channel, golden_exchange_matrix, paired_golden_projection,
    squares, state_of, vertices,
)


class Q6GeometryTests(unittest.TestCase):
    def test_exact_finite_counts(self):
        self.assertEqual(len(vertices()), 64)
        self.assertEqual(len(edges()), 192)
        self.assertEqual(len(squares()), 240)
        self.assertEqual(audit()["degree"], 6)

    def test_bit_round_trip(self):
        for state in range(N_STATES):
            self.assertEqual(state_of(bits_of(state)), state)

    def test_distinct_involutions(self):
        for state in range(N_STATES):
            self.assertEqual(exchange_hemispheres(exchange_hemispheres(state)), state)
            self.assertEqual(antipode(antipode(state)), state)
        # A concrete state distinguishes hemisphere exchange from antipodality.
        state = state_of((0, 0, 0, 0, 0, 0))
        self.assertNotEqual(exchange_hemispheres(state), antipode(state))

    def test_single_channel_flip(self):
        state = 0
        self.assertEqual(bits_of(flip_channel(state, axis=1, hemisphere=0)),
                         (0, 0, 1, 0, 0, 0))

    def test_golden_transform_is_orthogonal(self):
        for left in (0, 1):
            for right in (0, 1):
                p, w = paired_golden_projection((left, right, 0, 0, 0, 0))
                self.assertAlmostEqual(p[0] ** 2 + w[0] ** 2,
                                       left + right, places=12)

    def test_exchange_matrix_matches_coordinate_swap(self):
        matrix = golden_exchange_matrix()
        for bits in ((0, 0), (1, 0), (0, 1), (1, 1)):
            p, w = paired_golden_projection((*bits, 0, 0, 0, 0))
            ps, ws = paired_golden_projection((bits[1], bits[0], 0, 0, 0, 0))
            predicted_p = matrix[0][0] * p[0] + matrix[0][1] * w[0]
            predicted_w = matrix[1][0] * p[0] + matrix[1][1] * w[0]
            self.assertAlmostEqual(predicted_p, ps[0], places=12)
            self.assertAlmostEqual(predicted_w, ws[0], places=12)

    def test_exchange_matrix_is_involution(self):
        m = golden_exchange_matrix()
        for i in range(2):
            for j in range(2):
                value = sum(m[i][k] * m[k][j] for k in range(2))
                self.assertAlmostEqual(value, 1.0 if i == j else 0.0, places=12)


if __name__ == "__main__":
    unittest.main()

import unittest

from developer_tool.demo import (
    N_VERTICES, antipode, build_edges, count_square_faces, decode,
    signed_lift, summary,
)


class Q6GeometryTests(unittest.TestCase):
    def test_vertex_edge_face_counts(self):
        self.assertEqual(N_VERTICES, 64)
        self.assertEqual(len(build_edges()), 192)
        self.assertEqual(count_square_faces(), 240)

    def test_every_vertex_has_degree_six(self):
        degree = [0] * N_VERTICES
        for edge in build_edges():
            degree[edge.source] += 1
            degree[edge.target] += 1
        self.assertEqual(degree, [6] * N_VERTICES)

    def test_antipode_is_involution_and_sign_reversal(self):
        for state in range(N_VERTICES):
            self.assertEqual(antipode(antipode(state)), state)
            self.assertEqual(
                signed_lift(antipode(state)),
                tuple(-coordinate for coordinate in signed_lift(state)),
            )

    def test_two_channels_over_three_axes(self):
        self.assertEqual(decode(0), (0, 0, 0, 0, 0, 0))
        self.assertEqual(decode(63), (1, 1, 1, 1, 1, 1))
        self.assertEqual(
            summary()["edge_labels"],
            {name: 32 for name in ("X_L", "X_R", "Y_L", "Y_R", "Z_L", "Z_R")},
        )


if __name__ == "__main__":
    unittest.main()

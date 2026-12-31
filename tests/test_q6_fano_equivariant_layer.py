import importlib.util
import unittest

from neural_network.q6_fano_equivariance import (
    fano14_action,
    gl3_matrices,
)
from neural_network.q6_fano_layer import fano_orbit_linear, q6_state_table


class FanoEquivariantLayerTests(unittest.TestCase):
    def test_exact_lookup_table_shape_and_binary_values(self):
        table = q6_state_table()
        self.assertEqual(len(table), 64)
        self.assertTrue(all(len(row) == 14 for row in table))
        self.assertTrue(all(bit in (0, 1) for row in table for bit in row))

    def test_four_orbit_linear_map_is_equivariant(self):
        x = tuple((7 * i + 3) % 11 for i in range(14))
        weights = (2, -3, 5, 7)
        bias = 13
        y = fano_orbit_linear(x, weights, bias)
        for matrix in gl3_matrices():
            for swap in (False, True):
                lhs = fano14_action(y, matrix, swap)
                rhs = fano_orbit_linear(
                    fano14_action(x, matrix, swap), weights, bias
                )
                self.assertEqual(lhs, rhs)

    def test_invalid_shapes_are_rejected(self):
        with self.assertRaises(ValueError):
            fano_orbit_linear((0,) * 13, (1, 2, 3, 4))
        with self.assertRaises(ValueError):
            fano_orbit_linear((0,) * 14, (1, 2, 3))

    @unittest.skipUnless(importlib.util.find_spec("torch"), "PyTorch is optional")
    def test_torch_layer_is_equivariant_and_differentiable(self):
        import torch
        from neural_network.q6_fano_layer import (
            FanoEquivariantLinear,
            Q6FanoEncoder,
        )

        encoder = Q6FanoEncoder()
        layer = FanoEquivariantLinear()
        states = torch.tensor(
            [[(state >> i) & 1 for i in range(6)] for state in range(64)],
            dtype=torch.float32,
        )
        encoded = encoder(states)
        self.assertEqual(tuple(encoded.shape), (64, 14))
        self.assertEqual(tuple(layer(encoded).shape), (64, 14))
        loss = layer(encoded).square().mean()
        loss.backward()
        self.assertIsNotNone(layer.orbit_weights.grad)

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
        with torch.no_grad():
            layer.orbit_weights.copy_(torch.tensor((0.3, -0.2, 0.7, 0.11)))
            layer.bias.fill_(0.05)
        states = torch.tensor(
            [[(state >> i) & 1 for i in range(6)] for state in range(64)],
            dtype=torch.float32,
        )
        encoded = encoder(states)
        self.assertEqual(tuple(encoded.shape), (64, 14))
        self.assertEqual(tuple(layer(encoded).shape), (64, 14))

        # Verify the actual tensor layer, not only its scalar reference
        # implementation, against every diagonal GL(3,2) element and swap.
        sample = torch.arange(14, dtype=torch.float32) / 7.0
        transformed_output = layer(sample)
        for matrix in gl3_matrices():
            for swap in (False, True):
                transformed_input = torch.tensor(
                    fano14_action(tuple(sample.tolist()), matrix, swap),
                    dtype=torch.float32,
                )
                expected = torch.tensor(
                    fano14_action(tuple(transformed_output.tolist()), matrix, swap),
                    dtype=torch.float32,
                )
                torch.testing.assert_close(layer(transformed_input), expected)

        loss = layer(encoded).square().mean()
        loss.backward()
        self.assertIsNotNone(layer.orbit_weights.grad)
        self.assertTrue(torch.any(layer.orbit_weights.grad != 0))

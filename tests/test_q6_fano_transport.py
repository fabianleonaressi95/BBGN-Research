import unittest
from itertools import permutations

from neural_network.q6_fano_transport import (
    audit_named_frame_equivariance, flat_parallel_transport,
    fano_feature_action, q6_axis_channel_action, q6_covariant_difference,
    q6_fano_transport_block, transform_q6_signal,
)
from neural_network.q6_fano_layer import FANO_FEATURES
from neural_network.q6_geometry import N_STATES


class Q6FanoTransportTests(unittest.TestCase):
    def setUp(self):
        self.signal = tuple(
            tuple(((state + 3) * (j + 5) % 29 - 14) / 7.0
                  for j in range(FANO_FEATURES))
            for state in range(N_STATES)
        )

    def test_flat_transport_is_identity(self):
        row = tuple(float(i) for i in range(FANO_FEATURES))
        self.assertEqual(flat_parallel_transport(row), row)

    def test_six_direction_covariant_difference(self):
        grad = q6_covariant_difference(self.signal)
        self.assertEqual(len(grad), N_STATES)
        self.assertTrue(all(len(row) == FANO_FEATURES for row in grad))
        # Constant sections are parallel and have zero covariant difference.
        constant = tuple((1.0,) * FANO_FEATURES for _ in range(N_STATES))
        self.assertEqual(q6_covariant_difference(constant),
                         tuple((0.0,) * FANO_FEATURES for _ in range(N_STATES)))

    def test_axis_and_channel_actions_are_involutive(self):
        for perm in permutations(range(3)):
            for state in range(N_STATES):
                transformed = q6_axis_channel_action(state, perm, True)
                inverse = tuple(perm.index(i) for i in range(3))
                self.assertEqual(q6_axis_channel_action(transformed, inverse, True), state)

    def test_block_equivariant_under_named_frame_group(self):
        weights = (0.7, -0.2, 0.35, 0.1)
        for perm in permutations(range(3)):
            for exchange in (False, True):
                lhs = q6_fano_transport_block(
                    transform_q6_signal(self.signal, perm, exchange),
                    weights, 0.13, 0.4
                )
                rhs = transform_q6_signal(
                    q6_fano_transport_block(self.signal, weights, 0.13, 0.4),
                    perm, exchange
                )
                for left, right in zip(lhs, rhs):
                    for a, b in zip(left, right):
                        self.assertAlmostEqual(a, b, places=10)


    def test_torch_block_equivariance_and_gradient(self):
        try:
            import torch
            from neural_network.q6_fano_transport import Q6FanoTransportBlock
        except ImportError:
            self.skipTest("PyTorch not installed")
        model = Q6FanoTransportBlock()
        signal = torch.tensor(self.signal, dtype=torch.float32).unsqueeze(0)
        output = model(signal)
        self.assertEqual(tuple(output.shape), (1, N_STATES, FANO_FEATURES))
        output.square().mean().backward()
        self.assertIsNotNone(model.transport_strength.grad)
        self.assertTrue(torch.isfinite(model.transport_strength.grad))
        self.assertIsNotNone(model.fano.orbit_weights.grad)
        # Tensor-level equivariance for the complete named-frame group.
        with torch.no_grad():
            for perm in permutations(range(3)):
                for exchange in (False, True):
                    transformed = torch.tensor(
                        transform_q6_signal(self.signal, perm, exchange),
                        dtype=torch.float32,
                    ).unsqueeze(0)
                    lhs = model(transformed)
                    rhs = torch.tensor(
                        transform_q6_signal(model(signal)[0].tolist(), perm, exchange),
                        dtype=torch.float32,
                    ).unsqueeze(0)
                    self.assertTrue(torch.allclose(lhs, rhs, atol=2e-5, rtol=2e-5))

    def test_exact_audit(self):
        result = audit_named_frame_equivariance()
        self.assertEqual(result["group_order"], 12)
        self.assertEqual(result["scalar_intertwining_checks"], 12 * 64 * 14)


if __name__ == "__main__":
    unittest.main()

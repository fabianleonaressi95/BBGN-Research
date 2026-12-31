"""Dataset-side occupancy audit for the continuous Middlebury -> canonical Q6 lift."""
from __future__ import annotations

import numpy as np


def summarize_q6_posterior(posterior: np.ndarray) -> dict[str, object]:
    """Summarize soft and hard occupancy in canonical interleaved Q6 order."""
    p = np.asarray(posterior, dtype=float)
    if p.ndim != 2 or p.shape[1] != 64 or len(p) == 0:
        raise ValueError("posterior must be a non-empty (N,64) array")
    if not np.all(np.isfinite(p)) or np.any(p < 0):
        raise ValueError("posterior must be finite and nonnegative")
    if not np.allclose(p.sum(axis=1), 1.0, atol=1e-8):
        raise ValueError("posterior rows must sum to one")
    mass = p.mean(axis=0)
    entropy_each = -np.sum(np.where(p > 0, p * np.log(np.maximum(p, 1e-300)), 0.0), axis=1)
    bit_marginals = []
    for bit in range(6):
        states = np.arange(64)
        bit_marginals.append(float(mass[((states >> bit) & 1) == 1].sum()))
    argmax = np.argmax(p, axis=1)
    hard_counts = np.bincount(argmax, minlength=64)
    # Backward-compatible channel-major view (X_L,Y_L,Z_L,X_R,Y_R,Z_R).
    channel_major = [
        bit_marginals[0], bit_marginals[2], bit_marginals[4],
        bit_marginals[1], bit_marginals[3], bit_marginals[5],
    ]
    return {
        "sample_count": int(len(p)),
        "mean_state_mass": [float(x) for x in mass],
        "hard_argmax_state_counts": [int(x) for x in hard_counts],
        "states_with_soft_mass_gt_1e-3": int(np.count_nonzero(mass > 1e-3)),
        "states_ever_argmax": int(np.count_nonzero(hard_counts)),
        "mean_entropy_nats": float(entropy_each.mean()),
        "effective_states_exp_entropy": float(np.exp(entropy_each.mean())),
        "bit_one_marginals_interleaved_XL_XR_YL_YR_ZL_ZR": bit_marginals,
        "bit_one_marginals_channel_major_XL_YL_ZL_XR_YR_ZR": channel_major,
    }

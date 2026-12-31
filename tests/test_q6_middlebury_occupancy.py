import numpy as np
import pytest

from src.q6_middlebury_occupancy import summarize_q6_posterior


def test_uniform_posterior_uses_all_64_states():
    p = np.full((3, 64), 1 / 64)
    result = summarize_q6_posterior(p)
    assert result["states_with_soft_mass_gt_1e-3"] == 64
    assert result["states_ever_argmax"] == 1  # deterministic tie breaks to state 0
    assert result["effective_states_exp_entropy"] == pytest.approx(64.0)
    assert result["bit_one_marginals_interleaved_XL_XR_YL_YR_ZL_ZR"] == pytest.approx([.5] * 6)


def test_deterministic_interleaved_state_occupies_correct_vertex():
    p = np.zeros((2, 64))
    p[:, 2] = 1.0
    result = summarize_q6_posterior(p)
    assert result["states_with_soft_mass_gt_1e-3"] == 1
    assert result["states_ever_argmax"] == 1
    assert result["mean_state_mass"][2] == 1.0
    assert result["bit_one_marginals_interleaved_XL_XR_YL_YR_ZL_ZR"] == [0.0, 1.0, 0.0, 0.0, 0.0, 0.0]\n    assert result["bit_one_marginals_channel_major_XL_YL_ZL_XR_YR_ZR"] == [0.0, 0.0, 0.0, 1.0, 0.0, 0.0]


def test_rejects_non_normalized_posterior():
    with pytest.raises(ValueError):
        summarize_q6_posterior(np.ones((1, 64)))

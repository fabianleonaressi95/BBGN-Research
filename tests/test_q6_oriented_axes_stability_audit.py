import json
from pathlib import Path

from scripts.audits.q6_oriented_axes_stability_audit import audit


def test_exact_candidate_axis_partition_and_stability():
    result = audit()
    stored = json.loads(
        Path("certificates/q6_oriented_axes_stability_audit.json").read_text()
    )
    assert stored == result
    assert result["q6_state_count"] == 64
    assert result["established_fano_sector_sizes"] == [1, 7, 7, 49]
    assert result["candidate_partition_sizes"] == [3, 1, 60]
    assert result["singer_axis_image"] == [[2, 2], [3, 3], [4, 4]]
    assert result["singer_preserves_candidate_axis_set"] is False
    assert result["singer_preserves_candidate_residual_set"] is False
    assert result["channel_swap_preserves_candidate_partition"] is True

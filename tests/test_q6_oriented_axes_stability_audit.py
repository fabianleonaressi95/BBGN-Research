import json
from pathlib import Path

from scripts.audits.q6_oriented_axes_stability_audit import audit


def test_exact_candidate_axis_partition_and_stabilizer():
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
    assert result["gl32_order"] == 168
    assert result["diagonal_gl32_axis_stabilizer_order"] == 6
    assert result["independent_gl32_pair_axis_stabilizer_order"] == 6
    assert result["including_channel_swap_stabilizer_order"] == 12
    assert result["singer_intersection_with_axis_stabilizer_order"] == 1
    assert result["channel_swap_preserves_candidate_partition"] is True

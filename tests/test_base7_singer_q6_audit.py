import json
from pathlib import Path

from scripts.audits.base7_singer_q6_audit import audit


def test_exact_base7_singer_fano_q6_audit():
    result = audit()
    certificate = json.loads(Path("certificates/base7_singer_q6_audit.json").read_text())
    assert certificate == result
    assert result["singer_order"] == 7\n    assert result["q6_diagonal_singer_order"] == 7
    assert result["abs_det_incidence"] == 24
    assert result["base7_shell_counts_n0_to_n5"] == [6, 42, 294, 2058, 14406, 100842]
    assert result["block_swap_commutes"] is True
    assert result["standard_q6_graph_automorphism"] is False
    assert result["counterexample"]["input_weight"] == 1
    assert result["counterexample"]["image_weight"] == 2

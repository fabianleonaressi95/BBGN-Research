"""Exact unit tests for the 1720x1720 Q6 A_left / A_right endpoint audit."""
from fractions import Fraction as F
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

import matrix_1720_exact_audit as m1720  # noqa: E402


def test_a_left_exact_structure_and_crr6():
    res = m1720.audit_one("A_left", m1720.EPS[0], m1720.MU[0])
    assert res["dimension"] == 1720
    assert res["nnz_full"] == 35800
    assert res["exactly_symmetric_over_Q"] is True
    assert res["diagonal_pos_neg_zero"] == [1720, 0, 0]
    assert res["connected_components_desc"] == [1128, 592]
    assert res["max_denominator"] == 4000000000
    assert res["crr6_freudenthal_edge_set_closed_under_zL_flip"] is False
    # Verify denominator LCM divides 4_000_000_000
    for d in res["denominator_histogram"]:
        assert 4000000000 % int(d) == 0


def test_a_right_exact_structure():
    res = m1720.audit_one("A_right", m1720.EPS[1], m1720.MU[1])
    assert res["dimension"] == 1720
    assert res["nnz_full"] == 35800
    assert res["exactly_symmetric_over_Q"] is True
    assert res["connected_components_desc"] == [1128, 592]
    assert res["max_denominator"] == 200000000000


if __name__ == "__main__":
    test_a_left_exact_structure_and_crr6()
    test_a_right_exact_structure()
    print("PASS: test_matrix_1720_exact_audit")

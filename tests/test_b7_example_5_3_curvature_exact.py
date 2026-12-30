"""Exact regression for the 21 curvature values in Guadagnuolo et al., Example 5.3."""
from scripts.audits.b7_intrinsic_sheaf_exact_verify import (
    build_b7_geometry,
    parallel_edges_and_ricci_check,
)

Q_EX53 = {
    "A": 3, "B": 3,
    "v0": 1, "v1": 6, "v2": 11, "v3": 8,
    "v4": 11, "v5": 6, "v6": 1,
}

# Canonical edge order: e0..e6, a0..a6, b0..b6.
EXPECTED = {
    "e0": 38, "e1": 116, "e2": 34, "e3": 34,
    "e4": 116, "e5": 38, "e6": 8,
    "a0": 2, "a1": 2, "a2": 12, "a3": 194,
    "a4": 12, "a5": 2, "a6": 2,
    "b0": 2, "b1": 2, "b2": 12, "b3": 194,
    "b4": 12, "b5": 2, "b6": 2,
}


def test_example_5_3_all_21_curvatures_exactly_match_source_table():
    geometry = build_b7_geometry()
    rows = parallel_edges_and_ricci_check(geometry, Q_EX53)
    actual = {row["edge"]: row["ricci_candidate_value"] for row in rows}
    assert actual == EXPECTED
    assert len(rows) == 21
    assert all(value > 0 for value in actual.values())


def test_parallel_edge_sum_uses_opposite_endpoints():
    geometry = build_b7_geometry()
    rows = parallel_edges_and_ricci_check(geometry, Q_EX53)
    spoke = next(row for row in rows if row["edge"] == "a0")
    assert spoke["ricci_candidate_value"] == 2
    assert spoke["parallel_edges_opposite_endpoints"] == [
        {"edge": "a2", "x": "v0", "y": "v2"},
        {"edge": "a3", "x": "v0", "y": "v3"},
        {"edge": "a4", "x": "v0", "y": "v4"},
        {"edge": "a5", "x": "v0", "y": "v5"},
        {"edge": "b0", "x": "A", "y": "B"},
    ]

from certificates.geom_bb_13_quaternionic_maxwell_majorana_audit import audit


def test_geom_bb_13_exact_algebra():
    result = audit()
    assert result["status"] == "PASS"
    assert result["exact"] is True
    assert all(value == "PASS" for value in result["checks"].values())

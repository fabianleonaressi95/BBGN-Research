from scripts.audits.q6_radial_transverse import (
    ALL_STATES,
    RADIAL_STATES,
    TRANSVERSE_STATES,
    antipodal,
    gl2_f2_matrices,
    verify,
)


def test_q6_radial_transverse_partition_and_symmetry():
    verify()
    assert len(ALL_STATES) == 64
    assert len(RADIAL_STATES) == 4
    assert len(TRANSVERSE_STATES) == 60
    assert len(gl2_f2_matrices()) == 6


def test_antipodal_map_exchanges_radial_sector_with_transverse_states():
    assert all(antipodal(state) in TRANSVERSE_STATES for state in RADIAL_STATES)

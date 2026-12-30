from scripts.audits.q6_radial_walsh_blocks import (
    make_generic_symmetric_matrix,
    make_radial_invariant_symmetric_matrix,
    verify_radial_walsh_theorem,
    walsh_congruence,
    character_block_labels,\n    commutes_with_radial_generators,
)


def test_radial_translation_invariant_operator_splits_into_four_walsh_blocks():
    verify_radial_walsh_theorem()
    matrix = make_radial_invariant_symmetric_matrix()
    transformed, columns = walsh_congruence(matrix)
    labels = character_block_labels(columns)
    assert len(set(labels)) == 4
    assert all(
        transformed[i][j] == 0
        for i in range(64)
        for j in range(64)
        if labels[i] != labels[j]
    )


def test_generic_symmetric_operator_does_not_automatically_split():
    matrix = make_generic_symmetric_matrix()
    transformed, columns = walsh_congruence(matrix)
    labels = character_block_labels(columns)
    assert any(
        transformed[i][j] != 0
        for i in range(64)
        for j in range(64)
        if labels[i] != labels[j]
    )

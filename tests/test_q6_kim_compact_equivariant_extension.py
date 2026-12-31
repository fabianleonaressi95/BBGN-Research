from scripts.audits.q6_kim_compact_equivariant_extension import audit


def test_compact_gl3_equivariant_extension():
    result = audit()
    assert result["code_parameters"] == "[14,5,6]_2"
    assert result["GL3_2_invariant"] is True
    assert result["contains_full_doubled_Hamming_core"] is True
    assert result["diagonal_intersection_size"] == 16
    assert result["group_difference_span_dimension"] == 9
    assert result["codeword_count"] == 32
    assert result["nonzero_weight_distribution"] == {
        "6": 7, "7": 16, "8": 7, "14": 1
    }
    assert len(result["parity_check_matrix_9x14"]) == 9
    assert len(result["generator_matrix_5x14"]) == 5
    assert len(result["geometric_generator_matrix_5x14"]) == 5
    assert "(0,1^7)" in result["structural_description"]
    assert result["geometric_generator_matrix_5x14"][-1] == "00000001111111"

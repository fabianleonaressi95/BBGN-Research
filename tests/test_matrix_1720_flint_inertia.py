"""Small exact tests for the FLINT sparse inertia backend."""
from scripts.audits.matrix_1720_flint_inertia import exact_sparse_ldlt_inertia


def triples(matrix):
    return [(i, j, matrix[i][j])
            for i in range(len(matrix))
            for j in range(len(matrix))
            if matrix[i][j]]


def test_diagonal_indefinite_and_singular_matrix():
    matrix = [[2, 0, 0], [0, -3, 0], [0, 0, 0]]
    result = exact_sparse_ldlt_inertia(3, triples(matrix))
    assert result["status"] == "EXACT_CERTIFICATE"
    assert (result["positive"], result["negative"], result["zero"]) == (1, 1, 1)
    assert result["factorization_identity_verified_exactly"] is True


def test_zero_diagonal_requires_nonsingular_two_by_two_pivot():
    matrix = [[0, 2], [2, 0]]
    result = exact_sparse_ldlt_inertia(2, triples(matrix))
    assert (result["positive"], result["negative"], result["zero"]) == (1, 1, 0)
    assert result["pivot_block_sizes"] == [2]
    assert result["factorization_identity_verified_exactly"] is True


def test_symmetric_congruence_preserves_inertia():
    # P^T diag(2,-1,1) P with unimodular P.
    matrix = [[-1, 0, 3], [0, 2, 4], [3, 4, 0]]
    result = exact_sparse_ldlt_inertia(3, triples(matrix))
    assert (result["positive"], result["negative"], result["zero"]) == (2, 1, 0)
    assert result["factorization_identity_verified_exactly"] is True


def test_bounded_preflight_never_claims_an_inertia():
    matrix = [[4, 1, 0], [1, 3, 1], [0, 1, 2]]
    result = exact_sparse_ldlt_inertia(3, triples(matrix), max_pivots=1,
                                       verify_reconstruction=False)
    assert result["status"] == "PREFLIGHT_ONLY"
    assert result["inertia"] is None


def test_positive_denominator_clearing_and_component_split():
    from fractions import Fraction
    from scripts.audits.matrix_1720_flint_inertia import integer_component_entries

    matrix = {
        (0, 0): Fraction(1, 2),
        (1, 1): Fraction(-3, 4),
        (2, 2): Fraction(5, 1),
    }
    scale, components = integer_component_entries(matrix, 3)
    assert scale == 4
    assert [component["dimension"] for component in components] == [1, 1, 1]
    values = sorted(entry[2] for component in components for entry in component["entries"])
    assert values == [-3, 2, 20]

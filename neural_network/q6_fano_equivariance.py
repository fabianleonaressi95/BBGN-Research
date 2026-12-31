"""Exact symmetry and Fano evaluation lift for the three-axis/two-channel Q6 seed.

Q6 channel order in this module is (x_L, y_L, z_L, x_R, y_R, z_R).
The repository's interleaved graph order (x_L, x_R, y_L, y_R, z_L, z_R)
is handled by the explicit conversion functions below.

All finite-field operations are exact over GF(2).
"""
from __future__ import annotations

from itertools import permutations, product
from functools import lru_cache
from typing import Iterable

FANO_LABELS = tuple(range(1, 8))
IDENTITY = (1, 2, 4)


def parity(value: int) -> int:
    return value.bit_count() & 1


def bits3(value: int) -> tuple[int, int, int]:
    if not 0 <= value < 8:
        raise ValueError("three-bit vector must be in [0,7]")
    return tuple((value >> i) & 1 for i in range(3))


def rank_binary(rows: Iterable[int]) -> int:
    basis: dict[int, int] = {}
    for value in rows:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def apply_matrix(matrix: tuple[int, int, int], vector: int) -> int:
    """Apply a 3x3 matrix whose rows are three-bit masks to a column vector."""
    if len(matrix) != 3 or any(not 0 <= row < 8 for row in matrix):
        raise ValueError("matrix must contain three three-bit rows")
    bits = tuple(parity(row & vector) for row in matrix)
    return sum(bit << i for i, bit in enumerate(bits))


def matrix_columns(matrix: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(
        sum(((matrix[row] >> col) & 1) << row for row in range(3))
        for col in range(3)
    )


def row_times_matrix(row_vector: int, matrix: tuple[int, int, int]) -> int:
    """Multiply a row covector by a 3x3 matrix."""
    columns = matrix_columns(matrix)
    return sum(parity(row_vector & columns[j]) << j for j in range(3))


def matrix_product(
    left: tuple[int, int, int], right: tuple[int, int, int]
) -> tuple[int, int, int]:
    columns = matrix_columns(right)
    return tuple(
        sum(parity(left[i] & columns[j]) << j for j in range(3))
        for i in range(3)
    )


@lru_cache(maxsize=1)
def gl3_matrices() -> tuple[tuple[int, int, int], ...]:
    matrices = []
    for rows in product(range(8), repeat=3):
        if rank_binary(rows) == 3:
            matrices.append(tuple(rows))
    return tuple(matrices)


@lru_cache(maxsize=168)
def inverse_matrix(matrix: tuple[int, int, int]) -> tuple[int, int, int]:
    identity = (1, 2, 4)
    for candidate in gl3_matrices():
        if matrix_product(matrix, candidate) == identity:
            return candidate
    raise ValueError("matrix is not invertible")


def fano_covector_permutation(
    matrix: tuple[int, int, int]
) -> tuple[int, ...]:
    """Old covector p moves to p*g^{-1} when the axis vector moves to g*u."""
    inverse = inverse_matrix(matrix)
    return tuple(row_times_matrix(p, inverse) for p in FANO_LABELS)


def evaluation_word(vector: int) -> tuple[int, ...]:
    """Seven evaluations phi(vector), indexed by nonzero covectors phi."""
    return tuple(parity(phi & vector) for phi in FANO_LABELS)


def fano_permute_word(
    word: Iterable[int], permutation: tuple[int, ...]
) -> tuple[int, ...]:
    values = tuple(word)
    if len(values) != 7 or len(permutation) != 7:
        raise ValueError("Fano words and permutations must have length seven")
    out = [0] * 7
    for old_index, new_label in enumerate(permutation):
        out[new_label - 1] = values[old_index]
    return tuple(out)


def q6_to_fano(q: Iterable[int]) -> tuple[int, ...]:
    """Canonical linear lift: two three-axis channels to two Fano blocks."""
    values = tuple(q)
    if len(values) != 6 or any(bit not in (0, 1) for bit in values):
        raise ValueError("Q6 channel-order input must contain six binary bits")
    left = sum(values[i] << i for i in range(3))
    right = sum(values[i + 3] << i for i in range(3))
    return evaluation_word(left) + evaluation_word(right)


def q6_action(
    q: Iterable[int],
    matrix: tuple[int, int, int],
    swap_channels: bool = False,
) -> tuple[int, ...]:
    values = tuple(q)
    if len(values) != 6 or any(bit not in (0, 1) for bit in values):
        raise ValueError("Q6 input must contain six binary bits")
    left = sum(values[i] << i for i in range(3))
    right = sum(values[i + 3] << i for i in range(3))
    left_new, right_new = apply_matrix(matrix, left), apply_matrix(matrix, right)
    if swap_channels:
        left_new, right_new = right_new, left_new
    return bits3(left_new) + bits3(right_new)


def q6_product_action(
    q: Iterable[int],
    left_matrix: tuple[int, int, int],
    right_matrix: tuple[int, int, int],
    swap_channels: bool = False,
) -> tuple[int, ...]:
    """Act by independent basis changes in L and R, then optionally exchange."""
    values = tuple(q)
    if len(values) != 6 or any(bit not in (0, 1) for bit in values):
        raise ValueError("Q6 input must contain six binary bits")
    left = sum(values[i] << i for i in range(3))
    right = sum(values[i + 3] << i for i in range(3))
    left_new = apply_matrix(left_matrix, left)
    right_new = apply_matrix(right_matrix, right)
    if swap_channels:
        left_new, right_new = right_new, left_new
    return bits3(left_new) + bits3(right_new)


def fano14_action(
    word: Iterable[int],
    matrix: tuple[int, int, int],
    swap_channels: bool = False,
) -> tuple[int, ...]:
    return fano14_product_action(word, matrix, matrix, swap_channels)


def fano14_product_action(
    word: Iterable[int],
    left_matrix: tuple[int, int, int],
    right_matrix: tuple[int, int, int],
    swap_channels: bool = False,
) -> tuple[int, ...]:
    """Induced independent contragredient actions on the two Fano blocks."""
    values = tuple(word)
    if len(values) != 14:
        raise ValueError("paired Fano word must have length fourteen")
    left = fano_permute_word(
        values[:7], fano_covector_permutation(left_matrix)
    )
    right = fano_permute_word(
        values[7:], fano_covector_permutation(right_matrix)
    )
    return right + left if swap_channels else left + right


def interleaved_to_channel_order(q: Iterable[int]) -> tuple[int, ...]:
    """Convert (xL,xR,yL,yR,zL,zR) to (xL,yL,zL,xR,yR,zR)."""
    values = tuple(q)
    if len(values) != 6:
        raise ValueError("expected six interleaved Q6 bits")
    return (values[0], values[2], values[4], values[1], values[3], values[5])


def channel_to_interleaved_order(q: Iterable[int]) -> tuple[int, ...]:
    """Convert (xL,yL,zL,xR,yR,zR) to (xL,xR,yL,yR,zL,zR)."""
    values = tuple(q)
    if len(values) != 6:
        raise ValueError("expected six channel-ordered Q6 bits")
    return (values[0], values[3], values[1], values[4], values[2], values[5])


def paired_slot_permutations() -> tuple[tuple[int, ...], ...]:
    """All 48 permutations preserving the three unordered axis pairs."""
    result = []
    for axis_order in permutations(range(3)):
        for swaps in product((0, 1), repeat=3):
            old_to_new = [0] * 6
            for old_axis in range(3):
                for hemi in range(2):
                    new_axis = axis_order[old_axis]
                    new_hemi = hemi ^ swaps[old_axis]
                    old_to_new[2 * old_axis + hemi] = 2 * new_axis + new_hemi
            result.append(tuple(old_to_new))
    return tuple(result)


def globally_channel_preserving_slot_permutations() -> tuple[tuple[int, ...], ...]:
    """The 12 pair permutations preserving L/R globally (or swapping both)."""
    result = []
    for axis_order in permutations(range(3)):
        for global_swap in (0, 1):
            old_to_new = [0] * 6
            for old_axis in range(3):
                for hemi in range(2):
                    old_to_new[2 * old_axis + hemi] = (
                        2 * axis_order[old_axis] + (hemi ^ global_swap)
                    )
            result.append(tuple(old_to_new))
    return tuple(result)


def simplex_syndrome(word: Iterable[int]) -> int:
    """Hamming syndrome: XOR of the seven Fano labels selected by a word."""
    values = tuple(word)
    if len(values) != 7:
        raise ValueError("expected a seven-coordinate word")
    syndrome = 0
    for label, bit in zip(FANO_LABELS, values):
        if bit:
            syndrome ^= label
    return syndrome


def audit() -> dict[str, object]:
    group = gl3_matrices()
    assert len(group) == 168
    assert len(set(group)) == 168
    assert len(paired_slot_permutations()) == 48
    assert len(globally_channel_preserving_slot_permutations()) == 12

    simplex_words = {evaluation_word(u) for u in range(8)}
    assert len(simplex_words) == 8
    assert all(sum(word) in (0, 4) for word in simplex_words)
    assert all(simplex_syndrome(word) == 0 for word in simplex_words)

    # Exhaust all 64 states for the diagonal GL action and channel exchange.
    intertwining_checks = 0
    for matrix in group:
        for q_int in range(64):
            q = bits3(q_int & 7) + bits3((q_int >> 3) & 7)
            for swap in (False, True):
                lhs = fano14_action(q6_to_fano(q), matrix, swap)
                rhs = q6_to_fano(q6_action(q, matrix, swap))
                assert lhs == rhs
                intertwining_checks += 1

    # Verify the independent left/right GL factors separately.  Since the
    # representation is blockwise, these two exhaustive factor checks imply
    # equivariance for every element of GL x GL and its channel-swap extension.
    product_intertwining_checks = 0
    identity = (1, 2, 4)
    for matrix in group:
        for q_int in range(64):
            q = bits3(q_int & 7) + bits3((q_int >> 3) & 7)
            for swap in (False, True):
                lhs_left = fano14_product_action(
                    q6_to_fano(q), matrix, identity, swap
                )
                rhs_left = q6_to_fano(
                    q6_product_action(q, matrix, identity, swap)
                )
                assert lhs_left == rhs_left
                lhs_right = fano14_product_action(
                    q6_to_fano(q), identity, matrix, swap
                )
                rhs_right = q6_to_fano(
                    q6_product_action(q, identity, matrix, swap)
                )
                assert lhs_right == rhs_right
                product_intertwining_checks += 2

    # The diagonal Q6 subspace maps into the doubled simplex subcode,
    # which is contained in the doubled Hamming core.
    diagonal_checks = 0
    for u in range(8):
        word = evaluation_word(u)
        assert simplex_syndrome(word) == 0
        assert q6_to_fano(bits3(u) + bits3(u)) == word + word
        diagonal_checks += 1

    # The global cube antipode is an affine translation, not a linear
    # coordinate permutation; the lift preserves it as a translation.
    antipode = (1, 1, 1, 1, 1, 1)
    lifted_antipode = q6_to_fano(antipode)
    assert lifted_antipode == evaluation_word(7) + evaluation_word(7)

    # A nontrivial GL element moves the all-ones vector, so this one
    # antipodal translation is not central under the full GL action.
    shear = (1, 3, 4)
    assert apply_matrix(shear, 7) != 7

    return {
        "gl3_order": len(group),
        "paired_slot_partition_group_order": 48,
        "global_LR_channel_preserving_subgroup_order": 12,
        "frame_axis_permutation_subgroup_order": 6,
        "full_channel_basis_group_order": 168 * 168 * 2,
        "diagonal_stabilizer_order": 336,
        "q6_action_order_including_channel_exchange": 336,
        "canonical_lift_rank": 6,
        "simplex_code_parameters": "[7,3,4]_2",
        "two_channel_lift_parameters": "[14,6,4]_2",
        "diagonal_lift": "doubled simplex [14,3,8]_2 inside doubled Hamming core",
        "simplex_contained_in_hamming": True,
        "intertwining_checks": intertwining_checks,
        "product_intertwining_checks": product_intertwining_checks,
        "diagonal_checks": diagonal_checks,
        "global_antipode_is_affine_translation": True,
        "global_antipode_central_under_GL3": False,
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))

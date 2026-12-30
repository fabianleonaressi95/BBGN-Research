"""Exact finite checks for the CRR-6 radial/transverse split.

Bit order: (l_X,l_Y,l_Z | r_X,r_Y,r_Z).
Only the finite Q6 coordinate construction is certified here.
"""
from itertools import product

ZERO = (0, 0)
RADIAL_STATES = {
    (lx, ly, 0, rx, ry, 0)
    for lx, ly, rx, ry in product((0,), repeat=4)
}
# Explicitly enumerate radial coordinates z_L,z_R.
RADIAL_STATES = {
    (0, 0, zl, 0, 0, zr)
    for zl, zr in product((0, 1), repeat=2)
}
ALL_STATES = set(product((0, 1), repeat=6))
TRANSVERSE_STATES = ALL_STATES - RADIAL_STATES


def gl2_f2_matrices():
    """Return all invertible 2x2 matrices over F_2 as four-tuples."""
    matrices = []
    for a, b, c, d in product((0, 1), repeat=4):
        det = (a * d - b * c) % 2
        if det == 1:
            matrices.append((a, b, c, d))
    return tuple(matrices)


def apply_gl2(matrix, pair):
    a, b, c, d = matrix
    x, y = pair
    return ((a * x + b * y) % 2, (c * x + d * y) % 2)


def apply_channelwise_transverse_action(state, left_matrix, right_matrix):
    lx, ly, lz, rx, ry, rz = state
    nlx, nly = apply_gl2(left_matrix, (lx, ly))
    nrx, nry = apply_gl2(right_matrix, (rx, ry))
    return (nlx, nly, lz, nrx, nry, rz)


def antipodal(state):
    return tuple(bit ^ 1 for bit in state)


def verify():
    assert len(ALL_STATES) == 64
    assert len(RADIAL_STATES) == 4
    assert len(TRANSVERSE_STATES) == 60
    assert RADIAL_STATES.isdisjoint(TRANSVERSE_STATES)
    assert RADIAL_STATES | TRANSVERSE_STATES == ALL_STATES

    matrices = gl2_f2_matrices()
    assert len(matrices) == 6

    for state in ALL_STATES:
        for left in matrices:
            for right in matrices:
                image = apply_channelwise_transverse_action(
                    state, left, right
                )
                assert image in ALL_STATES
                assert (image in RADIAL_STATES) == (state in RADIAL_STATES)

    # J maps every radial state to a state with XY=(1,1) in both channels.
    for state in RADIAL_STATES:
        image = antipodal(state)
        assert image not in RADIAL_STATES
        assert image in TRANSVERSE_STATES
        assert image[:2] == (1, 1)
        assert image[3:5] == (1, 1)


if __name__ == "__main__":
    verify()
    print("CRR-6 finite checks: PASS (64 states; |R|=4; |T|=60; |GL(2,2)|=6)")

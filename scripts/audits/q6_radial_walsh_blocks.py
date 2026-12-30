"""Exact Walsh block decomposition for the radial Z=(F_2)^2 action on Q6.

The script uses integer arithmetic and the unnormalised Walsh basis.
For a 64x64 matrix M, the congruence Q.T @ M @ Q is block diagonal
between character sectors iff M commutes with both radial translations.
"""
from itertools import product

W = tuple(product((0, 1), repeat=4))
Z = tuple(product((0, 1), repeat=2))
STATES = tuple((w, z) for w in W for z in Z)
ETAS = Z


def dot2(x, y):
    return sum(a * b for a, b in zip(x, y)) % 2


def character(eta, z):
    return -1 if dot2(eta, z) else 1


def radial_translation_matrix(matrix, shift):
    """Return P_shift M P_shift.T, i.e. translate both row/column states."""
    index = {state: i for i, state in enumerate(STATES)}
    n = len(STATES)
    out = [[0] * n for _ in range(n)]
    for i, (w, z) in enumerate(STATES):
        ii = index[(w, tuple(a ^ b for a, b in zip(z, shift)))]
        for j, (wp, zp) in enumerate(STATES):
            jj = index[(wp, tuple(a ^ b for a, b in zip(zp, shift)))]
            out[ii][jj] = matrix[i][j]
    return out


def make_radial_invariant_symmetric_matrix():
    """Deterministic integer example invariant under simultaneous Z shifts."""
    n = len(STATES)
    out = [[0] * n for _ in range(n)]
    for i, (w, z) in enumerate(STATES):
        for j, (wp, zp) in enumerate(STATES):
            dw = tuple(a ^ b for a, b in zip(w, wp))
            dz = tuple(a ^ b for a, b in zip(z, zp))
            value = 2 + sum((k + 1) * bit for k, bit in enumerate(dw))
            value += 7 * sum(dz)
            value += 3 * sum(a * b for a, b in zip(w, wp))
            out[i][j] = value
    return out


def make_generic_symmetric_matrix():
    n = len(STATES)
    return [[(i + 1) * (j + 1) + (i == j) for j in range(n)] for i in range(n)]


def walsh_congruence(matrix):
    """Compute Q.T M Q, with Q columns indexed by (w,eta), entries +/-1."""
    n = len(STATES)
    assert len(matrix) == n and all(len(row) == n for row in matrix)
    columns = tuple((w, eta) for w in W for eta in ETAS)
    # Q[state_index][column_index]
    q = [[0] * n for _ in range(n)]
    state_index = {state: i for i, state in enumerate(STATES)}
    for col, (w, eta) in enumerate(columns):
        for z in Z:
            q[state_index[(w, z)]][col] = character(eta, z)
    # First compute M Q, then Q.T (M Q), using integer arithmetic only.
    mq = [[sum(matrix[i][k] * q[k][j] for k in range(n))
           for j in range(n)] for i in range(n)]
    transformed = [[sum(q[k][i] * mq[k][j] for k in range(n))
                    for j in range(n)] for i in range(n)]
    return transformed, columns



def commutes_with_radial_generators(matrix):
    """Check exact simultaneous-translation invariance for two generators."""
    index = {state: i for i, state in enumerate(STATES)}
    for shift in ((1, 0), (0, 1)):
        for i, (w, z) in enumerate(STATES):
            shifted_z = tuple(a ^ b for a, b in zip(z, shift))
            ii = index[(w, shifted_z)]
            for j, (wp, zp) in enumerate(STATES):
                shifted_zp = tuple(a ^ b for a, b in zip(zp, shift))
                jj = index[(wp, shifted_zp)]
                if matrix[ii][jj] != matrix[i][j]:
                    return False
    return True


def character_block_labels(columns):
    return [eta for _, eta in columns]


def verify_radial_walsh_theorem():
    matrix = make_radial_invariant_symmetric_matrix()
    assert all(matrix[i][j] == matrix[j][i]
               for i in range(64) for j in range(64))
    transformed, columns = walsh_congruence(matrix)
    labels = character_block_labels(columns)
    for i in range(64):
        for j in range(64):
            if labels[i] != labels[j]:
                assert transformed[i][j] == 0

    # Q.T Q = 4 I: the normalised Q/2 is orthogonal.
    for i in range(64):
        for j in range(64):
            value = sum(
                character(eta, z) * character(etap, z)
                for w, eta in (columns[i],)
                for wp, etap in (columns[j],)
                for z in Z
                if w == wp
            )
            assert value == (4 if i == j else 0)

    generic = make_generic_symmetric_matrix()
    generic_transformed, generic_columns = walsh_congruence(generic)
    generic_labels = character_block_labels(generic_columns)
    assert any(
        generic_transformed[i][j] != 0
        for i in range(64) for j in range(64)
        if generic_labels[i] != generic_labels[j]
    )


if __name__ == "__main__":
    verify_radial_walsh_theorem()
    print("CRR-6 Walsh checks: PASS (64x64 exact integer congruence; four 16x16 sectors)")

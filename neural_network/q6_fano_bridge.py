"""Exact adapter between the legacy interleaved Q6 NN encoding and V ⊕ V*.

Legacy neural_network.q6_geometry order:
    (x_L, x_R, y_L, y_R, z_L, z_R)
Fano/channel-major order:
    (l_X, l_Y, l_Z | r_X, r_Y, r_Z)

The adapter is a coordinate permutation, hence an exact Hamming isometry.
It makes the vector/covector pairing explicit without changing the existing
Q6 neural-network data convention.
"""
from __future__ import annotations

from itertools import permutations

N_STATES = 64
MASK = 0b111
SINGER_MATRIX = (0b100, 0b101, 0b010)


def bits_of(state: int) -> tuple[int, int, int, int, int, int]:
    if not 0 <= state < N_STATES:
        raise ValueError("Q6 state must be in [0,63]")
    return tuple((state >> i) & 1 for i in range(6))


def state_of(bits) -> int:
    b = tuple(bits)
    if len(b) != 6 or any(x not in (0, 1) for x in b):
        raise ValueError("expected six binary coordinates")
    return sum(int(x) << i for i, x in enumerate(b))


def antipode(state: int) -> int:
    if not 0 <= state < N_STATES:
        raise ValueError("Q6 state must be in [0,63]")
    return state ^ 0b111111


def exchange_hemispheres(state: int) -> int:
    b = bits_of(state)
    return state_of((b[1], b[0], b[3], b[2], b[5], b[4]))


def _pack(v: int, phi: int) -> int:
    return v | (phi << 3)


def split_channel_major(state: int) -> tuple[int, int]:
    if not 0 <= state < N_STATES:
        raise ValueError("Q6 state must be in [0,63]")
    return state & MASK, (state >> 3) & MASK


def interleaved_to_channel_major(state: int) -> int:
    """Map (xL,xR,yL,yR,zL,zR) to (xL,yL,zL | xR,yR,zR)."""
    b = bits_of(state)
    v = b[0] | (b[2] << 1) | (b[4] << 2)
    phi = b[1] | (b[3] << 1) | (b[5] << 2)
    return _pack(v, phi)


def channel_major_to_interleaved(state: int) -> int:
    """Inverse coordinate permutation."""
    v, phi = split_channel_major(state)
    return state_of((
        v & 1, phi & 1,
        (v >> 1) & 1, (phi >> 1) & 1,
        (v >> 2) & 1, (phi >> 2) & 1,
    ))


def hamming(x: int, y: int) -> int:
    return (x ^ y).bit_count()


def pairing(v: int, phi: int) -> int:
    """Canonical F2 pairing phi(v), with v and phi represented as 3-bit words."""
    return (v & phi).bit_count() & 1


def fano_sector(state: int) -> str:
    """Return zero / point-only / covector-only / incident / nonincident."""
    v, phi = split_channel_major(state)
    if v == 0 and phi == 0:
        return "zero"
    if v != 0 and phi == 0:
        return "point_only"
    if v == 0 and phi != 0:
        return "covector_only"
    return "incident_flag" if pairing(v, phi) == 0 else "nonincident_pair"


def fano_incidence_matrix() -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(pairing(v, phi) == 0) for phi in range(1, 8))
                 for v in range(1, 8))


def _mat_vec(A: tuple[int, int, int], x: int) -> int:
    return sum(((row & x).bit_count() & 1) << i
               for i, row in enumerate(A))


def _mat_mul(A, B):
    cols = [sum(((B[r] >> c) & 1) << r for r in range(3))
            for c in range(3)]
    return tuple(sum(((row & cols[c]).bit_count() & 1) << c
                     for c in range(3)) for row in A)


def _transpose(A):
    return tuple(sum(((A[r] >> c) & 1) << r for r in range(3))
                 for c in range(3))


def _inverse(A):
    I = (1, 2, 4)
    for a in range(8):
        for b in range(8):
            for c in range(8):
                X = (a, b, c)
                if _mat_mul(A, X) == I and _mat_mul(X, A) == I:
                    return X
    raise AssertionError("singular matrix")


def singer_action(state: int) -> int:
    """Contragredient Singer action (v,phi) -> (Sv,S^{-T}phi)."""
    v, phi = split_channel_major(state)
    dual = _transpose(_inverse(SINGER_MATRIX))
    return _pack(_mat_vec(SINGER_MATRIX, v), _mat_vec(dual, phi))


def _determinant_integer(M) -> int:
    total = 0
    for p in permutations(range(len(M))):
        inversions = sum(p[i] > p[j] for i in range(len(p))
                         for j in range(i + 1, len(p)))
        term = 1
        for i, j in enumerate(p):
            term *= M[i][j]
        total += (-1 if inversions & 1 else 1) * term
    return total


def audit() -> dict[str, object]:
    # The encoding bridge is a bijection and a Hamming isometry.
    assert all(channel_major_to_interleaved(interleaved_to_channel_major(s)) == s
               for s in range(N_STATES))
    cube_edges = [(x, y) for x in range(N_STATES) for y in range(x + 1, N_STATES)
                  if hamming(x, y) == 1]
    assert len(cube_edges) == 192
    assert all(hamming(interleaved_to_channel_major(x),
                       interleaved_to_channel_major(y)) == 1
               for x, y in cube_edges)

    # Existing binocular exchange and antipode agree after coordinate conversion.
    for s in range(N_STATES):
        q = interleaved_to_channel_major(s)
        assert interleaved_to_channel_major(exchange_hemispheres(s)) == (
            ((q >> 3) & MASK) | ((q & MASK) << 3)
        )
        assert interleaved_to_channel_major(antipode(s)) == (
            interleaved_to_channel_major(s) ^ 0b111111
        )

    sectors = {name: 0 for name in
               ("zero", "point_only", "covector_only", "incident_flag", "nonincident_pair")}
    for s in range(N_STATES):
        sectors[fano_sector(s)] += 1
    assert sectors == {
        "zero": 1, "point_only": 7, "covector_only": 7,
        "incident_flag": 21, "nonincident_pair": 28,
    }

    N = fano_incidence_matrix()
    assert all(sum(row) == 3 for row in N)
    assert all(sum(N[i][j] for i in range(7)) == 3 for j in range(7))
    gram = tuple(tuple(sum(N[i][k] * N[j][k] for k in range(7))
                       for j in range(7)) for i in range(7))
    assert all(gram[i][j] == (3 if i == j else 1)
               for i in range(7) for j in range(7))
    assert abs(_determinant_integer(N)) == 24

    # Singer preserves the pairing but not the standard cube metric.
    assert all(pairing(split_channel_major(singer_action(_pack(v, phi)))[0],
                       split_channel_major(singer_action(_pack(v, phi)))[1])
               == pairing(v, phi)
               for v in range(8) for phi in range(8))
    assert hamming(singer_action(0), singer_action(0b000100)) == 2

    return {
        "states": 64,
        "cube_edges": 192,
        "encoding_bridge": "BIJECTIVE_HAMMING_ISOMETRY",
        "fano_sector_counts": sectors,
        "fano_incidence_degrees": (3, 3),
        "NNt": "2I+J",
        "abs_det_N": 24,
        "singer_pairing": "PRESERVED",
        "singer_hamming_metric": "NOT_PRESERVED",
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    print(audit())

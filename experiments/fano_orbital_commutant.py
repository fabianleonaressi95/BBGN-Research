"""Exact orbital commutant for diagonal GL(3,2) on C^7 tensor C^7."""
from itertools import product


POINTS = tuple(range(1, 8))
PAIRS = tuple(product(POINTS, repeat=2))


def parity(x):
    return x.bit_count() & 1


def apply_matrix(rows, x):
    return sum(parity(rows[i] & x) << i for i in range(3))


def gl32():
    group = []
    for rows in product(range(8), repeat=3):
        image = tuple(apply_matrix(rows, x) for x in POINTS)
        if len(set(image)) == 7:
            group.append(rows)
    return tuple(group)


def act_quad(g, quad):
    return tuple(apply_matrix(g, x) for x in quad)


def orbital_partition():
    group = gl32()
    unseen = set(product(POINTS, repeat=4))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {act_quad(g, seed) for g in group}
        assert orbit <= unseen
        unseen.difference_update(orbit)
        orbits.append(frozenset(orbit))
    return group, tuple(orbits)


def orbital_matrices(orbits):
    # Each orbital is a sparse 49x49 zero-one matrix, represented by
    # its support in row/column index coordinates.
    pair_index = {p: i for i, p in enumerate(PAIRS)}
    matrices = []
    for orbit in orbits:
        support = frozenset((pair_index[(x, y)], pair_index[(xp, yp)])
                            for x, y, xp, yp in orbit)
        matrices.append(support)
    return tuple(matrices)


def verify():
    group, orbits = orbital_partition()
    assert len(group) == 168
    assert len(orbits) == 25
    sizes = sorted(map(len, orbits))
    assert sizes == [1] + [42] * 13 + [168] * 11
    assert sum(sizes) == 7 ** 4

    matrices = orbital_matrices(orbits)
    supports = [entry for matrix in matrices for entry in matrix]
    assert len(supports) == 49 ** 2
    assert len(set(supports)) == 49 ** 2

    # Check that every orbital is invariant under simultaneous action
    # on row-pair and column-pair.
    for orbit, support in zip(orbits, matrices):
        for g in group:
            for x, y, xp, yp in orbit:
                image = (apply_matrix(g, x), apply_matrix(g, y),
                         apply_matrix(g, xp), apply_matrix(g, yp))
                assert image in orbit

    return len(group), len(orbits), sizes


if __name__ == "__main__":
    n_group, n_orbits, sizes = verify()
    print(f"PASS: |GL(3,2)|={n_group}; orbitals={n_orbits}; sizes={sizes}")

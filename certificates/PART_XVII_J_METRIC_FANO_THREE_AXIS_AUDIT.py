#!/usr/bin/env python3
"""Part XVII-J: exact separation of Q6 metric and Fano incidence symmetries.

Standard-library only. Q6 states are (v, phi) in F_2^3 x F_2^3.
The first channel is a vector/left view; the second is a covector/right view.
This audit deliberately does not identify GL(3,2) with cube isometries.
"""
from itertools import permutations

N = 64
MASK = 0b111
FULL = 0b111111
S = (0b100, 0b101, 0b010)  # [[0,0,1],[1,0,1],[0,1,0]]


def hamming(x, y):
    return (x ^ y).bit_count()


def split(x):
    return x & MASK, (x >> 3) & MASK


def pack(v, phi):
    return v | (phi << 3)


def dot(v, phi):
    return (v & phi).bit_count() & 1


def mat_vec(A, x):
    return sum(((row & x).bit_count() & 1) << i
               for i, row in enumerate(A))


def mat_mul(A, B):
    cols = [sum(((B[r] >> c) & 1) << r for r in range(3))
            for c in range(3)]
    return tuple(sum(((row & cols[c]).bit_count() & 1) << c
                     for c in range(3)) for row in A)


def transpose(A):
    return tuple(sum(((A[r] >> c) & 1) << r for r in range(3))
                 for c in range(3))


def inverse(A):
    I = (0b001, 0b010, 0b100)
    for a in range(8):
        for b in range(8):
            for c in range(8):
                X = (a, b, c)
                if mat_mul(A, X) == I and mat_mul(X, A) == I:
                    return X
    raise AssertionError("matrix is singular")


def singer(x):
    v, phi = split(x)
    dual = transpose(inverse(S))
    return pack(mat_vec(S, v), mat_vec(dual, phi))


def view_swap(x):
    v, phi = split(x)
    return pack(phi, v)  # basis-dependent V ~= V* identification


def permute_bits(x, p):
    v, phi = split(x)
    vv = sum(((v >> p[i]) & 1) << i for i in range(3))
    pp = sum(((phi >> p[i]) & 1) << i for i in range(3))
    return pack(vv, pp)


def determinant_integer(M):
    # Exact Leibniz determinant; the matrix is only 7 x 7.
    total = 0
    for p in permutations(range(len(M))):
        inv = sum(p[i] > p[j] for i in range(len(p))
                  for j in range(i + 1, len(p)))
        term = 1
        for i, j in enumerate(p):
            term *= M[i][j]
        total += (-1 if inv & 1 else 1) * term
    return total


def main():
    states = range(N)
    edges = [(x, y) for x in states for y in range(x + 1, N)
             if hamming(x, y) == 1]
    assert len(edges) == 192

    # Six named Cartesian directions: L_X,L_Y,L_Z,R_X,R_Y,R_Z.
    directional_edges = []
    for bit in range(6):
        directional_edges.append(sum(1 for x, y in edges
                                      if (x ^ y) == (1 << bit)))
    assert directional_edges == [32] * 6
    assert sum(directional_edges) == 192

    # Two-channel / two-view exchange and antipodal involution.
    assert all(view_swap(view_swap(x)) == x for x in states)
    assert sum(view_swap(x) == x for x in states) == 8
    antipode = lambda x: x ^ FULL
    assert all(antipode(antipode(x)) == x for x in states)
    assert all(view_swap(antipode(x)) == antipode(view_swap(x))
               for x in states)
    assert all(hamming(view_swap(x), view_swap(y)) == hamming(x, y)
               for x, y in edges)

    # Fano incidence: seven nonzero points and seven nonzero covectors.
    points = range(1, 8)
    covectors = range(1, 8)
    incidence = [[1 if dot(v, phi) == 0 else 0 for phi in covectors]
                 for v in points]
    assert all(sum(row) == 3 for row in incidence)
    assert all(sum(incidence[i][j] for i in range(7)) == 3
               for j in range(7))
    gram = [[sum(incidence[i][k] * incidence[j][k]
                 for k in range(7)) for j in range(7)]
            for i in range(7)]
    assert all(gram[i][j] == (3 if i == j else 1)
               for i in range(7) for j in range(7))
    assert abs(determinant_integer(incidence)) == 24

    # The 49 mixed states split into 21 incident flags and 28 nonincident pairs.
    incident = [(v, phi) for v in points for phi in covectors
                if dot(v, phi) == 0]
    nonincident = [(v, phi) for v in points for phi in covectors
                   if dot(v, phi) == 1]
    assert (len(incident), len(nonincident)) == (21, 28)
    assert 1 + 7 + 7 + len(incident) + len(nonincident) == 64

    # Simultaneous permutations of the three named axes preserve both
    # Hamming distance and the coordinate pairing. Independent permutations
    # are intentionally not asserted to preserve the fixed pairing.
    for p in permutations(range(3)):
        f = lambda x, p=p: permute_bits(x, p)
        assert all(hamming(f(x), f(y)) == hamming(x, y) for x, y in edges)
        assert all(dot(f(pack(v, phi)) & MASK,
                       (f(pack(v, phi)) >> 3) & MASK) == dot(v, phi)
                   for v in range(8) for phi in range(8))

    # The full contragredient Singer action preserves the pairing, but not
    # the standard Q6 Hamming graph. The edge 000000--000100 maps to
    # 000000--000011 (distance 2).
    assert singer(0) == 0
    assert singer(0b000100) == 0b000011
    assert hamming(singer(0), singer(0b000100)) == 2
    assert all(dot(split(singer(pack(v, phi)))[0],
                   split(singer(pack(v, phi)))[1]) == dot(v, phi)
               for v in range(8) for phi in range(8))

    # The basis-dependent view swap is not GL(3,2)-equivariant in general.
    noncommuting = any(view_swap(singer(x)) != singer(view_swap(x))
                       for x in states)
    assert noncommuting

    # Fano incidence graph spectrum follows from NN^T=2I+J:
    # eigenvalues of NN^T are 9 (once), 2 (six times), hence
    # adjacency eigenvalues are +/-3 and +/-sqrt(2), each with multiplicity 6.
    print("PASS: Q6 has 64 states, 192 edges, six direction classes of 32.")
    print("PASS: channel exchange is an isometric involution with 8 fixed states.")
    print("PASS: antipodal complement has 32 pairs and commutes with channel exchange.")
    print("PASS: Fano incidence has 21 flags, 28 nonincidences, row/column degree 3.")
    print("PASS: NN^T=2I+J and |det(N)|=24.")
    print("PASS: simultaneous S3 axis permutations preserve metric and pairing.")
    print("PASS: Singer preserves Fano pairing but fails to preserve Q6 Hamming adjacency.")
    print("PASS: channel exchange is basis-dependent and not GL(3,2)-equivariant.")
    print("SPECTRUM: Heawood adjacency: +3,-3 (mult. 1), +/-sqrt(2) (mult. 6 each).")


if __name__ == "__main__":
    main()

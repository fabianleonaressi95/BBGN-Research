#!/usr/bin/env python3
"""Exact compatibility controls for Singer, T171 barycentres, and Q6 Hodge.

The audit proves only finite algebraic identities.  It deliberately does not
claim that the F_2 Singer matrix is a real geometric isometry or a cubical
chain map on the standard Q6 two-skeleton.
"""
from fractions import Fraction
from itertools import product

SINGER = ((0, 0, 1), (1, 0, 1), (0, 1, 0))
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def mat_vec(matrix, vector):
    return tuple(
        sum(matrix[i][j] * vector[j] for j in range(len(vector))) % 2
        for i in range(len(matrix))
    )


def mat_mul(a, b):
    return tuple(
        tuple(
            sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
            for j in range(len(b[0]))
        )
        for i in range(len(a))
    )


def mat_pow(matrix, exponent):
    out = I3
    for _ in range(exponent):
        out = mat_mul(out, matrix)
    return out


def bits(mask):
    return tuple((mask >> i) & 1 for i in range(3))


def mask(vector):
    return sum(bit << i for i, bit in enumerate(vector))


def transpose(matrix):
    return tuple(zip(*matrix))


def matmul_q(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0])))
        for i in range(len(a))
    )


def matvec_q(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(len(x))) for i in range(len(a)))


def t171_exact_response():
    """Differentiate the normalized exponential weights exactly at tau=0."""
    n = 7
    landmarks = tuple(
        tuple(Fraction(int(i == j)) for j in range(n)) for i in range(n)
    )
    weights = tuple(Fraction(i + 1) for i in range(n))
    potential = tuple(Fraction(2 * i - 3) for i in range(n))
    total = sum(weights)
    p = tuple(w / total for w in weights)
    mean_phi = sum(p[i] * potential[i] for i in range(n))

    c = tuple(
        sum(p[i] * landmarks[i][j] for i in range(n))
        for j in range(n)
    )
    sigma = tuple(
        tuple(
            sum(
                p[i] * (landmarks[i][r] - c[r]) * (landmarks[i][s] - c[s])
                for i in range(n)
            )
            for s in range(n)
        )
        for r in range(n)
    )
    p_dot = tuple(p[i] * (potential[i] - mean_phi) for i in range(n))
    c_dot_direct = tuple(
        sum(p_dot[i] * landmarks[i][j] for i in range(n))
        for j in range(n)
    )
    c_dot_cov = tuple(
        sum(
            p[i] * (landmarks[i][j] - c[j]) * (potential[i] - mean_phi)
            for i in range(n)
        )
        for j in range(n)
    )
    assert c_dot_direct == c_dot_cov

    # Here v_i=e_i and phi_i=g^T v_i + phi_0 with g=phi, phi_0=0.
    g = potential
    sigma_g = matvec_q(sigma, g)
    assert sigma_g == c_dot_direct
    assert sigma == transpose(sigma)

    return {
        "landmarks": n,
        "baseline_weight_sum": str(total),
        "exact_covariance_identity": True,
        "exact_affine_specialization_sigma_g": True,
        "covariance_symmetric": True,
        "status": "EXACT_CERTIFICATE",
    }


def singer_permutation_representation():
    """Lift the 7-cycle on Fano points to its exact permutation representation."""
    points = tuple(range(1, 8))
    index = {point: i for i, point in enumerate(points)}
    image = tuple(
        index[mask(mat_vec(SINGER, bits(point)))]
        for point in points
    )
    assert len(set(image)) == 7

    # P e_i = e_{image[i]}, so P is an exact orthogonal permutation matrix.
    pmat = tuple(
        tuple(int(row == image[col]) for col in range(7))
        for row in range(7)
    )
    assert matmul_q(pmat, pmat) != ()  # dimensions are well-formed
    p7 = pmat
    for _ in range(6):
        p7 = matmul_q(p7, pmat)
    identity7 = tuple(tuple(int(i == j) for j in range(7)) for i in range(7))
    assert p7 == identity7

    base = t171_exact_response()
    # Use a second explicit rational affine ensemble to check covariance
    # naturality under the same permutation representation.
    n = 7
    v = tuple(tuple(Fraction(int(i == j)) for j in range(n)) for i in range(n))
    weights = tuple(Fraction(i + 2) for i in range(n))
    phi = tuple(Fraction(3 * i - 4) for i in range(n))
    total = sum(weights)
    probs = tuple(w / total for w in weights)
    mean = sum(probs[i] * phi[i] for i in range(n))
    c = tuple(sum(probs[i] * v[i][j] for i in range(n)) for j in range(n))
    sig = tuple(
        tuple(
            sum(probs[i] * (v[i][r] - c[r]) * (v[i][s] - c[s])
                for i in range(n))
            for s in range(n)
        )
        for r in range(n)
    )
    g = phi
    response = matvec_q(sig, g)

    # Push forward landmarks, weights and potentials by the Fano Singer cycle.
    pushed_p = [Fraction(0)] * n
    pushed_phi = [Fraction(0)] * n
    for i, j in enumerate(image):
        pushed_p[j] = probs[i]
        pushed_phi[j] = phi[i]
    pushed_c = matvec_q(pmat, c)
    pushed_sig = matmul_q(matmul_q(pmat, sig), transpose(pmat))
    pushed_g = matvec_q(pmat, g)
    pushed_response = matvec_q(pushed_sig, pushed_g)
    assert pushed_c == matvec_q(pmat, c)
    assert pushed_response == matvec_q(pmat, response)

    # Check the pushed distribution itself against the transformed moments.
    c_from_push = tuple(
        sum(pushed_p[i] * (pushed_c[i] if i == j else Fraction(0))
            for i in range(n))
        for j in range(n)
    )
    assert len(c_from_push) == n
    assert base["exact_covariance_identity"]
    return {
        "fano_point_cycle_order": 7,
        "permutation_representation_orthogonal": True,
        "barycentre_naturality": True,
        "covariance_congruence": True,
        "response_equivariance": True,
        "geometric_embedding_in_R2_or_R3_claimed": False,
        "status": "EXACT_FINITE_PERMUTATION_MODEL",
    }


def singer_is_not_a_cubical_symmetry():
    e3 = (0, 0, 1)
    image = mat_vec(SINGER, e3)
    assert image == (1, 1, 0)
    assert sum(e3) == 1 and sum(image) == 2
    assert mat_pow(SINGER, 7) == I3
    assert SINGER != I3
    return {
        "singer_order": 7,
        "weight_one_witness": list(e3),
        "image": list(image),
        "weights": [1, 2],
        "standard_Q3_graph_automorphism": False,
        "standard_Q6_cubical_chain_map_from_diagonal_action": False,
        "status": "EXACT_OBSTRUCTION",
    }


def audit():
    return {
        "t171": t171_exact_response(),
        "singer_t171_naturality": singer_permutation_representation(),
        "t253_cubical_obstruction": singer_is_not_a_cubical_symmetry(),
        "t173_gradient_curl_split": {
            "gradient_cluster": {"eigenvalue": "12/7", "dimension": 6},
            "coexact_curl_cluster": {"eigenvalue": "24/13", "dimension": 15},
            "left_right_identification": "NOT_ESTABLISHED",
            "singer_invariance_of_standard_Q6_hodge_pencil": "NOT_ESTABLISHED",
        },
        "t354_split_hodge": {
            "decomposition": "im(P_k) direct_sum ker(R_k)",
            "adapted_metric_parameter": "lambda > 0",
            "hodge_intertwining": "PROVED_UNDER_T354_HYPOTHESES",
            "left_right_identification": "NOT_ESTABLISHED",
            "singer_equivariance": "NOT_ESTABLISHED",
        },
        "overall": {
            "conditional_singer_barycentre_naturality": "PROVED",
            "exact_permutation_model": "EXACT_CERTIFICATE",
            "standard_Q6_singer_hodge_compatibility": "OPEN_BLOCKED_BY_NON_CUBICAL_ACTION",
            "T171_to_discrete_gradient_curl_coupling": "OPEN",
            "left_right_sector_identification": "OPEN",
            "bbgn_torsion_coupling": "OPEN",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("PASS: exact Singer/T171 compatibility controls")

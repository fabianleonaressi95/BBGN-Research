#!/usr/bin/env python3
"""Exact T171-to-Q6 discrete gradient/curl channel compatibility audit.

Uses Q6 vertices x=(x_L|x_R) in {0,1}^6, landmarks v_x=x,
baseline weights a_x=1+x_3 and affine tilt phi_x=x_0. The edge response
is the cubical coboundary of the T171 probability tangent. All arithmetic
is Fraction-exact; no floating point eigensolver is used.
"""
from fractions import Fraction
from itertools import combinations

DIM = 6
LEFT = frozenset((0, 1, 2))
RIGHT = frozenset((3, 4, 5))
VERTICES = tuple(range(1 << DIM))
EDGES = tuple((x, i, x | (1 << i)) for x in VERTICES for i in range(DIM) if not ((x >> i) & 1))
SQUARES = tuple((x, i, j) for x in VERTICES for i, j in combinations(range(DIM), 2) if not ((x >> i) & 1) and not ((x >> j) & 1))

def audit():
    assert (len(VERTICES), len(EDGES), len(SQUARES)) == (64, 192, 240)
    landmarks = {x: tuple(Fraction((x >> k) & 1) for k in range(DIM)) for x in VERTICES}
    weights = {x: Fraction(1 + ((x >> 3) & 1)) for x in VERTICES}
    potential = {x: Fraction((x >> 0) & 1) for x in VERTICES}
    z = sum(weights.values())
    probabilities = {x: weights[x] / z for x in VERTICES}
    mean_phi = sum(probabilities[x] * potential[x] for x in VERTICES)
    probability_tangent = {x: probabilities[x] * (potential[x] - mean_phi) for x in VERTICES}
    assert sum(probability_tangent.values()) == 0
    barycentre_response = tuple(sum(probability_tangent[x] * landmarks[x][k] for x in VERTICES) for k in range(DIM))
    barycentre = tuple(sum(probabilities[x] * landmarks[x][k] for x in VERTICES) for k in range(DIM))
    covariance = tuple(tuple(sum(probabilities[x] * (landmarks[x][i] - barycentre[i]) * (landmarks[x][j] - barycentre[j]) for x in VERTICES) for j in range(DIM)) for i in range(DIM))
    g = tuple(Fraction(int(k == 0)) for k in range(DIM))
    sigma_g = tuple(sum(covariance[i][j] * g[j] for j in range(DIM)) for i in range(DIM))
    assert barycentre_response == sigma_g
    assert barycentre_response == (Fraction(1, 4), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0))
    edge_response = {(x, i): probability_tangent[x | (1 << i)] - probability_tangent[x] for x, i, _ in EDGES}
    left_response = {key: value for key, value in edge_response.items() if key[1] in LEFT}
    right_response = {key: value for key, value in edge_response.items() if key[1] in RIGHT}
    assert len(left_response) == len(right_response) == 96
    assert all(edge_response[key] == left_response.get(key, 0) + right_response.get(key, 0) for key in edge_response)
    def curl(field, x, i, j):
        return (field.get((x, i), Fraction(0)) + field.get((x | (1 << i), j), Fraction(0)) - field.get((x | (1 << j), i), Fraction(0)) - field.get((x, j), Fraction(0)))
    left_curl, right_curl, total_curl = {}, {}, {}
    for x, i, j in SQUARES:
        key = (x, i, j)
        left_curl[key] = curl(left_response, x, i, j)
        right_curl[key] = curl(right_response, x, i, j)
        total_curl[key] = curl(edge_response, x, i, j)
    assert all(value == 0 for value in total_curl.values())
    assert all(left_curl[k] + right_curl[k] == 0 for k in total_curl)
    active = {key: value for key, value in left_curl.items() if value != 0}
    assert len(active) == 16
    assert all(key[1:] == (0, 3) for key in active)
    assert set(active.values()) == {Fraction(-1, 96)}
    assert all(right_curl[key] == Fraction(1, 96) for key in active)
    return {
        "q6_cells": {"vertices": 64, "edges": 192, "squares": 240},
        "landmark_model": {"v_x": "six-bit vertex coordinate vector", "baseline_weight": "a_x = 1 + x_3", "affine_potential": "phi_x = x_0", "partition_function_at_tau_0": str(z), "mean_potential": str(mean_phi)},
        "t171": {"probability_tangent_mass_zero": True, "barycentre_response": [str(v) for v in barycentre_response], "covariance_times_gradient": [str(v) for v in sigma_g], "covariance_identity_exact": True},
        "discrete_gradient": {"edge_response": "F = d_0(p_dot)", "left_edge_count": 96, "right_edge_count": 96, "total_d1F_zero_on_all_240_squares": True},
        "directional_curl": {"nonzero_left_sector_faces": 16, "all_nonzero_faces_are_mixed_LR_(0,3)": True, "left_curl_value": "-1/96", "right_curl_value_on_same_faces": "+1/96", "opposite_curls_cancel_exactly": True},
        "hodge_consequence": {"total_response_is_exact": True, "total_coexact_projection_zero": True, "left_and_right_coexact_projections_are_opposites": True, "each_sector_has_nonzero_coexact_component": True, "status": "PROVED_BY_ORTHOGONAL_HODGE_DECOMPOSITION"},
        "status": "EXACT_CERTIFICATE",
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("PASS: exact T171-to-Q6 gradient/curl channel audit")
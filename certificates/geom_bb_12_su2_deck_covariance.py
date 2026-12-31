#!/usr/bin/env python3
"""
GEOM-BB-12 Pellis Q6 Scalar Intertwiner & SU(2) Deck Covariance Audit (P5, P6).

1. P5: EXACT SymPy algebraic certificate over Q(sqrt(2)) for the scalar Q6
       intertwiner U: C^64 -> C^128:
       U^H U = I_64, tau_sheet U = U P_A, AT U = U, and L_128 U = U L_Q6.
2. P6: Exact SU(2) covariant Laplacian on Q6 with single-orientation link storage
       (e: v -> w for v_i = 0, reverse edge w -> v carries A_e^dag) and
       (J_R psi)(v) = R psi(63 - v).
       Verifies BOTH forward and reverse edge conditions for [J_R, Delta_A] = 0:
         - forward: A_{Je} = R^{-1} A_e^dag R
         - reverse: A_{Je} = R A_e^dag R^{-1}
       which are simultaneously compatible iff [R^2, A_e] = 0 for all edges.
       Distinguishes:
         - R^2 = +I (genuine fibre involution, e.g. R = sigma_x, J_R^2 = +I)
         - R^2 = -I (order-4 central lift on fibre, J_R^2 = -I, NOT an involution)
         - generic R with R^2 != +-I (fails [J_R, Delta_A] = 0).

Run: python3 certificates/geom_bb_12_su2_deck_covariance.py
"""
from __future__ import annotations

import numpy as np
import sympy as sp


def check_p5_scalar_intertwiner_exact():
    # Exact SymPy matrices over Q(sqrt(2))
    L_Q6 = sp.zeros(64, 64)
    P_A = sp.zeros(64, 64)
    for v in range(64):
        L_Q6[v, v] = 6
        P_A[v, 63 - v] = 1
        for k in range(6):
            L_Q6[v, v ^ (1 << k)] = -1

    inv_sqrt2 = 1 / sp.sqrt(2)
    U = sp.zeros(128, 64)
    for v in range(64):
        U[v, v] = inv_sqrt2
        U[64 + (63 - v), v] = inv_sqrt2

    tau_x = sp.Matrix([[0, 1], [1, 0]])
    tau_sheet = sp.kronecker_product(tau_x, sp.eye(64))
    AT = sp.kronecker_product(tau_x, P_A)
    L_128 = sp.kronecker_product(sp.eye(2), L_Q6)

    assert U.T * U == sp.eye(64)
    assert tau_sheet * U == U * P_A
    assert AT * U == U
    assert L_128 * U == U * L_Q6
    return {"scalar_intertwiner_exact_sympy": True, "kind": "EXACT_CERTIFICATE (SymPy Q(sqrt(2)))"}


def build_su2_covariant_laplacian(links_fn, n_bits=6):
    N = 1 << n_bits
    Delta = np.zeros((2 * N, 2 * N), dtype=complex)
    for v in range(N):
        Delta[2 * v:2 * v + 2, 2 * v:2 * v + 2] += n_bits * np.eye(2, dtype=complex)
        for i in range(n_bits):
            w = v ^ (1 << i)
            if ((v >> i) & 1) == 0:
                A = links_fn(v, i)
                Delta[2 * v:2 * v + 2, 2 * w:2 * w + 2] -= A
                Delta[2 * w:2 * w + 2, 2 * v:2 * v + 2] -= A.conj().T
    return Delta


def check_p6_su2_deck_covariance():
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)

    def su2(a, b, c):
        n = np.sqrt(1.0 + a*a + b*b + c*c)
        return (np.eye(2) + 1j * (a*s1 + b*s2 + c*s3)) / n

    rng = np.random.default_rng(42)
    base_links = {}
    for v in range(64):
        for i in range(6):
            if ((v >> i) & 1) == 0:
                base_links[(v, i)] = su2(*rng.normal(size=3))

    def make_links(R_mat, mode="reverse"):
        R_i = R_mat.conj().T
        def fn(v, i):
            w = v ^ (1 << i)
            if v < (63 - w):
                return base_links[(v, i)]
            A_e = base_links[(63 - w, i)]
            if mode == "reverse":
                # A_{Je} = R A_e^dag R^{-1}
                return R_mat @ A_e.conj().T @ R_i
            else:
                # A_{Je} = R^{-1} A_e^dag R
                return R_i @ A_e.conj().T @ R_mat
        return fn

    N = 64
    def make_JR(R_mat):
        JR = np.zeros((2 * N, 2 * N), dtype=complex)
        for v in range(N):
            JR[2 * v:2 * v + 2, 2 * (63 - v):2 * (63 - v) + 2] = R_mat
        return JR

    # Case A: R = sigma_x in U(2) (R^2 = +I => genuine involution J_R^2 = +I)
    JR_inv = make_JR(s1)
    assert np.allclose(JR_inv @ JR_inv, np.eye(2 * N), atol=1e-12)
    Delta_inv_rev = build_su2_covariant_laplacian(make_links(s1, "reverse"), 6)
    Delta_inv_fwd = build_su2_covariant_laplacian(make_links(s1, "forward"), 6)
    err_inv_rev = float(np.max(np.abs(JR_inv @ Delta_inv_rev - Delta_inv_rev @ JR_inv)))
    err_inv_fwd = float(np.max(np.abs(JR_inv @ Delta_inv_fwd - Delta_inv_fwd @ JR_inv)))
    assert err_inv_rev < 1e-12 and err_inv_fwd < 1e-12

    # Case B: R = i * sigma_3 in SU(2) (R^2 = -I => order-4 central lift J_R^2 = -I, NOT an involution!)
    R_ord4 = 1j * s3
    JR_ord4 = make_JR(R_ord4)
    assert np.allclose(JR_ord4 @ JR_ord4, -np.eye(2 * N), atol=1e-12)
    Delta_ord4_rev = build_su2_covariant_laplacian(make_links(R_ord4, "reverse"), 6)
    Delta_ord4_fwd = build_su2_covariant_laplacian(make_links(R_ord4, "forward"), 6)
    err_ord4_rev = float(np.max(np.abs(JR_ord4 @ Delta_ord4_rev - Delta_ord4_rev @ JR_ord4)))
    err_ord4_fwd = float(np.max(np.abs(JR_ord4 @ Delta_ord4_fwd - Delta_ord4_fwd @ JR_ord4)))
    assert err_ord4_rev < 1e-12 and err_ord4_fwd < 1e-12

    # Case C: Generic R in SU(2) with R^2 != +-I => both forward & reverse constructions fail [J_R, Delta_A] = 0
    R_gen = su2(0.4, 0.3, 0.7)
    JR_gen = make_JR(R_gen)
    err_gen_rev = float(np.max(np.abs(JR_gen @ build_su2_covariant_laplacian(make_links(R_gen, "reverse"), 6)
                                      - build_su2_covariant_laplacian(make_links(R_gen, "reverse"), 6) @ JR_gen)))
    err_gen_fwd = float(np.max(np.abs(JR_gen @ build_su2_covariant_laplacian(make_links(R_gen, "forward"), 6)
                                      - build_su2_covariant_laplacian(make_links(R_gen, "forward"), 6) @ JR_gen)))
    assert err_gen_rev > 0.1 and err_gen_fwd > 0.1

    return {
        "Q6_dim": 128,
        "caseA_R_sigma_x_U2_involution_J2_eq_I": {"rev_err": err_inv_rev, "fwd_err": err_inv_fwd},
        "caseB_R_i_sigma3_SU2_order4_lift_J2_eq_minusI": {"rev_err": err_ord4_rev, "fwd_err": err_ord4_fwd},
        "caseC_generic_R_R2_neq_pmI_obstruction": {"rev_err": err_gen_rev, "fwd_err": err_gen_fwd},
        "compatibility_condition": "A_{Je} = R^{-1} A_e^dag R AND A_{Je} = R A_e^dag R^{-1} <=> [R^2, A_e] = 0",
        "kind": "NUMERIC / CONDITIONAL (float64 < 1e-12)",
    }


def main():
    print("P5 scalar_intertwiner:", check_p5_scalar_intertwiner_exact())
    print("P6 su2_deck_covariance:", check_p6_su2_deck_covariance())
    print("\nALL GEOM-BB-12 SU(2) DECK COVARIANCE CHECKS PASSED.")


if __name__ == "__main__":
    main()

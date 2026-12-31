#!/usr/bin/env python3
"""
GEOM-BB-12 Pellis Cartan IV, Spectral, and Pellis-Function Audit (P1-P4, P9).

Covers:
- P1: Exact golden shell identities (phi^2 = phi+1, 1-phi^-1 = phi^-2, telescoping sum).
- P2: Cartan IV domain D^IV_5 = SO_0(5,2)/(SO(5) x SO(2)): Bergman kernel exponent,
      Bergman metric Hessian at origin (20 I_10), and direct Lie-algebra derivation of
      so(5,2) restricted-root multiplicities proving J(t1,t2).
- P4: Exact non-commutation [P_n, L] != 0 of sharp geometric shell multipliers with
      Laplacian, contrasted with a symmetric/invariant commuting subspace.
- P9: Exact Q(sqrt(5)) evaluation of P_core(phi) = (264373 - 88447*sqrt(5))/486,
      correction of (3*phi)^5 and CODATA-2022 arithmetic discrepancies.

Run: python3 certificates/geom_bb_12_pellis_cartan_spectral_audit.py
"""
from __future__ import annotations

import sympy as sp


def check_p1_golden_shells():
    phi = (1 + sp.sqrt(5)) / 2
    assert sp.simplify(phi**2 - (phi + 1)) == 0
    assert sp.simplify((1 - 1 / phi) - 1 / phi**2) == 0

    R0, n = sp.symbols("R0 n", positive=True)
    d_n = R0 * phi**(-n) - R0 * phi**(-(n + 1))
    assert sp.simplify(d_n - R0 * phi**(-(n + 2))) == 0

    # Telescoping sum for N = 10
    total = sum(R0 * phi**(-(k + 2)) for k in range(11))
    assert sp.simplify(total - (R0 - R0 * phi**(-11))) == 0
    return {"golden_shell_telescoping": True, "status": "EXACT_IDENTITY"}


def check_p2_cartan_iv_d5():
    # Bergman metric Hessian at origin: K(z,z) = c_5 (1 - 2|z|^2 + |z.z|^2)^(-5)
    z_vars = sp.symbols("x1:6 y1:6", real=True)
    xs, ys = z_vars[:5], z_vars[5:]
    zs = [xs[j] + sp.I * ys[j] for j in range(5)]
    norm2 = sum(xs[j]**2 + ys[j]**2 for j in range(5))
    zz = sum(zs[j]**2 for j in range(5))
    phi_D = 1 - 2 * norm2 + zz * sp.conjugate(zz)
    H0 = sp.hessian(-5 * sp.log(phi_D), z_vars).subs({v: 0 for v in z_vars})
    assert H0 == 20 * sp.eye(10)

    # Lie algebra so(5,2) restricted-root multiplicities
    G = sp.zeros(7, 7)
    G[0, 2] = G[2, 0] = 1
    G[1, 3] = G[3, 1] = 1
    G[4, 4] = G[5, 5] = G[6, 6] = 1

    t1, t2 = sp.symbols("t1 t2", real=True)
    H = sp.diag(t1, t2, -t1, -t2, 0, 0, 0)
    X_sym = sp.Matrix(7, 7, lambda i, j: sp.Symbol(f"x_{i}_{j}"))
    vars_all = list(X_sym)
    sol = sp.solve(list(X_sym.T * G + G * X_sym), vars_all)
    free_vars = [v for v in vars_all if v not in sol]
    assert len(free_vars) == 21

    basis = [X_sym.subs(sol).subs({v: (1 if v == fv else 0) for v in free_vars}) for fv in free_vars]
    def to_coords(M):
        return sp.Matrix([M[idx // 7, idx % 7] for idx in range(49) if vars_all[idx] in free_vars])

    ad_H = sp.zeros(21, 21)
    for k, Bk in enumerate(basis):
        ad_H[:, k] = to_coords(H * Bk - Bk * H)

    eigs = ad_H.eigenvals()
    expected = {
        sp.Integer(0): 5,
        t1 - t2: 1, t2 - t1: 1,
        t1 + t2: 1, -(t1 + t2): 1,
        t1: 3, -t1: 3,
        t2: 3, -t2: 3,
    }
    assert eigs == expected
    # Maximal polydisk slice: z = (r1, i*r2, 0, 0, 0) with u = r1+r2 = tanh(t1), v = r1-r2 = tanh(t2)
    # Then phi_D = (1 - u^2)(1 - v^2) = sech^2(t1)*sech^2(t2).
    # In real coordinates (t1, t2): -5 * log(phi_D) = 10*(log cosh t1 + log cosh t2),
    # so the Bergman metric restricted to the maximal polydisk is 10*(dt1^2 + dt2^2)
    # (NOT unit coefficient 1*(dt1^2 + dt2^2)!).
    t1_p, t2_p = sp.symbols("t1_p t2_p", real=True)
    r1 = (sp.tanh(t1_p) + sp.tanh(t2_p)) / 2
    r2 = (sp.tanh(t1_p) - sp.tanh(t2_p)) / 2
    phi_poly = sp.simplify(1 - 2 * (r1**2 + r2**2) + (r1**2 - r2**2)**2)
    expected_poly = sp.sech(t1_p)**2 * sp.sech(t2_p)**2
    assert sp.simplify(phi_poly - expected_poly) == 0
    g_poly = sp.hessian(-5 * sp.log(phi_poly), (t1_p, t2_p))
    # d^2/dt^2 (10 log cosh t) = 10 sech^2(t); at t1=t2=0 this is 10*I_2 (Bergman normalization!)
    assert sp.simplify(g_poly.subs({t1_p: 0, t2_p: 0}) - 10 * sp.eye(2)) == sp.zeros(2, 2)

    return {
        "bergman_hessian_origin": "20 * I_10",
        "maximal_polydisk_metric_origin": "10 * (dt1^2 + dt2^2) (non-unit normalization)",
        "so52_dim": 21,
        "positive_restricted_roots": {"t1-t2": 1, "t1+t2": 1, "t1": 3, "t2": 3},
        "jacobian_J": "sinh(t1-t2)*sinh(t1+t2)*sinh^3(t1)*sinh^3(t2)",
        "kind": "PROVED / EXACT_IDENTITY",
    }


def check_p4_shell_vs_spectral():
    # Discrete model: L on 6-cycle vs sharp shell P_S = diag(1,1,0,0,0,0)
    L = sp.Matrix([
        [2, -1, 0, 0, 0, -1],
        [-1, 2, -1, 0, 0, 0],
        [0, -1, 2, -1, 0, 0],
        [0, 0, -1, 2, -1, 0],
        [0, 0, 0, -1, 2, -1],
        [-1, 0, 0, 0, -1, 2],
    ])
    P_sharp = sp.diag(1, 1, 0, 0, 0, 0)
    comm = P_sharp * L - L * P_sharp
    assert comm != sp.zeros(6, 6)
    # By contrast, an operator-invariant (spectral) projection commutes:
    # e.g. projection onto constant mode v = (1,1,1,1,1,1)/sqrt(6)
    P_spec = sp.ones(6, 6) / 6
    assert P_spec * L - L * P_spec == sp.zeros(6, 6)
    return {
        "sharp_shell_commutator_zero": False,
        "spectral_projection_commutator_zero": True,
        "status": "EXACT_CERTIFICATE",
    }


def check_p9_pellis_core_function():
    phi = (1 + sp.sqrt(5)) / 2
    P_core = sp.simplify(360 * phi**(-2) - 2 * phi**(-3) + (3 * phi)**(-5))
    expected = (sp.Integer(264373) - sp.Integer(88447) * sp.sqrt(5)) / 486
    assert sp.simplify(P_core - expected) == 0

    codata_2022 = sp.Rational("137.035999177")
    abs_err = sp.N(abs(P_core - codata_2022), 20)
    rel_err = sp.N(abs_err / codata_2022, 15)
    fifth_pow = sp.N((3 * phi)**5, 15)
    assert abs(float(fifth_pow) - 2694.91129633) < 1e-6  # NOT 6158.64
    return {
        "P_core_exact": "(264373 - 88447*sqrt(5))/486",
        "P_core_decimal": str(sp.N(P_core, 25)),
        "codata_2022_abs_diff": str(abs_err),
        "codata_2022_rel_diff": str(rel_err),
        "(3*phi)^5_corrected": str(fifth_pow),
        "status": "EXACT_IDENTITY",
    }


def main():
    print("P1 golden_shells:", check_p1_golden_shells())
    print("P2 cartan_iv_d5:", check_p2_cartan_iv_d5())
    print("P4 shell_vs_spectral:", check_p4_shell_vs_spectral())
    print("P9 pellis_core_function:", check_p9_pellis_core_function())
    print("\nALL GEOM-BB-12 PELLIS CARTAN & SPECTRAL CHECKS PASSED.")


if __name__ == "__main__":
    main()

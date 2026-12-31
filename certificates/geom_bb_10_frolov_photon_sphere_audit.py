#!/usr/bin/env python3
"""Finite numerical audit for the charged Frolov regular black-hole metric.

Dependencies: Python 3 and NumPy.
This script uses floating-point polynomial roots. It is a reproducibility probe,
not a Sturm/interval proof and not an astrophysical parameter inference.
"""
from __future__ import annotations

import math
import numpy as np


def metric_A(r: float, M: float, q: float, ell: float) -> float:
    den = r**4 + (2.0 * M * r + q**2) * ell**2
    return 1.0 - ((2.0 * M * r - q**2) * r**2) / den


def horizon_roots(M: float, q: float, ell: float, tol: float = 1e-8):
    # A(r)=0:
    # r^4 - 2 M r^3 + q^2 r^2 + 2 M ell^2 r + q^2 ell^2 = 0.
    coeff = [1.0, -2.0*M, q*q, 2.0*M*ell*ell, q*q*ell*ell]
    roots = np.roots(coeff)
    return sorted(float(z.real) for z in roots
                  if abs(z.imag) < tol and z.real > 0.0)


def photon_polynomial_roots(M: float, q: float, ell: float,
                            tol: float = 1e-8):
    # r A'(r)-2 A(r)=0 after clearing the positive denominator squared:
    # r^8 - 3 M r^7 + 2 q^2 r^6 + 4 M ell^2 r^5
    # + 2 q^2 ell^2 r^4 + 2 M q^2 ell^2 r^3
    # + 4 M^2 ell^4 r^2 + 4 M q^2 ell^4 r + q^4 ell^4 = 0.
    coeff = [
        1.0,
        -3.0*M,
        2.0*q*q,
        4.0*M*ell*ell,
        2.0*q*q*ell*ell,
        2.0*M*q*q*ell*ell,
        4.0*M*M*ell**4,
        4.0*M*q*q*ell**4,
        q**4 * ell**4,
    ]
    roots = np.roots(coeff)
    return sorted(float(z.real) for z in roots
                  if abs(z.imag) < tol and z.real > 0.0)


def admissible_photon_data(M: float, q: float, ell: float):
    horizons = horizon_roots(M, q, ell)
    photons = photon_polynomial_roots(M, q, ell)
    outer_horizon = max(horizons) if horizons else 0.0
    data = []
    for rph in photons:
        A = metric_A(rph, M, q, ell)
        # A>0 and outside the outer event horizon are necessary exterior tests.
        if rph > outer_horizon and A > 0.0:
            b = rph / math.sqrt(A)
            data.append((rph, A, b))
    return horizons, photons, data


def close(a: float, b: float, tol: float = 1e-7) -> bool:
    return abs(a-b) <= tol * max(1.0, abs(a), abs(b))


def run_checks():
    M = 1.0

    # Schwarzschild limit: exact reference values.
    h, p, d = admissible_photon_data(M, 0.0, 0.0)
    assert len(h) == 1 and close(h[0], 2.0)
    assert len(d) == 1 and close(d[0][0], 3.0)
    assert close(d[0][2], 3.0 * math.sqrt(3.0))

    # Reissner-Nordstrom limit ell=0, outer circular null orbit.
    q = 0.5
    h, p, d = admissible_photon_data(M, q, 0.0)
    expected = (3.0*M + math.sqrt(9.0*M*M - 8.0*q*q))/2.0
    assert len(d) == 1 and close(d[0][0], expected)

    # Representative regular charged Frolov point (M=1, q=0.5, ell=0.3).
    q, ell = 0.5, 0.3
    horizons, photon_roots, admissible = admissible_photon_data(M, q, ell)
    assert len(horizons) == 2, horizons
    assert len(admissible) >= 1, admissible
    outer = max(admissible, key=lambda row: row[0])

    print("Frolov finite numerical audit")
    print(f"parameters: M={M:.6g}, q={q:.6g}, ell={ell:.6g}")
    print("positive horizon roots:", [f"{x:.12f}" for x in horizons])
    print("positive photon-polynomial roots:",
          [f"{x:.12f}" for x in photon_roots])
    print("admissible exterior photon data (r_ph, A(r_ph), b_sh):")
    for row in admissible:
        print("  " + ", ".join(f"{x:.12f}" for x in row))
    print("outer admissible orbit:")
    print(f"  r_ph = {outer[0]:.12f}")
    print(f"  b_sh = {outer[2]:.12f}")
    print("checks: PASS (floating-point regression checks only)")


if __name__ == "__main__":
    run_checks()

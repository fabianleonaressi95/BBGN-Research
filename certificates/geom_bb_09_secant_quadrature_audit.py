#!/usr/bin/env python3
"""Numerical secant-circle quadrature audit for GEOM-BB-09.

This is a NUMERIC experiment, not an exact certificate or a Mosco proof.
It approximates the all-secants energy by Gauss-Legendre quadrature in the
normal latitude and plane offset, uniform quadrature in normal longitude,
and regular m-gons on each section circle.

Requires NumPy. Run: python secant_quadrature_audit.py
"""
from __future__ import annotations

import math
import numpy as np


def _sampled_energy(
    function,
    *,
    n_mu: int,
    n_phi: int,
    n_offset: int,
    polygon_size: int,
) -> float:
    """Approximate Q_sec(f) with product quadrature and polygonal circles."""
    mu_nodes, mu_weights = np.polynomial.legendre.leggauss(n_mu)
    t_nodes, t_weights = np.polynomial.legendre.leggauss(n_offset)
    phi_nodes = 2.0 * math.pi * np.arange(n_phi) / n_phi
    polygon_angles = 2.0 * math.pi * np.arange(polygon_size) / polygon_size
    total = 0.0

    for mu, w_mu in zip(mu_nodes, mu_weights):
        radial = math.sqrt(max(0.0, 1.0 - mu * mu))
        for phi in phi_nodes:
            normal = np.array(
                [radial * math.cos(phi), radial * math.sin(phi), mu],
                dtype=float,
            )
            # Select the least-aligned coordinate axis to avoid a near-zero cross product.
            reference = np.eye(3)[int(np.argmin(np.abs(normal)))]
            u = np.cross(normal, reference)
            u /= np.linalg.norm(u)
            v = np.cross(normal, u)
            normal_weight = float(w_mu) / (2.0 * n_phi)

            for offset, w_offset in zip(t_nodes, t_weights):
                circle_radius = math.sqrt(max(0.0, 1.0 - offset * offset))
                points = (
                    offset * normal
                    + circle_radius
                    * (
                        np.cos(polygon_angles)[:, None] * u
                        + np.sin(polygon_angles)[:, None] * v
                    )
                )
                values = np.asarray([function(point) for point in points])
                arc_step = 2.0 * math.pi * circle_radius / polygon_size
                if arc_step == 0.0:
                    continue
                cycle_energy = float(
                    np.sum((np.roll(values, -1) - values) ** 2) / arc_step
                )
                total += normal_weight * (float(w_offset) / 2.0) * cycle_energy

    return total


def main() -> None:
    # Exact continuum targets: (pi/16) * integral_S2 |grad_S2 f|^2 dA.
    tests = [
        ("x", lambda p: p[0], math.pi**2 / 6.0),
        ("y", lambda p: p[1], math.pi**2 / 6.0),
        ("z", lambda p: p[2], math.pi**2 / 6.0),
        ("xy", lambda p: p[0] * p[1], math.pi**2 / 10.0),
    ]
    polygon_sizes = (6, 7, 8, 16, 32, 64)
    quadrature = dict(n_mu=16, n_phi=32, n_offset=16)

    print("GEOM-BB-09 secant-circle quadrature audit")
    print("STATUS: NUMERIC (not exact; not a Mosco convergence proof)")
    print(f"quadrature: {quadrature}")
    print("m,function,approximation,continuum_target,absolute_error")
    for m in polygon_sizes:
        for name, function, target in tests:
            approximation = _sampled_energy(
                function, **quadrature, polygon_size=m
            )
            print(
                f"{m},{name},{approximation:.12f},{target:.12f},"
                f"{abs(approximation - target):.12e}"
            )

    # The x/y/z results should agree to quadrature precision by axis symmetry.
    axis_values = [
        _sampled_energy(fn, **quadrature, polygon_size=32)
        for _, fn, _ in tests[:3]
    ]
    spread = max(axis_values) - min(axis_values)
    print(f"axis_covariance_spread_m32={spread:.12e}")
    if spread > 1e-10:
        raise SystemExit("axis covariance audit failed")


if __name__ == "__main__":
    main()

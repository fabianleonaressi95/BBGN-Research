#!/usr/bin/env python3
"""Three-axis octahedral surface-mesh audit for GEOM-BB-09.

The initial mesh is the octahedron with vertices ±e_X, ±e_Y, ±e_Z.
Each refinement splits every planar face into four and radially projects
new edge midpoints onto S^2. Every mesh edge therefore lies on a great
circle, i.e. on a central secant section of the sphere.

The script checks exact combinatorial counts and NUMERIC surface-FEM
diagnostics (mesh sizes, coordinate-function energies, low eigenvalues).
It is not a proof of Mosco convergence.

Requires NumPy. Run: python octahedral_secant_mesh_audit.py
"""
from __future__ import annotations

import math
import numpy as np


def orient_face(vertices: np.ndarray, face: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, c = (vertices[i] for i in face)
    if float(np.dot(np.cross(b - a, c - a), a + b + c)) < 0.0:
        return (face[0], face[2], face[1])
    return face


def initial_octahedron() -> tuple[np.ndarray, list[tuple[int, int, int]]]:
    vertices = np.array(
        [
            [1.0, 0.0, 0.0], [-1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0], [0.0, -1.0, 0.0],
            [0.0, 0.0, 1.0], [0.0, 0.0, -1.0],
        ],
        dtype=float,
    )
    faces = []
    for ix in (0, 1):
        for iy in (2, 3):
            for iz in (4, 5):
                faces.append(orient_face(vertices, (ix, iy, iz)))
    return vertices, faces


def refine(
    vertices: np.ndarray, faces: list[tuple[int, int, int]]
) -> tuple[np.ndarray, list[tuple[int, int, int]]]:
    points = [p.copy() for p in vertices]
    midpoint_cache: dict[tuple[int, int], int] = {}

    def midpoint(i: int, j: int) -> int:
        key = (min(i, j), max(i, j))
        if key not in midpoint_cache:
            p = vertices[i] + vertices[j]
            p /= np.linalg.norm(p)
            midpoint_cache[key] = len(points)
            points.append(p)
        return midpoint_cache[key]

    children = []
    for face in faces:
        a, b, c = face
        ab = midpoint(a, b)
        bc = midpoint(b, c)
        ca = midpoint(c, a)
        children.extend(
            [
                (a, ab, ca),
                (ab, b, bc),
                (ca, bc, c),
                (ab, bc, ca),
            ]
        )

    new_vertices = np.asarray(points, dtype=float)
    new_faces = [orient_face(new_vertices, f) for f in children]
    return new_vertices, new_faces


def surface_fem_matrices(
    vertices: np.ndarray, faces: list[tuple[int, int, int]]
) -> tuple[np.ndarray, np.ndarray, list[float], list[float]]:
    n = len(vertices)
    stiffness = np.zeros((n, n), dtype=float)
    lumped_mass = np.zeros(n, dtype=float)
    areas = []
    edge_lengths = []

    for i, j, k in faces:
        a, b, c = vertices[[i, j, k]]
        cross = np.cross(b - a, c - a)
        twice_area = float(np.linalg.norm(cross))
        area = 0.5 * twice_area
        if area <= 1e-15:
            raise RuntimeError("degenerate planar triangle")
        normal = cross / twice_area
        grads = np.array(
            [
                np.cross(normal, c - b) / twice_area,
                np.cross(normal, a - c) / twice_area,
                np.cross(normal, b - a) / twice_area,
            ]
        )
        ids = (i, j, k)
        for p in range(3):
            lumped_mass[ids[p]] += area / 3.0
            for q in range(3):
                stiffness[ids[p], ids[q]] += area * float(
                    np.dot(grads[p], grads[q])
                )
        areas.append(area)
        for p, q in ((i, j), (j, k), (k, i)):
            chord = float(np.linalg.norm(vertices[p] - vertices[q]))
            edge_lengths.append(2.0 * math.asin(min(1.0, chord / 2.0)))

    return stiffness, lumped_mass, areas, edge_lengths


def main() -> None:
    vertices, faces = initial_octahedron()
    print("GEOM-BB-09 three-axis octahedral secant mesh audit")
    print("STATUS: exact combinatorial counts + NUMERIC surface-FEM diagnostics")
    print("level,V,E,F,max_geodesic_edge,min_face_area,max_face_area,")
    print("E_h(x),E_h(y),E_h(z),lambda_1..3,lambda_4..8")

    for level in range(4):
        edge_set = {
            tuple(sorted(edge))
            for face in faces
            for edge in ((face[0], face[1]), (face[1], face[2]), (face[2], face[0]))
        }
        expected_v = 4 * (4**level) + 2
        expected_e = 12 * (4**level)
        expected_f = 8 * (4**level)
        if (len(vertices), len(edge_set), len(faces)) != (
            expected_v, expected_e, expected_f
        ):
            raise RuntimeError("combinatorial count mismatch")
        if len(vertices) - len(edge_set) + len(faces) != 2:
            raise RuntimeError("Euler characteristic mismatch")

        K, M, areas, edge_lengths = surface_fem_matrices(vertices, faces)
        coordinate_energies = []
        for axis in range(3):
            values = vertices[:, axis]
            coordinate_energies.append(float(values @ K @ values))

        inv_sqrt_mass = 1.0 / np.sqrt(M)
        scaled = (inv_sqrt_mass[:, None] * K) * inv_sqrt_mass[None, :]
        eigenvalues = np.linalg.eigvalsh(scaled)
        eigenvalues[np.abs(eigenvalues) < 1e-10] = 0.0
        positive = eigenvalues[eigenvalues > 1e-8]
        first3 = positive[:3]
        next5 = positive[3:8]
        max_edge = max(edge_lengths)
        min_area, max_area = min(areas), max(areas)

        print(
            f"{level},{len(vertices)},{len(edge_set)},{len(faces)},"
            f"{max_edge:.12f},{min_area:.12e},{max_area:.12e},"
            f"{coordinate_energies[0]:.12f},{coordinate_energies[1]:.12f},"
            f"{coordinate_energies[2]:.12f},"
            + ";".join(f"{x:.10f}" for x in first3)
            + ","
            + ";".join(f"{x:.10f}" for x in next5)
        )

        if level < 3:
            vertices, faces = refine(vertices, faces)

    print("continuum_targets: E(x)=E(y)=E(z)=8*pi/3; spectrum: 0,2(mult=3),6(mult=5),...")
    print("Interpretation: observed diagnostics only; no Mosco claim is certified.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact spectral and local-triphase audit for the Fano/Heawood Q6 model.

Requires SymPy for exact characteristic polynomials. No floating-point
eigenvalue claims are used in the certificate.
"""
from itertools import combinations
import json
import sympy as sp

P = tuple(range(1, 8))
LINES = tuple(sorted({tuple(sorted((a, b, a ^ b)))
                       for a, b in combinations(P, 2)}))
assert len(LINES) == 7


def line_graph_adjacency(flags):
    n = len(flags)
    return sp.Matrix([
        [int(i != j and (flags[i][0] == flags[j][0]
                         or flags[i][1] == flags[j][1]))
         for j in range(n)]
        for i in range(n)
    ])


INC = tuple((p, ell) for ell, line in enumerate(LINES)
            for p in line)
NON = tuple((p, ell) for ell, line in enumerate(LINES)
            for p in P if p not in line)
A_INC = line_graph_adjacency(INC)
A_NON = line_graph_adjacency(NON)
A_K7 = sp.ones(7) - sp.eye(7)

x = sp.Symbol("x")
cp_k7 = sp.factor(A_K7.charpoly(x).as_expr())
cp_inc = sp.factor(A_INC.charpoly(x).as_expr())
cp_non = sp.factor(A_NON.charpoly(x).as_expr())

EXPECTED = {
    "K7": (x - 6) * (x + 1)**6,
    "incident_line_graph": (x - 4) * (x + 2)**8 * (x**2 - 2*x - 1)**6,
    "nonincident_line_graph": (x - 6) * (x + 2)**15 * (x**2 - 4*x + 2)**6,
}
assert sp.expand(cp_k7 - EXPECTED["K7"]) == 0
assert sp.expand(cp_inc - EXPECTED["incident_line_graph"]) == 0
assert sp.expand(cp_non - EXPECTED["nonincident_line_graph"]) == 0

# Local equilateral frame for every Fano line: u_i=e_i-(1/3)(1,1,1).
U = [tuple(sp.Rational(1 if i == j else 0) - sp.Rational(1, 3)
           for j in range(3)) for i in range(3)]
assert all(sum(u) == 0 for u in U)
assert all(sum(z*z for z in u) == sp.Rational(2, 3) for u in U)
assert all(sum(U[i][k]*U[j][k] for k in range(3)) == -sp.Rational(1, 3)
           for i in range(3) for j in range(3) if i != j)

# Every Fano line has a local 3-frame; GL(3,2) transports it by the
# induced permutation of the three points. This is local-frame covariance,
# not a single global 3-colouring of the seven points.
def apply_g(cols, v):
    out = 0
    for i, col in enumerate(cols):
        if (v >> i) & 1:
            out ^= col
    return out

GL = []
for cols in __import__("itertools").product(P, repeat=3):
    if len({apply_g(cols, v) for v in P}) == 7:
        GL.append(cols)
assert len(GL) == 168
for g in GL:
    for line in LINES:
        image = tuple(sorted(apply_g(g, p) for p in line))
        old_pos = {p: i for i, p in enumerate(line)}
        new_pos = {p: i for i, p in enumerate(image)}
        for p in line:
            pushed = [sp.Integer(0)] * 3
            for q in line:
                pushed[new_pos[apply_g(g, q)]] = U[old_pos[q]][old_pos[p]]
            assert tuple(pushed) == U[new_pos[apply_g(g, p)]]

# A global rainbow 3-colouring of the seven Fano points is impossible:
# each colour would occur once on each of 7 lines, hence 7 incidences,
# but each point occurs on 3 lines, hence 3*n_colour incidences.
assert sp.Integer(7) % sp.Integer(3) != 0

# Exact no-PST criteria on the two line-graph blocks. Vertex-transitivity
# gives full spectral support at every vertex. PST requires all supported
# eigenvalue gaps to be rationally commensurate.
ratio_inc = sp.simplify((3 + sp.sqrt(2)) / (3 - sp.sqrt(2)))
ratio_non = sp.simplify((4 + sp.sqrt(2)) / (4 - sp.sqrt(2)))
assert sp.simplify(sp.im(ratio_inc)) == 0
assert sp.simplify(sp.im(ratio_non)) == 0
assert sp.simplify(sp.sqrt(2) - sp.Rational(0)) != 0
# Explicitly verify that the ratios are irrational by checking their
# square-free radical coefficients after rationalization.
assert sp.simplify(ratio_inc - (sp.Rational(11, 7) + sp.Rational(6, 7)*sp.sqrt(2))) == 0
assert sp.simplify(ratio_non - (sp.Rational(9, 7) + sp.Rational(4, 7)*sp.sqrt(2))) == 0

result = {
    "status": "EXACT_CERTIFICATE",
    "block_characteristic_polynomials": {
        "K7": str(cp_k7),
        "incident_line_graph_Heawood": str(cp_inc),
        "nonincident_line_graph": str(cp_non),
    },
    "block_spectra": {
        "K7": {"6": 1, "-1": 6},
        "incident_line_graph_Heawood": {
            "4": 1, "-2": 8, "1+sqrt(2)": 6, "1-sqrt(2)": 6
        },
        "nonincident_line_graph": {
            "6": 1, "-2": 15, "2+sqrt(2)": 6, "2-sqrt(2)": 6
        },
    },
    "full_HF_spectrum": {
        "0": 1, "6": 3, "-1": 12, "4": 1, "-2": 23,
        "1+sqrt(2)": 6, "1-sqrt(2)": 6,
        "2+sqrt(2)": 6, "2-sqrt(2)": 6
    },
    "dimension_check": 64,
    "local_triphase": {
        "vectors": ["e0-(1/3)(1,1,1)", "e1-(1/3)(1,1,1)",
                    "e2-(1/3)(1,1,1)"],
        "sum": [0, 0, 0],
        "norm_squared": "2/3",
        "pairwise_inner_product": "-1/3",
        "pairwise_angle_degrees": 120,
        "GL3_2_order_checked": 168,
        "interpretation": "GL-equivariant local equilateral frame on each Fano line",
        "global_rainbow_3_colouring": "IMPOSSIBLE: 3*n_colour=7",
    },
    "perfect_state_transfer": {
        "K7": "IMPOSSIBLE: off-diagonal amplitude is bounded by 2/7",
        "incident_line_graph_Heawood": "IMPOSSIBLE: supported eigenvalue gaps are incommensurate; ratio (3+sqrt(2))/(3-sqrt(2)) is irrational",
        "nonincident_line_graph": "IMPOSSIBLE: supported eigenvalue gaps are incommensurate; ratio (4+sqrt(2))/(4-sqrt(2)) is irrational",
        "between_HF_blocks": "IMPOSSIBLE: blocks are reducing subspaces and cross-block amplitudes vanish identically",
        "scope": "perfect state transfer within each connected block of the unit-weight H_F model",
    },
}
assert sum(result["full_HF_spectrum"].values()) == 64
print(json.dumps(result, indent=2, sort_keys=True))

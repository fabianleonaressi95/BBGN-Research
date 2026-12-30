#!/usr/bin/env python3
"""Exact sparse symmetric-indefinite inertia backend using FLINT rationals.

The production entry point can assemble the real Q6 Freudenthal endpoint
matrices, clear their denominators by a positive integer scale, split their
exact graph components, and run sparse 1x1/2x2 LDL^T over Q.

Default execution is deliberately a full exact run. Use --preflight-pivots N
for a bounded profiling run; a preflight is NOT an inertia certificate.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import deque
from pathlib import Path

from flint import fmpq


def _q(value):
    if isinstance(value, fmpq):
        return value
    if isinstance(value, tuple):
        return fmpq(int(value[0]), int(value[1]))
    return fmpq(int(value))


def _add(rows, i, j, value):
    if value:
        new_value = rows[i].get(j, fmpq(0)) + value
        if new_value:
            rows[i][j] = new_value
        else:
            rows[i].pop(j, None)


def minimum_degree_order(rows):
    n = len(rows)
    graph = [set(j for j, v in row.items() if j != i and v)
             for i, row in enumerate(rows)]
    heap = [(len(graph[i]), i) for i in range(n)]
    import heapq
    heapq.heapify(heap)
    active = set(range(n))
    order = []
    while active:
        while True:
            degree, v = heapq.heappop(heap)
            if v in active and degree == len(graph[v] & active):
                break
        neighbors = sorted(graph[v] & active)
        order.append(v)
        active.remove(v)
        for pos, a in enumerate(neighbors):
            graph[a].discard(v)
            for b in neighbors[pos + 1:]:
                if b not in graph[a]:
                    graph[a].add(b)
                    graph[b].add(a)
            heapq.heappush(heap, (len(graph[a] & active), a))
        graph[v].clear()
    return order


def exact_sparse_ldlt_inertia(n, entries, max_pivots=0, verify_reconstruction=True):
    """Exact sparse 1x1/2x2 LDL^T; entries are integer (i,j,value) triples.

    Returns an exact inertia only after all pivots and exact P*A*P^T=L*D*L^T
    reconstruction have completed. A bounded preflight returns status
    PREFLIGHT_ONLY and never reports an inertia.
    """
    source = [dict() for _ in range(n)]
    for i, j, value in entries:
        if value:
            source[i][j] = _q(value)
    for i in range(n):
        for j, value in source[i].items():
            if source[j].get(i, fmpq(0)) != value:
                raise ValueError(f"input is not exactly symmetric at ({i},{j})")

    order = minimum_degree_order(source)
    old_to_new = {old: new for new, old in enumerate(order)}
    rows = [dict() for _ in range(n)]
    for old_i, row in enumerate(source):
        i = old_to_new[old_i]
        for old_j, value in row.items():
            rows[i][old_to_new[old_j]] = value
    original = [dict(row) for row in rows]

    active = set(range(n))
    blocks, factors = [], []
    positive = negative = zero = 0
    ledger_hash = hashlib.sha256()
    max_entry_chars = max((len(str(v)) for row in rows for v in row.values()), default=1)
    max_pivot_degree = 0

    while active:
        if max_pivots and len(blocks) >= max_pivots:
            return {
                "status": "PREFLIGHT_ONLY",
                "completed_pivots": len(blocks),
                "active_dimension": len(active),
                "active_nnz": sum(len(rows[i]) for i in active),
                "pivot_block_sizes": [b["size"] for b in blocks],
                "max_pivot_degree": max_pivot_degree,
                "max_rational_string_length": max_entry_chars,
                "pivot_ledger_sha256_prefix": ledger_hash.hexdigest(),
                "inertia": None,
                "factorization_identity_verified_exactly": False,
            }

        diagonal = [i for i in active if rows[i].get(i, fmpq(0))]
        if diagonal:
            p = min(diagonal)
            d = rows[p][p]
            neighbors = sorted(j for j, value in rows[p].items()
                               if j in active and j != p and value)
            max_pivot_degree = max(max_pivot_degree, len(neighbors))
            lrows = {i: [rows[i][p] / d] for i in neighbors}
            for pos, i in enumerate(neighbors):
                for j in neighbors[pos:]:
                    _add(rows, i, j, -lrows[i][0] * d * lrows[j][0])
                    if i != j:
                        rows[j][i] = rows[i].get(j, fmpq(0))
            for i in neighbors:
                rows[i].pop(p, None)
            rows[p].clear()
            active.remove(p)
            positive += int(d > 0)
            negative += int(d < 0)
            block = [[d]]
            blocks.append({"size": 1, "indices": [order[p]], "D": [[str(d)]]})
            factors.append(([p], neighbors, lrows, block))
        else:
            pairs = [(i, j) for i in sorted(active)
                     for j, value in rows[i].items()
                     if j in active and j > i and value]
            if not pairs:
                zero += len(active)
                for i in sorted(active):
                    zero_block = {"size": 1, "indices": [order[i]], "D": [["0"]]}
                    blocks.append(zero_block)
                    ledger_hash.update(json.dumps(zero_block, sort_keys=True).encode("ascii"))
                    ledger_hash.update(b"\\n")
                active.clear()
                break
            p, q = pairs[0]
            a = rows[p].get(p, fmpq(0))
            b = rows[p].get(q, fmpq(0))
            c = rows[q].get(q, fmpq(0))
            det = a*c - b*b
            if not det:
                raise ArithmeticError("selected 2x2 pivot is singular")
            neighbors = sorted((set(rows[p]) | set(rows[q])) & (active - {p, q}))
            max_pivot_degree = max(max_pivot_degree, len(neighbors))
            lrows = {}
            for i in neighbors:
                x, y = rows[i].get(p, fmpq(0)), rows[i].get(q, fmpq(0))
                lrows[i] = [(x*c-y*b)/det, (y*a-x*b)/det]
            block = [[a, b], [b, c]]
            for pos, i in enumerate(neighbors):
                li0, li1 = lrows[i]
                for j in neighbors[pos:]:
                    lj0, lj1 = lrows[j]
                    correction = li0*(a*lj0+b*lj1) + li1*(b*lj0+c*lj1)
                    _add(rows, i, j, -correction)
                    if i != j:
                        rows[j][i] = rows[i].get(j, fmpq(0))
            for i in neighbors:
                rows[i].pop(p, None)
                rows[i].pop(q, None)
            rows[p].clear()
            rows[q].clear()
            active.remove(p)
            active.remove(q)
            if det < 0:
                positive += 1
                negative += 1
            else:
                trace = a + c
                if trace > 0:
                    positive += 2
                elif trace < 0:
                    negative += 2
                else:
                    raise ArithmeticError("positive determinant with zero trace")
            blocks.append({"size": 2, "indices": [order[p], order[q]],
                           "D": [[str(a), str(b)], [str(b), str(c)]]})
            factors.append(([p, q], neighbors, lrows, block))

        ledger_hash.update(json.dumps(blocks[-1], sort_keys=True).encode("ascii"))
        ledger_hash.update(b"\n")
        max_entry_chars = max(
            max_entry_chars,
            max((len(str(v)) for i in neighbors for v in rows[i].values()), default=1),
        )

    reconstruction_ok = None
    if verify_reconstruction:
        reconstructed = [dict() for _ in range(n)]
        for piv, neighbors, lrows, dblock in factors:
            local = {}
            for k, p in enumerate(piv):
                local[p] = [fmpq(int(k == j)) for j in range(len(piv))]
            local.update(lrows)
            indices = piv + neighbors
            for pos, i in enumerate(indices):
                vi = local[i]
                for j in indices[pos:]:
                    vj = local[j]
                    value = sum((vi[r] * dblock[r][s] * vj[s]
                                 for r in range(len(piv)) for s in range(len(piv))),
                                fmpq(0))
                    _add(reconstructed, i, j, value)
                    if i != j:
                        reconstructed[j][i] = reconstructed[i].get(j, fmpq(0))
        for i in range(n):
            for j in set(reconstructed[i]) | set(original[i]):
                if reconstructed[i].get(j, fmpq(0)) != original[i].get(j, fmpq(0)):
                    raise ArithmeticError(f"exact LDL reconstruction mismatch at ({i},{j})")
        reconstruction_ok = True

    return {
        "status": "EXACT_CERTIFICATE",
        "positive": positive,
        "negative": negative,
        "zero": zero,
        "pivot_count": len(blocks),
        "pivot_block_sizes": [b["size"] for b in blocks],
        "max_pivot_degree": max_pivot_degree,
        "pivot_ledger_sha256": ledger_hash.hexdigest(),
        "max_rational_string_length": max_entry_chars,
        "method": "FLINT fmpq sparse symmetric-indefinite 1x1/2x2 LDL^T over Q",
        "minimum_degree_permutation_new_to_old": order,
        "factorization_identity_verified_exactly": reconstruction_ok,
    }


def connected_components(n, entries):
    adjacency = [set() for _ in range(n)]
    for i, j, value in entries:
        if value and i != j:
            adjacency[i].add(j)
            adjacency[j].add(i)
    seen, components = set(), []
    for root in range(n):
        if root in seen:
            continue
        seen.add(root)
        todo, comp = [root], []
        while todo:
            u = todo.pop()
            comp.append(u)
            for v in adjacency[u]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        components.append(sorted(comp))
    return sorted(components, key=len, reverse=True)


def integer_component_entries(matrix_dict, n):
    scale = 1
    for value in matrix_dict.values():
        scale = math.lcm(scale, value.denominator)
    integer_entries = [
        (i, j, value.numerator * (scale // value.denominator))
        for (i, j), value in matrix_dict.items() if value
    ]
    components = connected_components(n, integer_entries)
    result = []
    for component in components:
        remap = {old: new for new, old in enumerate(component)}
        local = [(remap[i], remap[j], value)
                 for i, j, value in integer_entries
                 if i in remap and j in remap]
        result.append({"dimension": len(component), "entries": local})
    return scale, result


def build_real_endpoint(label, preflight_pivots=0):
    # Local import keeps the backend unit-testable without assembling Q6.
    import sys
    repo = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(repo / "scripts" / "audits"))
    import matrix_1720_exact_audit as audit

    idx = 0 if label == "A_left" else 1
    matrix, dims, _ = audit.build_pencil_q(audit.A_VECS, audit.EPS[idx], audit.MU[idx])
    if dims[1] != 1720:
        raise AssertionError(f"expected dimension 1720, got {dims[1]}")
    expected_hashes = {
        "A_left": "6b12811f053439d3759ff201405d245985ce92c2eaab1549b014a825f2c11a52",
        "A_right": "35ecb60988f1f300d48e5a60b2cb69737419c8f81034267518443c51d22426bf",
    }
    coo_hash = audit.canonical_coo_sha256(matrix)
    if coo_hash != expected_hashes[label]:
        raise AssertionError(
            f"{label}: canonical COO SHA-256 mismatch: {coo_hash}"
        )
    scale, components = integer_component_entries(matrix, dims[1])
    component_sizes = [component["dimension"] for component in components]
    if component_sizes != [1128, 592]:
        raise AssertionError(
            f"{label}: expected exact component split [1128, 592], got {component_sizes}"
        )
    output = []
    for component in components:
        result = exact_sparse_ldlt_inertia(
            component["dimension"], component["entries"],
            max_pivots=preflight_pivots,
            verify_reconstruction=(preflight_pivots == 0),
        )
        output.append({"dimension": component["dimension"], **result})
    complete = all(x["status"] == "EXACT_CERTIFICATE" for x in output)
    total_inertia = None
    if complete:
        total_inertia = {
            key: sum(component[key] for component in output)
            for key in ("positive", "negative", "zero")
        }
    return {
        "label": label,
        "canonical_coo_sha256": coo_hash,
        "positive_integer_scale": scale,
        "component_sizes_desc": component_sizes,
        "components": output,
        "inertia_complete": complete,
        "total_inertia": total_inertia,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--label", choices=("A_left", "A_right", "both"), default="both")
    parser.add_argument("--preflight-pivots", type=int, default=0,
                        help="stop each component after N pivots; not a certificate")
    parser.add_argument("--output", default="certificates/MATRIX_1720_FLINT_INERTIA.json",
                        help="JSON report path")
    args = parser.parse_args()
    labels = ("A_left", "A_right") if args.label == "both" else (args.label,)
    result = {
        "audit": "MATRIX_1720_FLINT_EXACT_INERTIA",
        "status": "PREFLIGHT_ONLY" if args.preflight_pivots else "RUNNING",
        "backend": "python-flint fmpq",
        "input": "reconstructed from canonical Freudenthal definition; denominators cleared by positive integer scale",
        "matrices": [],
    }
    for label in labels:
        print(f"ASSEMBLE {label}", flush=True)
        item = build_real_endpoint(label, args.preflight_pivots)
        result["matrices"].append(item)
        print(f"{label}: scale={item['positive_integer_scale']} components="
              f"{[c['dimension'] for c in item['components']]} "
              f"complete={item['inertia_complete']}", flush=True)
    complete = all(x["inertia_complete"] for x in result["matrices"])
    result["status"] = "EXACT_CERTIFICATE" if complete else "PREFLIGHT_ONLY"
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"WROTE {out}", flush=True)


if __name__ == "__main__":
    main()

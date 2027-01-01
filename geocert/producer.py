"""Certificate producer. Verification is implemented independently in verify.py."""
from fractions import Fraction
import hashlib
import json

SCHEMA = "geocert.input.v1"
CERT_SCHEMA = "geocert.certificate.v1"


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def load_and_validate(data):
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        raise ValueError("unsupported input schema")
    domain = data.get("coefficient_domain")
    if domain not in ("Q", "GF2"):
        raise ValueError("coefficient_domain must be Q or GF2")
    groups = data.get("groups")
    boundaries = data.get("boundaries")
    if not isinstance(groups, dict) or not isinstance(boundaries, dict):
        raise ValueError("groups and boundaries must be objects")
    dims = {}
    for key, value in groups.items():
        if not key.isdigit() or not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ValueError("group dimensions require nonnegative integer degrees and dimensions")
        dims[int(key)] = value
    if not dims or set(dims) != set(range(max(dims) + 1)):
        raise ValueError("group degrees must be contiguous from zero")
    expected = {str(k) for k in range(1, max(dims) + 1)}
    if set(boundaries) != expected:
        raise ValueError("one boundary matrix is required for every positive degree")
    matrices = {}
    for k in range(1, max(dims) + 1):
        matrix = boundaries[str(k)]
        if not isinstance(matrix, list) or len(matrix) != dims[k - 1]:
            raise ValueError(f"D_{k} must have {dims[k-1]} rows")
        if any(not isinstance(row, list) or len(row) != dims[k] for row in matrix):
            raise ValueError(f"D_{k} must have {dims[k]} columns")
        if any(not isinstance(x, int) or isinstance(x, bool) for row in matrix for x in row):
            raise ValueError("matrix entries must be integers")
        matrices[k] = matrix
    return domain, dims, matrices


def rank_q(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]
        a[r] = [x / p for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                f = a[i][c]
                a[i] = [x - f*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r


def rank_gf2(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[x & 1 for x in row] for row in matrix]
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(m):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r


def compose_is_zero(left, right, domain):
    rows, inner, cols = len(left), (len(left[0]) if left else 0), (len(right[0]) if right else 0)
    if inner != len(right):
        raise ValueError("incompatible boundary matrix dimensions")
    for i in range(rows):
        for j in range(cols):
            value = sum(left[i][k] * right[k][j] for k in range(inner))
            if (value & 1) if domain == "GF2" else value != 0:
                return False
    return True


def produce(data):
    domain, dims, matrices = load_and_validate(data)
    ranks = {k: (rank_q(m) if domain == "Q" else rank_gf2(m)) for k, m in matrices.items()}
    chain_checks = {}
    for k in range(2, max(dims) + 1):
        chain_checks[str(k)] = compose_is_zero(matrices[k-1], matrices[k], domain)
    betti = {}
    for k in range(max(dims) + 1):
        incoming = ranks.get(k + 1, 0)
        outgoing = ranks.get(k, 0)
        betti[str(k)] = dims[k] - incoming - outgoing
    return {
        "schema": CERT_SCHEMA,
        "input_sha256": hashlib.sha256(canonical_bytes(data)).hexdigest(),
        "coefficient_domain": domain,
        "group_dimensions": {str(k): dims[k] for k in sorted(dims)},
        "boundary_ranks": {str(k): ranks[k] for k in sorted(ranks)},
        "chain_checks": chain_checks,
        "betti_numbers": betti,
    }


def main():
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description="Produce a GeoCert exact certificate")
    parser.add_argument("input")
    parser.add_argument("-o", "--output", required=True)
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    cert = produce(data)
    Path(args.output).write_text(json.dumps(cert, indent=2, sort_keys=True) + "\\n", encoding="utf-8")
    print(json.dumps(cert, sort_keys=True))

if __name__ == "__main__":
    main()

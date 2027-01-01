"""Independent certificate verifier; deliberately does not import producer.py."""
from fractions import Fraction
import hashlib
import json


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _rank(matrix, field):
    if not matrix or not matrix[0]:
        return 0
    if field == "Q":
        a = [[Fraction(v) for v in row] for row in matrix]
    elif field == "GF2":
        a = [[int(v) % 2 for v in row] for row in matrix]
    else:
        raise ValueError("unsupported coefficient domain")
    m, n, rank = len(a), len(a[0]), 0
    for col in range(n):
        pivot = None
        for row in range(rank, m):
            if a[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        if field == "Q":
            divisor = a[rank][col]
            a[rank] = [entry / divisor for entry in a[rank]]
            for row in range(m):
                if row != rank:
                    factor = a[row][col]
                    if factor:
                        a[row] = [x - factor*y for x, y in zip(a[row], a[rank])]
        else:
            for row in range(m):
                if row != rank and a[row][col]:
                    a[row] = [x ^ y for x, y in zip(a[row], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def _valid_input(data):
    if not isinstance(data, dict) or data.get("schema") != "geocert.input.v1":
        return False
    field, groups, boundaries = data.get("coefficient_domain"), data.get("groups"), data.get("boundaries")
    if field not in ("Q", "GF2") or not isinstance(groups, dict) or not isinstance(boundaries, dict) or not groups:
        return False
    try:
        degrees = {int(k): v for k, v in groups.items() if str(int(k)) == k}
    except (TypeError, ValueError):
        return False
    if len(degrees) != len(groups) or set(degrees) != set(range(max(degrees)+1)):
        return False
    if any(not isinstance(v, int) or isinstance(v, bool) or v < 0 for v in degrees.values()):
        return False
    if set(boundaries) != {str(k) for k in range(1, max(degrees)+1)}:
        return False
    for k in range(1, max(degrees)+1):
        mat = boundaries[str(k)]
        if not isinstance(mat, list) or len(mat) != degrees[k-1]:
            return False
        if any(not isinstance(row, list) or len(row) != degrees[k] for row in mat):
            return False
        if any(not isinstance(x, int) or isinstance(x, bool) for row in mat for x in row):
            return False
    return True


def verify(data, cert):
    if not _valid_input(data) or not isinstance(cert, dict):
        return False
    if cert.get("schema") != "geocert.certificate.v1":
        return False
    field, groups, boundaries = data["coefficient_domain"], data["groups"], data["boundaries"]
    if cert.get("coefficient_domain") != field:
        return False
    digest = hashlib.sha256(_canonical(data)).hexdigest()
    if cert.get("input_sha256") != digest:
        return False
    dimensions = {str(k): groups[str(k)] for k in range(len(groups))}
    if cert.get("group_dimensions") != dimensions:
        return False
    ranks = {str(k): _rank(boundaries[str(k)], field) for k in range(1, len(groups))}
    if cert.get("boundary_ranks") != ranks:
        return False
    checks = {}
    for k in range(2, len(groups)):
        left, right = boundaries[str(k-1)], boundaries[str(k)]
        checks[str(k)] = all(
            (sum(left[i][t] * right[t][j] for t in range(len(right))) % 2 == 0)
            if field == "GF2" else
            (sum(left[i][t] * right[t][j] for t in range(len(right))) == 0)
            for i in range(len(left)) for j in range(len(right[0]) if right else 0)
        )
    if cert.get("chain_checks") != checks or not all(checks.values()):
        return False
    betti = {}
    for k in range(len(groups)):
        betti[str(k)] = groups[str(k)] - ranks.get(str(k+1), 0) - ranks.get(str(k), 0)
        if betti[str(k)] < 0:
            return False
    return cert.get("betti_numbers") == betti


def main():
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description="Independently verify a GeoCert certificate")
    parser.add_argument("input")
    parser.add_argument("certificate")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    cert = json.loads(Path(args.certificate).read_text(encoding="utf-8"))
    if not verify(data, cert):
        raise SystemExit("INVALID CERTIFICATE")
    print("VALID CERTIFICATE")

if __name__ == "__main__":
    main()

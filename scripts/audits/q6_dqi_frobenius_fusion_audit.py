#!/usr/bin/env python3
"""Exact GF(2) audit of fusing the Q6 basis conversion with Frobenius^3.

Run: python3 scripts/audits/q6_dqi_frobenius_fusion_audit.py
Standard library only. 12-bit words use bit i as the coefficient of x^i.
"""
from itertools import product

P = 0x1053  # x^12 + x^6 + x^4 + x + 1
MASK = (1 << 12) - 1
M_COLS = (
    0x001, 0x024, 0x02f, 0x039, 0x031, 0x036,
    0xd08, 0x847, 0xe3e, 0x2ad, 0xb8c, 0x074,
)

def gf_mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & (1 << 12):
            a ^= P
    return out & MASK

def gf_pow(a, n):
    out = 1
    while n:
        if n & 1:
            out = gf_mul(out, a)
        a = gf_mul(a, a)
        n >>= 1
    return out

def apply_columns(cols, x):
    out = 0
    bit = 0
    while x:
        if x & 1:
            out ^= cols[bit]
        x >>= 1
        bit += 1
    return out

def invert_columns(cols):
    # Solve B*x=e_j for each output basis vector, with B given by columns.
    rows = []
    for r in range(12):
        left = sum(((cols[c] >> r) & 1) << c for c in range(12))
        rows.append(left | (1 << (12 + r)))
    for c in range(12):
        pivot = next((r for r in range(c, 12) if (rows[r] >> c) & 1), None)
        assert pivot is not None, "coordinate basis is singular"
        rows[c], rows[pivot] = rows[pivot], rows[c]
        for r in range(12):
            if r != c and ((rows[r] >> c) & 1):
                rows[r] ^= rows[c]
    inv_rows = [row >> 12 for row in rows]
    return tuple(sum(((inv_rows[r] >> j) & 1) << r for r in range(12))
                 for j in range(12))

def gauss_jordan_cost(cols):
    # Row operations reduce the matrix to I; reverse operations synthesize it.
    rows = [sum(((cols[c] >> r) & 1) << c for c in range(12))
            for r in range(12)]
    xors = swaps = 0
    for c in range(12):
        pivot = next((r for r in range(c, 12) if (rows[r] >> c) & 1), None)
        assert pivot is not None, "matrix is singular"
        if pivot != c:
            rows[c], rows[pivot] = rows[pivot], rows[c]
            swaps += 1
        for r in range(12):
            if r != c and ((rows[r] >> c) & 1):
                rows[r] ^= rows[c]
                xors += 1
    assert rows == [1 << i for i in range(12)]
    return xors + 3 * swaps, xors, swaps

def main():
    alpha = 0x002
    beta = gf_pow(alpha, 65)
    assert beta == 0x18C
    assert gf_pow(beta, 63) == 1
    assert gf_pow(beta, 21) != 1 and gf_pow(beta, 9) != 1
    assert gf_pow(beta, 6) ^ gf_pow(beta, 5) ^ 1 == 0
    q6_basis = tuple(gf_pow(beta, i) for i in range(6)) + tuple(
        gf_mul(alpha, gf_pow(beta, i)) for i in range(6)
    )
    q6_inverse = invert_columns(q6_basis)

    def q6_to_field(x):
        return apply_columns(q6_basis, x)

    def field_to_q6(x):
        return apply_columns(q6_inverse, x)

    # F is Frobenius x -> x^2 in Q6 coordinates.
    f_cols = tuple(field_to_q6(gf_mul(q6_to_field(1 << i),
                                      q6_to_field(1 << i)))
                   for i in range(12))
    f3_cols = tuple(apply_columns(f_cols,
                                  apply_columns(f_cols,
                                                apply_columns(f_cols, 1 << i)))
                    for i in range(12))

    # M maps external nested-tower coordinates to Q6 coordinates.
    m_inv = invert_columns(M_COLS)
    fused_cols = tuple(apply_columns(f3_cols, col) for col in M_COLS)

    # Exhaustive verification: fused(x) == Frobenius^3(M(x)) for all 4096 x.
    for x in range(1 << 12):
        converted = apply_columns(M_COLS, x)
        sequential = apply_columns(f3_cols, converted)
        fused = apply_columns(fused_cols, x)
        assert fused == sequential, (x, fused, sequential)

    # Also certify M is bijective and that Frobenius^3 agrees with field x -> x^8.
    for x in range(1 << 12):
        assert apply_columns(m_inv, apply_columns(M_COLS, x)) == x
        q = x
        expected = field_to_q6(gf_pow(q6_to_field(q), 8))
        assert apply_columns(f3_cols, q) == expected

    cm = gauss_jordan_cost(M_COLS)
    cf = gauss_jordan_cost(f3_cols)
    cseq = cm[0] + cf[0]
    cfused = gauss_jordan_cost(fused_cols)
    print("GF(2^12) Frobenius^3 / Q6 basis-conversion fusion")
    print(f"beta=0x{beta:03x}; exhaustive inputs={1 << 12}")
    print(f"M:       {cm[0]} CNOT-equivalent ({cm[1]} row XOR, {cm[2]} swaps)")
    print(f"F^3:     {cf[0]} CNOT-equivalent ({cf[1]} row XOR, {cf[2]} swaps)")
    print(f"separate:{cseq} CNOT-equivalent")
    print(f"F^3 o M: {cfused[0]} CNOT-equivalent "
          f"({cfused[1]} row XOR, {cfused[2]} swaps)")
    print(f"saving:  {cseq - cfused[0]} CNOT-equivalent")
    assert cm[0] == 52
    assert cf[0] == 46
    assert cfused[0] == 55
    assert cseq - cfused[0] == 43
    print("PASS: exact 4096-input composition and field-semantic checks.")
    print("Caveat: Gauss-Jordan heuristic only; not a compiled circuit or optimum proof.")

if __name__ == "__main__":
    main()

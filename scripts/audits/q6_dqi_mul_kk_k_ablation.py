#!/usr/bin/env python3
"""Exact source-level ablation: DQI MUL_TK_K versus candidate MUL_KK_K.

Pinned upstream: MaricelPS/verifiable-quantum-compilation at
23cbf3b0ce340474866a2cd66faa0ca5ec6c8639.
No kickmix import is required. Reconstructs the public 42-AND GF(4^6)-CRT
bilinear terms and counts the exact CNOTs induced by the upstream emitters'
linear-form preparation, plus explicit basis wrappers.
"""
import random
from q6_dqi_public_tower_kickmix_basis_bridge import (
    P, gf_mul, gf_pow, mat_apply, mat_inverse, tower_data,
)

N = 12
MASK = (1 << N) - 1
UPSTREAM = "23cbf3b0ce340474866a2cd66faa0ca5ec6c8639"


def poly_mul(a, b, mod, degree):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if (a >> degree) & 1:
            a ^= mod
    return out


def mul8(a, b):
    return poly_mul(a, b, 0b1011, 3)


def trace8(x):
    x2 = mul8(x, x)
    return (x ^ x2 ^ mul8(x2, x2)) & 1


LAMBDA = next(x for x in range(1, 8) if trace8(x) == 1)


def mul64(x, y):
    x0, x1, y0, y1 = x & 7, x >> 3, y & 7, y >> 3
    p0, p1 = mul8(x0, y0), mul8(x1, y1)
    p2 = mul8(x0 ^ x1, y0 ^ y1)
    return (p0 ^ mul8(LAMBDA, p1)) | ((p2 ^ p0) << 3)


def trace64(x):
    total, cur = 0, x
    for _ in range(6):
        total ^= cur
        cur = mul64(cur, cur)
    return total


MU = next(x for x in range(1, 64) if trace64(x) == 1)


def mul4096(x, y):
    x0, x1, y0, y1 = x & 63, x >> 6, y & 63, y >> 6
    p0, p1 = mul64(x0, y0), mul64(x1, y1)
    p2 = mul64(x0 ^ x1, y0 ^ y1)
    return (p0 ^ mul64(MU, p1)) | ((p2 ^ p0) << 6)


def pow4096(x, e):
    out = 1
    while e:
        if e & 1:
            out = mul4096(out, x)
        x = mul4096(x, x)
        e >>= 1
    return out


def g4mul(a, b):
    a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
    hi = a1 & b1
    return (a0 & b0) ^ hi | (((a0 & b1) ^ (a1 & b0) ^ hi) << 1)


def solve(rows, rhs, n):
    pivots = []
    for row, value in zip(rows, rhs):
        row = int(row)
        for p, pr, pv in pivots:
            if (row >> p) & 1:
                row ^= pr
                value ^= pv
        if row:
            p = row.bit_length() - 1
            pivots.append((p, row, value))
        else:
            assert value == 0
    out = 0
    for p, row, value in reversed(pivots):
        bit = value ^ ((row & out & ~(1 << p)).bit_count() & 1)
        if bit:
            out |= 1 << p
    return out


def gf4_terms():
    order = (1 << N) - 1
    primitive = next(c for c in range(2, 1 << N)
                     if all(pow4096(c, order // p) != 1
                            for p in (3, 5, 7, 13)))
    w = pow4096(primitive, order // 3)
    assert mul4096(w, w) == (w ^ 1)
    ypowers = [1]
    for _ in range(6):
        ypowers.append(mul4096(ypowers[-1], primitive))
    basis = []
    for i in range(6):
        basis.extend((ypowers[i], mul4096(w, ypowers[i])))
    basis_inv = mat_inverse(tuple(basis))

    def coords(z):
        value = mat_apply(basis_inv, z)
        return [(value >> (2 * i)) & 3 for i in range(6)]

    def poly_eval(c, x):
        acc, power = 0, 1
        for ci in c:
            acc ^= g4mul(ci, power)
            power = g4mul(power, x)
        return acc

    def irreducible_quadratics():
        result = []
        for a in range(4):
            for b in range(1, 4):
                if all((g4mul(r, r) ^ g4mul(a, r) ^ b) != 0
                       for r in range(4)):
                    result.append((a, b))
        return result

    def residue_q(c, q):
        a, b = q
        r = list(c)
        for d in range(len(r) - 1, 1, -1):
            lead = r[d]
            if lead:
                r[d] = 0
                r[d - 1] ^= g4mul(lead, a)
                r[d - 2] ^= g4mul(lead, b)
        return r[0], r[1]

    functionals = []
    for point in (0, 1, 2, g4mul(2, 2)):
        functionals.append(lambda z, point=point:
                           poly_eval(coords(z), point))
    functionals.append(lambda z: coords(z)[5])
    for q in irreducible_quadratics()[:3]:
        functionals.extend((
            lambda z, q=q: residue_q(coords(z), q)[0],
            lambda z, q=q: residue_q(coords(z), q)[1],
            lambda z, q=q: residue_q(coords(z), q)[0] ^
                           residue_q(coords(z), q)[1],
        ))
    assert len(functionals) == 14

    forms = []
    for f in functionals:
        for selector in (0, 1, 2):
            xf = yf = 0
            for j in range(N):
                value = f(1 << j)
                bit = (value & 1) if selector == 0 else (
                    (value >> 1) & 1 if selector == 1 else
                    ((value ^ (value >> 1)) & 1))
                xf |= bit << j
                yf |= bit << j
            forms.append((xf, yf))
    assert len(forms) == 42 and all(x and y for x, y in forms)

    rng = random.Random(11)
    rows, rhs = [], []
    for _ in range(400):
        a, b = rng.randrange(1 << N), rng.randrange(1 << N)
        row = sum((((x & a).bit_count() & 1) &
                   ((y & b).bit_count() & 1)) << t
                  for t, (x, y) in enumerate(forms))
        rows.append(row)
        rhs.append(mul4096(a, b))
    outvecs = [0] * 42
    for k in range(N):
        solution = solve(rows, [(v >> k) & 1 for v in rhs], 42)
        for t in range(42):
            if (solution >> t) & 1:
                outvecs[t] |= 1 << k
    terms = tuple((x, y, out) for (x, y), out in zip(forms, outvecs))
    assert all(out for _, _, out in terms)
    return terms


def row_times_mat(row, cols):
    out = 0
    for j, col in enumerate(cols):
        if (row & col).bit_count() & 1:
            out |= 1 << j
    return out


def precompose(terms, xmap=None, ymap=None, outmap=None):
    out = []
    for xf, yf, ov in terms:
        if xmap is not None:
            xf = row_times_mat(xf, xmap)
        if ymap is not None:
            yf = row_times_mat(yf, ymap)
        if outmap is not None:
            ov = mat_apply(outmap, ov)
        out.append((xf, yf, ov))
    return tuple(out)


def eval_terms(terms, x, y):
    out = 0
    for xf, yf, ov in terms:
        if ((xf & x).bit_count() & 1) and ((yf & y).bit_count() & 1):
            out ^= ov
    return out


def cnot_program(cols):
    rows = [sum(((cols[j] >> i) & 1) << j for j in range(N))
            for i in range(N)]
    ops = []
    for c in range(N):
        if not ((rows[c] >> c) & 1):
            pivot = next(i for i in range(c + 1, N)
                         if (rows[i] >> c) & 1)
            rows[c] ^= rows[pivot]
            ops.append((pivot, c))
        for i in range(N):
            if i != c and ((rows[i] >> c) & 1):
                rows[i] ^= rows[c]
                ops.append((c, i))
    assert rows == [1 << i for i in range(N)]
    return list(reversed(ops))


def prep_cnot_cost(terms, clear=False):
    total = 0
    for xf, yf, ov in terms:
        if not ov or not xf or not yf:
            continue
        prep = 2 * ((xf.bit_count() - 1) + (yf.bit_count() - 1))
        total += prep * (ov.bit_count() if clear else 1)
    return total


def emit_compute_output_cx(terms):
    return sum(ov.bit_count() for _, _, ov in terms if ov.bit_count() > 1)


def main():
    T = tuple(tower_data())
    Tinv = mat_inverse(T)
    raw = gf4_terms()
    tk = precompose(raw, ymap=Tinv, outmap=T)          # public MUL_TK_K
    kk = precompose(raw, xmap=Tinv, ymap=Tinv, outmap=T)  # candidate MUL_KK_K

    # Exact bilinear-map identity: checking all 12x12 basis pairs suffices.
    # kickmix coordinates use the polynomial-field basis; T is the ring isomorphism.
    for i in range(1 << N):
        for j in range(1 << N):
            if i.bit_count() == 1 and j.bit_count() == 1:
                assert eval_terms(kk, i, j) == gf_mul(i, j)
                assert eval_terms(tk, mat_apply(T, i), j) == gf_mul(
                    mat_apply(T, i), j)
    rng = random.Random(20270101)
    for _ in range(4096):
        x, y = rng.randrange(1 << N), rng.randrange(1 << N)
        assert eval_terms(kk, x, y) == gf_mul(x, y)
        assert eval_terms(tk, mat_apply(T, x), y) == gf_mul(
            mat_apply(T, x), y)

    to_tower = cnot_program(Tinv)
    wrapper_pair = 2 * len(to_tower)  # _to_tower + _from_tower, per sweep
    tk_compute = prep_cnot_cost(tk) + emit_compute_output_cx(tk)
    kk_compute = prep_cnot_cost(kk) + emit_compute_output_cx(kk)
    tk_clear = prep_cnot_cost(tk, clear=True)
    kk_clear = prep_cnot_cost(kk, clear=True)

    # A forward compute sweep and its reverse measurement-uncompute sweep.
    old_total = 2 * wrapper_pair + tk_compute + tk_clear
    new_total = kk_compute + kk_clear
    print("Pinned public source:", UPSTREAM)
    print("Bilinear terms: 42 in both variants; same 42 nonlinear AND/Toffoli terms")
    print(f"TO_TOWER CNOT program: {len(to_tower)}")
    print(f"Explicit wrapper pair per sweep: {wrapper_pair}")
    print(f"MUL_TK_K compute CNOT: {tk_compute}; clear prep CNOT: {tk_clear}")
    print(f"MUL_KK_K compute CNOT: {kk_compute}; clear prep CNOT: {kk_clear}")
    print(f"Old compute+clear pair incl. two wrapper sweeps: {old_total}")
    print(f"Candidate compute+clear pair, no wrappers: {new_total}")
    print(f"Candidate delta (old-new): {old_total - new_total}")
    print("PASS: 144 basis-pair identities and 4096 seeded input pairs.")
    print("LIMIT: exact emitter-level CNOT count; not backend depth, physical qubits,")
    print("       compiled circuit, phase verifier, or end-to-end decoder result.")


if __name__ == "__main__":
    main()

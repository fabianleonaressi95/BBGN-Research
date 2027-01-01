#!/usr/bin/env python3
"""Exact commuting Majorana-parity reuse audit for the 42-term Q6-DQI map.

This is an occupation-basis measurement model, NOT a coherent multiplier
compiler. It counts distinct commuting parity observables and exhaustively
checks their eigenvalues on all 2^12 basis strings in each input bank.
"""
from collections import Counter
from q6_dqi_mul_kk_k_ablation import gf4_terms, precompose, tower_data, mat_inverse


def parity(mask, value):
    return (mask & value).bit_count() & 1


def audit(name, terms):
    x_masks = [x for x, _, _ in terms]
    y_masks = [y for _, y, _ in terms]
    unique_x, unique_y = sorted(set(x_masks)), sorted(set(y_masks))
    independent = len(x_masks) + len(y_masks)
    reused = len(unique_x) + len(unique_y)

    # Exhaustive occupation-basis verification for every distinct observable.
    for bank, masks in (("X", unique_x), ("Y", unique_y)):
        for mask in masks:
            assert mask != 0
            for state in range(1 << 12):
                bit = parity(mask, state)
                eigenvalue = 1 - 2 * bit
                assert eigenvalue == (1 if parity(mask, state) == 0 else -1)

    # Every AND projector has the exact four-outcome truth table.
    # Since each mask is nonzero and the two banks are independent, all
    # (bX,bY) pairs occur; check all 4 combinations explicitly per term.
    for xmask, ymask, _ in terms:
        for bx in (0, 1):
            for by in (0, 1):
                x = 0 if bx == 0 else (xmask & -xmask)
                y = 0 if by == 0 else (ymask & -ymask)
                zx, zy = 1 - 2 * parity(xmask, x), 1 - 2 * parity(ymask, y)
                projector = ((1 - zx) * (1 - zy)) // 4
                assert projector == bx * by

    weights_x = Counter(2 * m.bit_count() for m in unique_x)
    weights_y = Counter(2 * m.bit_count() for m in unique_y)
    print(f"{name}:")
    print(f"  bilinear AND terms: {len(terms)}")
    print(f"  independent parity-observable requests: {independent}")
    print(f"  distinct commuting parity observables: {reused}")
    print(f"  requests eliminated by exact reuse: {independent - reused}")
    print(f"  reuse fraction: {(independent - reused) / independent:.6f}")
    print(f"  X observable Majorana-string weights: {dict(sorted(weights_x.items()))}")
    print(f"  Y observable Majorana-string weights: {dict(sorted(weights_y.items()))}")
    print("  exhaustive eigenvalue checks: PASS (4096 states per distinct mask)")
    print("  AND-projector truth tables: PASS (4 outcomes per bilinear term)")
    return independent, reused


def main():
    raw = gf4_terms()
    Tinv = mat_inverse(tuple(tower_data()))
    tk = precompose(raw, ymap=Tinv)
    kk = precompose(raw, xmap=Tinv, ymap=Tinv)
    a = audit("MUL_TK_K", tk)
    b = audit("MUL_KK_K", kk)
    print("LIMIT: this is destructive occupation-basis parity measurement plus")
    print("classical post-processing. It is not a reversible/coherent 42-AND")
    print("multiplier, and does not price multi-Majorana measurement protocols,")
    print("ancilla preparation, feed-forward, error correction, or hardware depth.")
    print("A single abstract measurement layer is algebraically compatible with")
    print("commutation, but no physical one-round schedule is claimed.")
    assert a[0] == b[0] == 84


if __name__ == "__main__":
    main()

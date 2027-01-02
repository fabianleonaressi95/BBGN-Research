#!/usr/bin/env python3
"""Stratified legal-RS screening of the adjacent homogeneous pole identity.

For each fixed error weight 1..35, draw deterministic uniform distinct
positions and uniform nonzero GF(2^12) symbols, exactly matching the
conditional structure of the official sampler. This is a finite sample,
not an exhaustive proof or a claim about the full distribution.
"""
from __future__ import annotations

import random

from carry_legal_syndrome_witness import (
    initial_matrix, m12, p12, ordinary_node, homogeneous_node, pair,
)

M = 4095
ALPHA = 2
SEED = 893_117
SAMPLES_PER_WEIGHT = 4


def syndrome(errors: list[tuple[int, int]], powers: list[int]) -> list[int]:
    out = [0] * 70
    for pos, value in errors:
        for i in range(70):
            out[i] ^= m12(value, powers[((i + 1) * pos) % M])
    return out


def evaluate(A: list[list[int]], S: list[int]) -> tuple[int, int, int]:
    words = []
    for row in A:
        value = 0
        for a, s in zip(row, S):
            value ^= m12(a, s)
        words.append(value)
    for g in range(8):
        ordinary_node(g, words)
    p8, _, n8, _ = homogeneous_node(8, words)
    p9, _, _, _ = homogeneous_node(9, words)
    return p8, p9, int(pair(words[32], words[33]) == 0)


def main() -> None:
    rng = random.Random(SEED)
    A = initial_matrix()
    # In GF(2^12) with modulus 0x1053, alpha=2 has order 4095.
    assert p12(ALPHA, M) == 1
    assert all(p12(ALPHA, M // prime) != 1 for prime in (3, 5, 7, 13))
    powers = [p12(ALPHA, j) for j in range(M)]
    total = failures = 0
    by_weight: list[tuple[int, int]] = []
    for weight in range(1, 36):
        failed = 0
        for _ in range(SAMPLES_PER_WEIGHT):
            positions = rng.sample(range(M), weight)
            errors = [(j, rng.randrange(1, 4096)) for j in positions]
            S = syndrome(errors, powers)
            p8, p9, z_n8 = evaluate(A, S)
            failed += int(p8 != (p9 & z_n8))
            total += 1
        failures += failed
        by_weight.append((weight, failed))
    print("STRATIFIED LEGAL RS-SYNDROME SCREEN")
    print(f"seed={SEED}; samples_per_weight={SAMPLES_PER_WEIGHT}; total={total}")
    print("weight: failures / samples")
    for weight, failed in by_weight:
        print(f"{weight:2d}: {failed}/{SAMPLES_PER_WEIGHT}")
    print(f"TOTAL: {failures}/{total}")
    print("Interpretation: empirical conditional screen only; not exhaustive.")


if __name__ == "__main__":
    main()

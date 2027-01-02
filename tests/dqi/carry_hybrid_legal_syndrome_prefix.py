#!/usr/bin/env python3
"""Candidate-prefix arithmetic audit for the q18 hybrid CarryBank installer.

This is deliberately limited to the exact finite-field forward arithmetic:
ordinary groups 0..5, homogeneous groups 6..16. It checks the adjacent-pole
predicate needed by reverse CarryBank reconstruction for g=8..16:
P_(g-1) == P_g AND Z24(N_(g-1)).
It does NOT simulate HMR amplitudes, branch support, fused-chart phases, or the
final quantum output; those remain a separate proof obligation.
"""
from carry_legal_syndrome_witness import (
    initial_matrix, m12, ordinary_node, homogeneous_node, pair,
)


def legal_weight_one_words():
    # RS error e_0=1: all 70 syndrome symbols are exactly one.
    syndrome = [1] * 70
    words = []
    for row in initial_matrix():
        value = 0
        for a, s in zip(row, syndrome):
            value ^= m12(a, s)
        words.append(value)
    return words


def main():
    words = legal_weight_one_words()

    # Exact hybrid dispatch: ordinary 0..5, homogeneous 6..16.
    for group in range(6):
        ordinary_node(group, words)

    poles = {}
    numerators = {}
    denominators = {}
    for group in range(6, 17):
        pole, denominator, numerator, _line = homogeneous_node(group, words)
        poles[group] = pole
        numerators[group] = numerator
        denominators[group] = denominator

    # CarryBank reconstructs P_(g-1) from P_g and the zero marker N_(g-1)
    # for reverse groups g=16,...,8. Group 6 is explicitly retained.
    checks = []
    for group in range(8, 17):
        previous = group - 1
        z_marker = int(numerators[previous] == 0)
        reconstructed = poles[group] & z_marker
        checks.append((previous, group, poles[previous], poles[group],
                       z_marker, reconstructed,
                       poles[previous] == reconstructed))

    print("CANDIDATE HYBRID PREFIX — EXACT GF(2^24) ARITHMETIC")
    print("legal RS error: e_0=1, wt=1; syndrome S_i=1 for i=0..69")
    print("dispatch: ordinary groups 0..5; homogeneous groups 6..16")
    print("group | P_g | Z24(N_g) | D_g")
    for group in range(6, 17):
        print(f"{group:>5} | {poles[group]} | {int(numerators[group] == 0)}"
              f" | 0x{denominators[group]:06x}")
    print("reverse reconstruction checks: prev, next, P_prev, P_next, "
          "Z(N_prev), reconstructed, pass")
    for row in checks:
        print(*row)
    mismatches = [row for row in checks if not row[-1]]
    print(f"CHECKS={len(checks)} MISMATCHES={len(mismatches)}")
    print("MISMATCH_GROUPS=" + ",".join(str(row[0]) for row in mismatches))
    print("Scope: arithmetic predicate only; HMR branch support and final "
          "quantum-output equivalence remain OPEN.")


if __name__ == "__main__":
    main()

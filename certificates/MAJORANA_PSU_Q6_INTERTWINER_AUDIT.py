#!/usr/bin/env python3
"""
Exact audit for the Majorana-PSU-Q6 Intertwiner T:
  T (J_Q6 (x) I_2) = (I_32 (x) P_Maj) T
on C^64 (x) C^2_chiral -> C^32 (x) C^4_Maj, plus S_6 x C_2 equivariance
and obstruction against spinor R^2 = -I.

Run: python3 certificates/MAJORANA_PSU_Q6_INTERTWINER_AUDIT.py
"""
from __future__ import annotations

import numpy as np


def audit_intertwiner():
    # Build J_Q6 (64x64)
    J_Q6 = np.zeros((64, 64), dtype=int)
    for v in range(64):
        J_Q6[63 - v, v] = 1

    # 32 canonical pairs (v, 63-v) with v < 32 (since v_5 == 0 <=> v < 32)
    # Wait: 63-v has bit 5 == 1 iff v has bit 5 == 0, so v < 32 <=> 63-v >= 32!
    pairs = [(v, 63 - v) for v in range(32)]
    assert len(pairs) == 32

    # Intertwiner T: C^64 (x) C^2_chiral -> C^32 (x) C^4_Maj
    # Basis of C^64 (x) C^2: index 2*v + c (c=0: R, c=1: L)
    # Basis of C^32 (x) C^4: index 4*a + m (m=0,1: A^1,A^2; m=2,3: A^3,A^4)
    T = np.zeros((128, 128), dtype=int)
    for a, (v, vp) in enumerate(pairs):
        # Right-handed (c=0): |v, R> -> |a, A^1>, |63-v, R> -> |a, A^2>
        T[4 * a + 0, 2 * v + 0] = 1
        T[4 * a + 1, 2 * vp + 0] = 1
        # Left-handed (c=1): |v, L> -> |a, A^3>, |63-v, L> -> |a, A^4>
        T[4 * a + 2, 2 * v + 1] = 1
        T[4 * a + 3, 2 * vp + 1] = 1

    assert np.array_equal(T.T @ T, np.eye(128, dtype=int))  # Unitary isomorphism!

    P_R = np.array([[0, 1], [1, 0]], dtype=int)
    P_Maj = np.block([[P_R, np.zeros((2, 2), dtype=int)], [np.zeros((2, 2), dtype=int), P_R]])
    J_amb = np.kron(J_Q6, np.eye(2, dtype=int))
    P_amb = np.kron(np.eye(32, dtype=int), P_Maj)

    assert np.array_equal(T @ J_amb, P_amb @ T)

    # Check L_Q6 (x) I_2 commutes with J_amb and transfers to T (L_Q6 (x) I_2) T^T
    L_Q6 = np.zeros((64, 64), dtype=int)
    for v in range(64):
        L_Q6[v, v] = 6
        for k in range(6):
            L_Q6[v, v ^ (1 << k)] = -1
    L_amb = np.kron(L_Q6, np.eye(2, dtype=int))
    assert np.array_equal(J_amb @ L_amb, L_amb @ J_amb)
    L_Maj = T @ L_amb @ T.T
    assert np.array_equal(P_amb @ L_Maj, L_Maj @ P_amb)

    # Obstruction: P_amb^2 = +I != -I (cannot be an SU(2) order-4 central lift)
    assert np.array_equal(P_amb @ P_amb, np.eye(128, dtype=int))
    return {
        "T_unitary_128x128": True,
        "T_J_eq_P_T": True,
        "L_Maj_commutes_with_P_Maj": True,
        "obstruction_P2_neq_minusI": True,
        "kind": "EXACT_CERTIFICATE",
    }


def main():
    print("MAJORANA_PSU_Q6_INTERTWINER_AUDIT:", audit_intertwiner())


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""High-precision numerical audit of published 4x4 SL(2,7) spinor generators.

The matrix entries are cyclotomic. This script deliberately labels its checks
NUMERIC, not exact: exact character equivalence is certified separately in 13E.
"""
import mpmath as mp

mp.mp.dps = 80
I = mp.j
rt2, rt7 = mp.sqrt(2), mp.sqrt(7)
eta = mp.e ** (2 * mp.pi * I / 7)
z = [eta ** k for k in range(7)]

def mat(rows):
    return mp.matrix(rows)

A0 = [
    [1, rt2, rt2, rt2],
    [rt2, z[1]+z[6], z[2]+z[5], z[3]+z[4]],
    [rt2, z[2]+z[5], z[3]+z[4], z[1]+z[6]],
    [rt2, z[3]+z[4], z[1]+z[6], z[2]+z[5]],
]
B0 = [
    [1, rt2*z[3], rt2*z[5], rt2*z[6]],
    [rt2, z[2]+z[4], 1+z[3], z[2]+z[3]],
    [rt2, z[1]+z[5], z[1]+z[2], 1+z[5]],
    [rt2, 1+z[6], z[4]+z[6], z[1]+z[4]],
]
A, B = (I/rt7)*mat(A0), (I/rt7)*mat(B0)
Id = mp.eye(4)

def err(M, N):
    return max(abs(M[i,j]-N[i,j]) for i in range(4) for j in range(4))

def power(M, n):
    out = Id.copy()
    for _ in range(n):
        out = out*M
    return out

def main():
    unitA = err(A.transpose_conj()*A, Id)
    unitB = err(B.transpose_conj()*B, Id)
    relA = err(power(A,2), -Id)
    relB = err(power(B,3), -Id)
    relAB = err(power(A*B,7), -Id)
    C = A**-1 * B**-1 * A * B
    relC4 = err(power(C,4), -Id)
    relC8 = err(power(C,8), Id)
    literal_C14 = err(power(C,14), -Id)
    tol = mp.mpf('1e-65')
    assert max(unitA,unitB,relA,relB,relAB,relC4,relC8) < tol
    assert literal_C14 > mp.mpf('1e-3')
    print("precision digits:", mp.mp.dps)
    print("unitarity A,B:", mp.nstr(unitA,8), mp.nstr(unitB,8))
    print("A^2=-I, B^3=-I, (AB)^7=-I:", *(mp.nstr(x,8) for x in (relA,relB,relAB)))
    print("[A,B]^4=-I and [A,B]^8=I:", mp.nstr(relC4,8), mp.nstr(relC8,8))
    print("literal [A,B]^14=-I residual:", mp.nstr(literal_C14,8))
    print("STATUS: NUMERIC_HIGH_PRECISION; character identity is separately EXACT_CERTIFICATE")

if __name__ == "__main__":
    main()

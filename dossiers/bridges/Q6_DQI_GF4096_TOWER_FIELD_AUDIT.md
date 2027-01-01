# Q6–DQI bridge: exact tower-field audit

**Date:** 2027-01-01  
**Scope:** finite-field representation only; no claim of a better DQI decoder or lower quantum-circuit cost.

## Result

The DQI benchmark uses the field
\[
F=\mathbb F_2[\alpha]/(f(\alpha)),\qquad
f(X)=X^{12}+X^6+X^4+X+1.
\]
The Q6 additive space is \(\mathbb F_2^6\). Since \(6\mid12\), the field has a unique subfield of order 64, and the extension has degree two.

An explicit tower representation is obtained by
\[
\beta=\alpha^{65},\qquad K=\mathbb F_2(\beta),\qquad u=\alpha.
\]
The exact checks in the companion script establish:
- \(\alpha\) has multiplicative order 4095;
- \(\beta\) has multiplicative order 63;
- the minimal polynomial of \(\beta\) over \(\mathbb F_2\) is \(X^6+X^5+1\);
- every element of \(F\) has a unique representation \(a+bu\), with \(a,b\in K\);
- the relative polynomial is
\[
u^2+T u+N=0,\qquad T=\beta+\beta^2+\beta^4+\beta^5,\quad N=\beta.
\]
In the six-bit polynomial basis \((1,\beta,\ldots,\beta^5)\), these constants are \(T=\texttt{0x36}\) and \(N=\texttt{0x02}\).

## Explicit basis conversion

The following table gives the coordinates of each original polynomial-basis vector \(\alpha^i\) as \(a_i+b_i u\). Each entry is a six-bit word in the basis \((1,\beta,\ldots,\beta^5)\).

| i | a_i | b_i |
|---:|---:|---:|
| 0 | 01 | 00 |
| 1 | 00 | 01 |
| 2 | 02 | 36 |
| 3 | 0D | 0E |
| 4 | 1C | 2E |
| 5 | 3D | 2D |
| 6 | 3B | 37 |
| 7 | 0F | 01 |
| 8 | 02 | 39 |
| 9 | 13 | 1B |
| 10 | 36 | 15 |
| 11 | 2A | 13 |

Thus the change of basis is a 12-bit invertible linear map, implementable reversibly using CNOT gates. The inverse is the inverse binary matrix; it is not an irreversible encoding.

## Tower multiplication

For \(x=a+bu\) and \(y=c+du\),
\[
xy=(ac+Nbd)+(ad+bc+Tbd)u.
\]
Using characteristic two, set
\[
p=ac,\quad q=bd,\quad r=(a+b)(c+d).
\]
Then
\[
xy=(p+Nq)+(r+p+(1+T)q)u.
\]
This uses **three variable GF(64) multiplications** plus XORs and multiplications by fixed constants (linear maps over GF(2)). The script verifies this multiplication law against the original GF(4096) polynomial-basis multiplication on all 144 pairs of binary basis vectors. Since both multiplications are bilinear over GF(2), that check establishes equality for every pair of field elements.

## Evidence labels

- **EXACT_CERTIFICATE:** subfield identification, relative minimal polynomial, basis conversion, and multiplication identity.
- **OPEN:** whether this representation reduces the complete reversible DQI decoder's Toffoli count, ancilla count, depth, or official score.
- **OPEN:** whether the tower basis beats the current public DQI frontier. A recent public leaderboard discussion reports a DQI design using an additive FFT over GF(2^12), so the tower representation must be compared against that approach, not merely against naive multiplication.

## What this does and does not say about Q6

The coefficient pair \((a,b)\) consists of two six-bit vectors, so each DQI field symbol can be coordinatized by two copies of the Q6 additive space. This is an exact algebraic identification of additive groups and a useful implementation coordinate system.

It does **not** show that the DQI algorithm contains two independent logical qubits, that the Q6 logical-qubit construction is physically realized, or that a quantum error-correcting code has been obtained. It is also not a performance result.

## Reproduction

Run:

```bash
python scripts/audits/q6_dqi_gf4096_tower.py
```

The script uses only the Python standard library and prints PASS/FAIL checks. No external package, hardware, or floating-point arithmetic is used.


## Explicit isomorphism to the public nested-tower coordinates

The follow-up dossier [Q6_DQI_EXTERNAL_TOWER_BASIS_MAP.md](Q6_DQI_EXTERNAL_TOWER_BASIS_MAP.md) now fixes the public tower's deterministic generator/root convention and gives the exact 12×12 GF(2) forward and inverse matrices between its packed tower coordinates and the Q6 coordinates above. The companion standard-library audit is `scripts/audits/q6_dqi_external_tower_basis_map.py`. It checks invertibility, all 4096 coordinate images, inverse round-trips, and multiplicativity on all 144 binary basis pairs. This is a coordinate certificate only; it is not a circuit-cost or decoder-performance result.

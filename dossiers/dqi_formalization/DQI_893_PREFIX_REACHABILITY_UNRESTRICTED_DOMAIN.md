# DQI 893 — prefix reachability on the unrestricted register domain

**Status:** EXACT_CERTIFICATE on the unrestricted 70-word register domain / LEGAL-SAMPLE REACHABILITY OPEN  
**Parent:** PR #117  
**No circuit modification.**

## 1. Scope

The sequential group-7/group-8 witness is now compatible with the actual post-group-7 marker. The remaining question is whether its entrance state can be reached after groups 0–6.

This addendum proves reachability on the **unrestricted 70-word register domain** of the q18 decoder. It does not yet prove that the constructed input belongs to the competition's declared sample family.

The q18 wrapper uses groups 0–5 on the ordinary-node path, group 6 on the homogeneous path with its pole retained explicitly, and carries groups 7–16. The exact source hashes are recorded in the companion dossier and match the pinned q18 source manifest.

## 2. Triangular structure of groups 0–5

At group (g), the ordinary-node routine reads the previous heads (H_0,ldots,H_{2g-1}) as controls and updates only the current four 12-bit words, i.e. its (N_g,L_g) pair. It does not modify previous heads or future groups.

For fixed previous heads, the data transformation is a composition of:
- affine translations/shears;
- (	exttt{jet_forward}), whose classical value map is a permutation: (umapstooperatorname{inv}_0(u)), while (v) is multiplied by a nonzero factor determined by (u);
- scalings by (q_{j,g}=kappa_{lfloor j/2floor}+kappa_g);
- the paired (	exttt{inverse24_forward190}) map and its explicit reverse;
- further invertible local shears.

For (0le gle5), all required (q_{j,g}) are nonzero. Thus, for fixed earlier heads, each group map is bijective on its current (N_g,L_g) data. By triangular induction, arbitrary values of (H_0,ldots,H_{11}) can be prescribed at the exit of groups 0–5.

## 3. Exact group-6 pole construction

Choose
[
H_1=1,qquad H_j=0quad(j
e1),qquad 0le jle11.
]
For the exact q18 group-6 chain, let (D_6(N)) denote the final denominator before the pole test as a function of its initial (N_6), with initial (D=1).

The exact field calculation gives
[
D_6(0)=0x083C,qquad D_6(1)=0x008A.
]
Because the pole-relevant chain is linear-affine in (N_6),
[
D_6(N_6)=0x083C+(0x08B6)N_6.
]
The coefficient is nonzero, with inverse (0x03DE). Hence choose
[
N_6^{m in}=0x005C.
]
Then
[
D_6=0,qquad N_6^{m pre	ext{-}cswap}=0x04C2
e0.
]
Therefore (P_6=1), and the source's (operatorname{cswap}(P_6,N_6,D_6)) sets the post-swap (N_6) to zero. The normalization and following local shear preserve zero, so
[
H_{12}=N_6^{m out}=0.
]

For the (L_6) coordinate, each chain step is affine in (L_6), with nonzero linear coefficient
[
prod_{j=0}^{11}q_{j,6}=0x0D2C.
]
The paired normalization is invertible on (L_6) because the post-swap denominator is (0x04C2
e0); the following inverse24 map and local shear are also bijective. Thus there exists an (L_6^{m in}) for which
[
H_{13}=L_6^{m out}=0.
]
No special restriction on the other (H_0,ldots,H_{11}) is needed for this affine-surjectivity argument.

## 4. Completing the group-7 entrance state

The prefix groups 0–6 do not touch the future words (N_7,L_7,N_8). We may therefore set
[
N_7^{m in}=0x005A,qquad N_8^{m in}=0.
]
Together with the prescribed heads
[
H_1=1,qquad H_j=0 (j
e1),quad 0le jle13,
]
the previous sections show that the group-7 entrance state used by the sequential witness is reachable from some pre-extraction 70-word bank.

The q18 initial (70	imes70) geometry matrix has exact rank 70 over (mathbb F_{2^{12}}). Therefore every unrestricted pre-extraction 70-word bank has an (S)-register preimage.

The self-contained test rebuilds this matrix, verifies rank 70, computes the group-6 affine coefficient and checks the chosen (N_6) value exactly.

## 5. Precise conclusion

**EXACT_CERTIFICATE:** the sequential group-7/group-8 counterexample is reachable after the q18 extraction prefix on the unrestricted 70-word register domain. Thus the adjacent-pole carry identity is not valid for all possible 70-word register inputs.

**OPEN — official DQI distribution:** the verifier does not sample arbitrary 70-word syndromes. It samples an error vector e in GF(2^12)^4095 with wt(e) <= 35, draws distinct error positions uniformly and nonzero symbols uniformly, forms S=B^T e, and supplies the syndrome together with the classical measurement masks. The weight is drawn from the DQI distribution |a_e|^2, not uniformly over all 70-word register values. This proof therefore does not yet show that the constructed S is a syndrome of an allowed error vector. Under the documented DQI distribution, membership must be checked separately.

The next task is to determine the exact legal input predicate of the official verifier and test the constructed preimage against it. Do not describe the 893 circuit as universally exact.

# Q6 Fano-compatible Hamiltonian, vesica and trifase

**Status:** exact finite combinatorial construction; Euclidean vesica embedding and physical BBGN coupling remain OPEN.

## 1. Purpose

The standard cube adjacency (A(Q_6)) has exact antipodal transfer, but does not preserve the proposed (1+7+7+21+28) Fano strata. This dossier constructs a different, geometrically defined self-adjoint Hamiltonian (H_F) that does preserve them.

The state space is (mathbb C^{64}), with basis indexed by ((v,\phi)\in V\times V^*), (V=\mathbb F_2^3). The pairing is (\phi(v)\in\mathbb F_2). The five cells are:
- (0=(0,0)), size 1;
- points ((v,0)), (v\ne0), size 7;
- lines/covectors ((0,\phi)), (\phi\ne0), size 7;
- incident flags ((v,\phi)), (v,\phi\ne0), (\phi(v)=0), size 21;
- nonincident flags ((v,\phi)), (v,\phi\ne0), (\phi(v)=1), size 28.

Thus (49=21+28) is the Fano incidence/nonincidence split.

## 2. Definition of the Hamiltonian

Define a graph separately on each cell and take their disjoint union:
[
H_F=0_{\{0\}}\oplus A(K_7)_{P}\oplus A(K_7)_{L}
\oplus A(L(\mathcal H))_{I}\oplus A(L(\mathcal N))_{N}.
]
Here:
- (K_7) is the complete graph on the seven nonzero vectors or covectors;
- (\mathcal H) is the Heawood bipartite incidence graph of the Fano plane (7 points, 7 lines, 21 flags);
- (\mathcal N) is the complementary nonincidence bipartite graph (7 points, 7 lines, 28 nonincidence flags);
- (L(G)) denotes the line graph of a graph (G): two flags are adjacent exactly when they share their point endpoint or their line endpoint.

This definition uses only Fano incidence, nonincidence, and equality of endpoints. It is invariant under the diagonal action
[
(v,\phi)\mapsto(gv,\phi\circ g^{-1}),qquad g\in GL(3,2).
]
The matrix is real symmetric, hence self-adjoint. With unit edge weights it is dimensionless; a physical Hamiltonian is (\hbar J H_F), with coupling frequency (J). The five cells are invariant by construction, so ([H_F,P_C]=0) for each cell projector.

**Important qualification:** the two (K_7) blocks are a natural fully symmetric choice, but Fano incidence alone does not uniquely force them. The Hamiltonian is canonical relative to the declared relations, not claimed to be the unique BBGN Hamiltonian.

## 3. Vesica and trifase: exact combinatorial bridge

The Heawood graph has two vertex classes:
- seven Fano points;
- seven Fano lines.

Its 21 edges are precisely the incident point-line flags. This gives a two-sided incidence skeleton: two families (point-side and line-side) connected through a shared set of 21 flags. It is the natural combinatorial analogue of two lobes with an overlap region.

The Heawood graph is cubic and bipartite. Its 21 edges admit a 1-factorization into three perfect matchings. The audit gives an explicit factorization:
- phase 0: ((1,1),(2,4),(3,6),(4,2),(5,5),(6,7),(7,3)), where the second entry is the index of the ordered Fano line list;
- phases 1 and 2 alternate around the remaining 14-cycle.

Equivalently, every point-star and every line-star contains exactly one flag of each phase. If (\omega=e^{2\pi i/3}), the local phase sum is
[
1+\omega+\omega^2=0.
]
Thus the trifase is not three unrelated directions: it is a consistent 3-edge-colouring of the same incidence structure, simultaneously balanced at both Fano sides.

This is a strong discrete bridge to the existing vesica/triphase programme, but not yet a Euclidean embedding theorem. In the existing vesica construction, two overlapping disks support two equatorial bands and three cyclic labels (\theta_k=\theta_0+2\pi k/3). Here the two Fano vertex classes play the two sides, and the 21 incidence flags play the connectors; the 1-factorization supplies the three phases. A map from these flags to actual oriented points/arcs in the vesica, preserving the incidence and phase structure, remains OPEN. The oriented Cartesian frame (X=) East–West, (Y=) North–South, (Z=) Zenith–Nadir and the distinction between antipodal directions must be retained in that embedding.

## 4. Exact audit and reproduction

Run:
```bash
python3 scripts/audits/q6_fano_vesica_triphase_hamiltonian.py
```

The standard-library script checks:
- the exact (1+7+7+21+28) partition;
- the degrees (0,6,6,4,6) in the five blocks;
- real symmetry of (H_F);
- invariance under all 168 elements of (GL(3,2)) acting diagonally on (V\times V^*);
- exact zero commutator ranks for all five cell projectors;
- a 1-factorization of the Heawood graph and one flag of each phase at every point and line;
- exact trace and second spectral moment.

## 5. Relation to the standard hypercube walk

The new (H_F) is not (A(Q_6)). It is a Fano-incidence Hamiltonian on the same 64-dimensional vertex-labelled Hilbert space. The standard cube walk has exact antipodal transfer at (t=\pi/2), but mixes the Fano cells. (H_F) preserves the cells, but its transfer amplitudes are a separate problem. One must not transfer the perfect-transfer theorem from (A(Q_6)) to (H_F).

## 6. What remains OPEN

1. Determine the spectra and exact transfer amplitudes of each block of (H_F).
2. Test whether the explicit trifase colouring is equivariant under a nontrivial subgroup of (GL(3,2)), and classify its stabilizer.
3. Construct an oriented Euclidean vesica embedding of the 14 Heawood vertices and 21 flags, compatible with the existing two-band construction.
4. Derive a physically normalized Hamiltonian and only then couple the BBGN torsion/Cartan operators.
5. Compare this Hamiltonian with the standard cube adjacency, the 112 decorated Fano triples, and the prior Q6–Heawood sheaf bridge.

## 7. Epistemic classification

- **EXACT_CERTIFICATE:** finite partition, graph blocks, self-adjoint matrix, (GL(3,2)) invariance, invariant-sector commutators, and trifase edge-colouring.
- **CONDITIONAL:** interpreting (H_F) as a physical network requires a specified platform and coupling scale.
- **OPEN:** Euclidean vesica realization, full orientation-preserving trifase symmetry, BBGN torsion coupling, and perfect-transfer properties of (H_F).


## 8. CI result — PASS

GitHub Actions focused audit completed successfully on the current branch head:

- Run: [53137790282](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53137790282)
- Head SHA: `612b0afb1e29d3ed9375a8e5dcea5d25a83dde10`
- Job: `exact-audit`
- Conclusion: `success`

The executed script verified the exact cell sizes (1,7,7,21,28), real symmetry of (H_F), degree profile (0,6,6,4,6), all five exact commutator ranks equal to zero, and invariance under all 168 diagonal (GL(3,2)) transformations. It also verified the Heawood 1-factorization: 7 flags in each phase and local phase counts ((1,1,1)) at every point and every line. The exact second moment is (operatorname{tr}(H_F^2)=336).

The PR remains open and unmerged. This PASS certifies the finite combinatorial/matrix construction only. It does not certify a Euclidean vesica embedding, a physical platform, a BBGN torsion coupling, or perfect transfer under (H_F).

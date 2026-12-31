# INTEGRATED_MASTER_GEOMETRY_Q6_MAJORANA_PSU_MOBIUS

**Branch:** `research/master-q6-majorana-psu-mobius-integration` (based on `geom/mobiusons-polariton-fluids-lorentzian-tetrads` @ `02efbee`)  
**Cross-Repository Links:**
- `BBGN-Research` PR #52 (Draft, open) & Issues #53–#56 (`GEOM-BB-12`)
- `theorem` branch `research/integrated-adiprasito-giesler-kim-pellis-rizzo` @ `d5e54db984410a6ba4fd8e4abc955ce807eea6d6` (Draft PR #2009)

## 1. Inventory & Source Status
- **Recovered & Verified:** `T072`, `T077`, `T147`, `T148`, `QAT_RGS_KIRCHHOFF_FLUID_GAUGE_AUDIT.md`, `theorem/research/integrated_program/*` (Parts I–XV), `GEOM-BB-12`, `BRIDGE_03` (Kim).
- **Pending Source Recovery (`PENDING SOURCE RECOVERY`):** `DOUBLE_TORUS_NAVIER_STOKES_MODEL.md`, `INSERTO_MONOGRAFIA_NS_GAUGE.md`, `build_rgs_psu_ns_gauge_bridge.py`, `build_full_double_torus_ns.py`, raw Majorana *Research Notes* PDF pp. 73–80 (transcribed formulas preserved), and Rizzo cap-0/cap-7 $(U_e, E_e)$ tables.

## 2. Core Synthesis Without Unverified Conflation
1. **$Q_6$ Antipodal Cellular Core (`EXACT_CERTIFICATE`, `MAJORANA_Q6_EXACT_AUDIT.py`):** $c(x) = x \oplus 63$ ($32$ pairs, $0$ fixed points), signed cellular maps $J_0 B_1 = B_1 J_1$ and $J_1 B_2 = B_2 J_2$.
2. **Triangulation Stabilizer (`EXACT_CERTIFICATE`):** $240$ squares $\to 480$ triangles with exact boundary cancellation; maximal preserving subgroup of $B_6$ ($46,080$) is **$S_6 \times C_2$** ($1,440$, index $32$). No global $B_6$-equivariant diagonal exists.
3. **Majorana–$Q_6$ Intertwiner (`EXACT_CERTIFICATE`, `MAJORANA_PSU_Q6_INTERTWINER_AUDIT.py`):** Unitary $128\times 128$ map $T(J_{Q_6}\otimes I_2) = (I_{32}\otimes P_{\mathrm{Maj}})T$, natural under $S_6\times C_2$.
4. **Möbius & Spinor Periodicity (`EXACT_IDENTITY`, `MOBIUS_PSU_ANTITWIN_ORIENTABILITY_AUDIT.py`):** $\mathcal{M}_{\mathrm{PSU}}$ with transverse reversal $\ell\mapsto-\ell$ ($\det=-1$) is non-orientable; $\mathrm{Pin}^+$ lifts square to $+I$ (2-loop return), whereas $SU(2)$ central lifts square to $-I$ (4-loop / $4\pi$ spinor return).
5. **Gauge–Fluid (`EXACT_IDENTITY` / `OPEN`):** $A_0 = (v_++v_-)/2$, $S_{\rm rel} = (v_+-v_-)/2$, $\langle v_+, C_+\rangle + \langle v_-, C_-\rangle = -4\kappa|S_{\rm rel}|^2$; physical NS–gauge action remains `OPEN`.


## 3. Part XVII — Q6–Fano–Singer Literature and Compatibility Audit

Part XVII adds the critical literature review and a first exact compatibility obstruction:

- references/PART_XVII_LITERATURE_REVIEW_Q6_FANO_SINGER_MAJORANA_MOBIUS_FLUID_KERR.md — annotated sources and mathematical transfer limits for Singer/Fano, real representations, weighted Q6 spectra, DEC/FEEC, Majorana/Clifford/Pin, Möbius characteristic classes, geometric fluids, and Israel/Barrabès–Israel junctions.
- geometry/master_integration/PART_XVII_Q6_FANO_SINGER_ANISOTROPIC_MASTER_GEOMETRY.md — object-by-object architecture, equations, proof obligations, and epistemic registry.
- certificates/PART_XVII_SINGER_Q6_COMPATIBILITY_AUDIT.py — exact GF(2) audit of a Singer generator, its orbit on the seven Fano points, and the obstruction to preserving standard Q3/Q6 Hamming adjacency.

**Key mathematical correction:** the Singer action on the seven nonzero vectors of F2^3 is an action on the Fano point set. It is not automatically an automorphism of the standard cube graph. For the explicit generator S, S e3=e1+e2, so a weight-one vector is sent to a weight-two vector. The finite audit checks this obstruction exactly.

**Status boundary:** Singer/Fano and the real C7 representation are source-established; the finite adjacency obstruction is exact; a canonical Fano-to-Q6 transfer, Singer-derived six-axis metric, curved-cochain complex, physical Majorana structure, unified gauge-fluid-Cartan action, and exact rotating Möbius-Kerr junction remain OPEN or conditional as specified in the Part XVII dossiers.


## 4. Part XVII-B — Explicit Fano incidence inside Q6=V⊕V*

- geometry/master_integration/PART_XVII_B_EXPLICIT_FANO_INCIDENCE_Q6_V_DUAL.md defines the two channels as a point module V and its dual V*, with incidence φ(v)=0.
- certificates/PART_XVII_B_FANO_INCIDENCE_Q6_AUDIT.py checks the exact partition 64=1+7+7+21+28, the Fano incidence matrix N_ij from D={0,1,3}, NN^T=2I+J, |det(N)|=24, and the full contragredient GL(3,2) pairing action.
- The 49 mixed states are refined into 21 incident point-line flags and 28 nonincident pairs. Under Singer, these split into three incident and four nonincident relative orbitals, each of size seven.
- **Important:** the correct linear action on V⊕V* is (v,φ)↦(gv,g^{-T}φ), not (gv,gφ). This preserves the canonical pairing and does not imply preservation of standard Q6 Hamming adjacency.
- The dual graph of B7 is the 7-prism, whereas the Fano incidence graph is the Heawood graph. They are not isomorphic (the prism is non-bipartite and has 4-cycles; Heawood is bipartite and has no 4-cycles). This rules out the naive face/point-line incidence graph identification, not all possible B7–Q6 chain maps.

The explicit B7→Q6 chain map, transport intertwining, 64→60 reduction, and six-axis anisotropic metric remain OPEN.


## 5. Part XVII-C — Exact B7 embedding in the halved-Q6 clique complex

- geometry/master_integration/PART_XVII_C_B7_HALVED_Q6_SIMPLICIAL_EMBEDDING.md gives an explicit injective vertex map from B7 into the clique complex of the halved 6-cube (even-parity states, edges at Hamming distance 2).
- certificates/PART_XVII_C_B7_HALVED_Q6_EMBEDDING_AUDIT.py checks 9 distinct even vertices, all 21 B7 edges, all 14 triangular faces, and cancellation of the oriented fundamental 2-cycle.
- This is an exact simplicial embedding into a derived diagonal/clique complex. It is not an embedding into the standard Q6 cube graph or the unmodified cubical cell complex.
- The specified natural Singer action on V⊕V* has one fixed state, while the standard C7 rotation of B7 fixes both apices. Hence no injective C7-equivariant vertex map exists for that action.

The B7 embedding and the Part XVII-B Fano point/dual-line incidence model are not yet intertwined. Their compatibility remains OPEN.


## 6. Part XVII-D — Exact B7 chain inclusion with Fano-labelled vertices

- `geometry/master_integration/PART_XVII_D_B7_CHAIN_FANO_LABELLED_Q6.md` promotes the Part XVII-C vertex map to an explicit integral chain inclusion into the selected image subcomplex of the halved-Q6 clique complex.
- `certificates/PART_XVII_D_B7_CHAIN_FANO_LABELLED_Q6_AUDIT.py` checks the 9/21/14 source chain bases, all mapped edges and faces, exact boundary cancellation, boundary ranks 8 and 13, the fundamental 2-cycle, and the Fano (V\oplus V^*) labels of all nine image vertices.
- The image vertices carry 1 zero, 3 point-only, 3 incident-flag and 2 nonincident-mixed labels; no line-only state occurs. These are annotations, not an incidence-graph morphism.
- The chain inclusion has zero kernel in degrees 0, 1 and 2. Its source homology is ((1,0,1)). The image fundamental class is zero in ambient H2, as shown by XVII-E; its relative survival is resolved in XVII-F.
- **EXACT OBSTRUCTION:** no injective simplicial map preserving all B7 edges can land in the Heawood incidence graph, because that graph is triangle-free whereas B7 contains triangles.


## 7. Part XVII-E — Exact ambient filling of the B7 fundamental cycle

- `geometry/master_integration/PART_XVII_E_B7_FUNDAMENTAL_CYCLE_FILLING.md` records an explicit integral 3-chain supported on seven tetrahedra of the halved-Q6 clique complex.
- `certificates/PART_XVII_E_B7_FUNDAMENTAL_CYCLE_FILLING_AUDIT.py` constructs the mapped B7 fundamental 2-cycle and checks the coefficient-by-coefficient identity `boundary(T) = z` over the integers; it also checks that each tetrahedron is a 4-clique in the halved cube.
- **Consequence:** the Part XVII-D chain inclusion is injective on the selected chain groups, but the B7 fundamental class maps to zero in the homology of the full halved-Q6 clique complex. The seven-tetrahedron filling is an explicit witness.
- This does not negate the chain-level embedding. Part XVII-F identifies the seven tetrahedra as a join 3-ball and gives the corresponding relative carrier.


## 8. Part XVII-F — Relative B7 fundamental class in the join 3-ball

- `geometry/master_integration/PART_XVII_F_RELATIVE_B7_BALL_CARRIER.md` identifies the seven-tetrahedron filling as the simplicial join `[0,48]*C7`, a 3-ball whose boundary is exactly the mapped B7.
- `certificates/PART_XVII_F_RELATIVE_B7_BALL_AUDIT.py` checks the join facets, halved-Q6 clique condition, integral boundary identity, internal-face pairing, f-vector (9,22,21,7), and Euler characteristic 1.
- **PROVED (standard relative topology):** for the pair (B,∂B), the relative fundamental class generates H3(B,∂B;Z) ≅ Z; the connecting homomorphism sends it to the B7 fundamental class in H2(∂B;Z).
- Thus the absolute B7 class dies in ambient H2, while its boundary class is retained by the relative pair. Singer-equivariance, Fano-incidence morphism compatibility, and physical transport remain OPEN.


## 9. Part XVII-G — Exact Singer obstruction for the nine-vertex relative carrier

- `geometry/master_integration/PART_XVII_G_SINGER_INVARIANT_CARRIER_OBSTRUCTION.md` proves that the specified Singer (C_7) action on (V\oplus V^*) has one fixed state and nine free seven-element orbits.
- Consequently every invariant subset has cardinality (7m) or (1+7m); a nine-vertex set cannot be invariant.
- The Part XVII-F join ball has nine vertices, so it cannot be setwise Singer-invariant under this action. This strengthens the fixed-apex obstruction: even setwise invariance, without vertexwise equivariance, is impossible.
- `certificates/PART_XVII_G_SINGER_INVARIANT_CARRIER_AUDIT.py` checks the order-seven matrix action and fixed-point counts exactly over GF(2); the master workflow runs it.
- **OPEN:** enlarge the carrier to a union of complete Singer orbits (or change the ambient action) while retaining a relative B7 class. This obstruction does not rule out larger invariant carriers or equivariant chain-level correspondences.


## 10. Part XVII-H — Singer action versus halved-Q6 metric

- `geometry/master_integration/PART_XVII_H_SINGER_HALVED_Q6_NONINVARIANCE.md` records the exact failure of the specified contragredient Singer action to preserve the even-parity halved-Q6 graph.
- Only 16 of 32 even states remain even. Of 240 halved-Q6 edges, 96 images have ambient Hamming distance two, but only 48 have both endpoints even and hence remain edges in the halved graph.
- **EXACT_CERTIFICATE:** the edge (000000-000110) maps to (000000-000111), so the image leaves the halved graph.
- Audit: `certificates/PART_XVII_H_SINGER_HALVED_Q6_NONINVARIANCE_AUDIT.py`.

## 11. Part XVII-I — Singer-invariant relative orbit carrier

- `geometry/master_integration/PART_XVII_I_SINGER_ORBIT_RELATIVE_CARRIER.md` constructs the abstract orbit complex generated by the seven Singer translates of the Part XVII-F relative B7 ball.
- Exact f-vectors: (f(K)=(29,112,133,49)), (f(A)=(29,112,91)); the invariant orbit sum has 49 nonzero tetrahedron coefficients and satisfies (gN=N), (partial N\subset A).
- **PROVED:** ([N]\ne0\in H_3(K,A;\mathbb Z)), because (N) is a nonzero relative 3-cycle and (C_4(K,A)=0).
- **LIMITATION:** (K) is an abstract orbit complex on Q6 state labels, not a subcomplex of the halved-Q6 Hamming clique complex.

## 12. Part XVII-J — Three axes, two channel views, metric/Fano split

- `geometry/master_integration/PART_XVII_J_THREE_AXES_TWO_VIEWS_METRIC_FANO_GNN.md` fixes (q=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z)\in V\oplus V^*), with six typed cube directions and two vector/covector channel views.
- It separates the 64-state, 192-edge Hamming metric from the 7-by-7 Fano incidence operator (N). The exact identities (NN^T=2I+J), (|det N|=24), and the (21+28) mixed-state split are audited.
- **EXACT OBSTRUCTION:** the Singer generator preserves the Fano pairing but sends the cube edge (000000-000100) to a pair at Hamming distance two. The basis-dependent channel swap is not (GL(3,2))-equivariant in general.
- Neural-network proposal: six typed Q6 metric channels, a 14-node Heawood/Fano incidence branch, and separate incident/nonincident mixed-state relations. Full (GL(3,2))-equivariance of the combined metric network is not claimed.
- Exact NN encoding bridge: `neural_network/q6_fano_bridge.py` permutes the existing interleaved `(x_L,x_R,y_L,y_R,z_L,z_R)` encoding to channel-major `(l_X,l_Y,l_Z|r_X,r_Y,r_Z)` as a bijective Hamming isometry; its audit checks all 64 states and all 192 edges.
- Audit: `certificates/PART_XVII_J_METRIC_FANO_THREE_AXIS_AUDIT.py`. CI status pending.
- **OPEN:** common metric/incidence symmetry beyond the exhibited subgroup, B7 compatibility, 64-to-60 reduction, canonical physical realization, and trained-network benchmarks.


## Part XVII-K — Fano-aware Q6 neural network

- Dossier: `PART_XVII_K_FANO_AWARE_Q6_NEURAL_NETWORK.md`.
- Implementation: `src/q6_fano_mpnn.py` (six-direction Q6 metric messages, Fano incident/nonincident messages, shared trainable channel mixing).
- Tests: `tests/test_q6_fano_mpnn.py` (incidence identities, S3 axis-permutation equivariance, feature shapes and synthetic task).
- Benchmark: `scripts/benchmark_q6_fano_mpnn.py` (train/test split before ridge fitting; metric-only vs metric-plus-Fano).
- Scope: controlled synthetic structural sanity check only; no natural-image advantage or full GL(3,2) equivariance is claimed.


## 13. Part XVII-L — Real binocular stereo data and leakage-safe evaluation

- `geometry/master_integration/PART_XVII_L_REAL_STEREO_EVALUATION_PROTOCOL.md` defines the first real-image evaluation using the public Middlebury Stereo Evaluation v3 quarter-resolution labelled training set.
- `src/middlebury_eval3.py` implements PFM parsing, scene discovery, RGB/GT/mask validation and deterministic **scene-level** splits; `scripts/prepare_middlebury_eval3.py` downloads the official input and left-GT archives; `scripts/audit_middlebury_eval3.py` emits a split/data integrity report.
- `tests/test_middlebury_eval3.py` tests PFM endianness/row orientation/truncation and split disjointness. CI: `.github/workflows/q6-real-stereo-data-audit.yml`.
- **PENDING DATA RUN:** the official dataset has not yet been downloaded and audited. **OPEN:** continuous image-to-Q6 adapter, matched four-way model training, per-scene EPE/bad-pixel results and uncertainty. No model-performance claim is made.


## 14. Part XVII-M — Calibrated continuous binocular lift to Q6

- `src/q6_stereo_adapter.py` reads Middlebury `calib.txt`, maps left/right pixel coordinates to calibrated unit rays, and lifts six continuous ray components to a normalized soft distribution over (q=v+8\varphi).
- The 18-channel state feature retains weighted RGB from both views, photometric residual, both continuous rays, candidate ((d_x,d_y)), and posterior mass. Bilinear sampling supports subpixel candidates and nonzero vertical disparity.
- Right-view coordinates are interpreted as covector coefficients only through the Euclidean metric of Middlebury's shared rectified camera frame; this is not a coordinate-free (V\simeq V^*) identification for arbitrary rigs.
- The loader now preserves all-valid-GT and non-occluded masks separately and discovers optional `disp0GTy.pfm`; the preparation script downloads left and vertical disparity GT.
- CI: calibrated adapter and loader unit tests. **OPEN:** actual dataset audit, matched four-way training/ablation and real stereo metrics. No empirical improvement is claimed.


## 14. Part XVII-M — Calibrated continuous binocular lift to Q6

- `src/q6_stereo_adapter.py` reads Middlebury `calib.txt`, maps left/right pixel coordinates to calibrated unit rays, and lifts six continuous ray components to a normalized soft distribution over (q=v+8\varphi).
- For an oriented primal frame (E), the left vector and right covector coordinates are (v=E^{-1}r_L), (\varphi=E^T r_R); the continuous pairing (\varphi^Tv=r_R^Tr_L) is preserved exactly. The right view is lowered using the rectified Euclidean metric; this is not a coordinate-free identification for arbitrary rigs.
- The 18-channel state feature retains weighted RGB from both views, photometric residual, both continuous dual-frame coordinates, candidate ((d_x,d_y)), and posterior mass. Bilinear sampling supports subpixel candidates and nonzero vertical disparity.
- The loader preserves all-valid-GT and non-occluded masks separately and discovers optional `disp0GTy.pfm); the preparation script downloads left and vertical disparity GT.
- **EXACT/UNIT TESTS:** calibration parsing, pinhole rays, soft normalization, pairing-preserving oblique-frame transform, sampler and candidate labels; CI is the dedicated Q6 stereo workflow. **OPEN:** actual dataset audit, matched four-way training/ablation and real stereo metrics. No empirical improvement is claimed.

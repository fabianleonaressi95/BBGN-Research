# Dossier catalogue

This catalogue separates the **historical technical dossier series** from the later **author/source notes**. The original numbering is preserved; supplementary source notes are not assigned those historical IDs.

## Historical series D01–D20

The files are preserved from the previous BBGN archive under `dossiers/original-series/`. Their contents are imported without silently rewriting the original claims.

| ID | Original subject | Archive file |
|---|---|---|
| D01 | Reading index and source sheets | `D01_01_indice_lettura_e_schede.md` |
| D02 | Classical geometry compared with BBGN–Q6 | `D02_02_confronto_classici_vs_BBGN_Q6.md` |
| D03 | Open questions and geometric neural-network architecture | `D03_03_questioni_aperte_e_architettura_NN.md` |
| D04 | Paper bibliography | `D04_04_bibliografia_paper.bib` |
| D05 | Affine reconstruction of B7 and network task | `D05_05_ricostruzione_affine_B7_e_task_rete.md` |
| D06 | Quantitative BBGN–Q6 neural-network experiments | `D06_06_esperimenti_quantitativi_BBGN_Q6_NN.md` |
| D07 | Intrinsic B7 cellular sheaf definition | `D07_07_fascio_intrinseco_B7_definizione.md` |
| D08 | Intrinsic characterisation of B7 weights | `D08_08_caratterizzazione_intrinseca_pesi_B7.md` |
| D09 | B7 metric, curvature, and symmetry audit | `D09_09_audit_metriche_curvatura_simmetrie_B7.md` |
| D10 | B7 sheaf, BGTD connection, and torsion | `D10_10_fascio_B7_connessione_BGTD_torsione.md` |
| D11 | B7 orbits and selection principle | `D11_11_orbite_e_principio_selezione_B7.md` |
| D12 | Uniqueness, isometry, and gauge audit for BGTD/B7 | `D12_12_audit_unicita_isometria_gauge_BGTD_B7.md` |
| D13a | B7 coframe, Cartan structure equation, exact gauge | `D13a_13_coframe_equazione_cartan_e_gauge_esatto_B7.md` |
| D13b | Mathematical synthesis of B7 sheaf, BGTD, and BBGN | `D13b_13_sintesi_matematica_fascio_B7_BGTD_BBGN.md` |
| D14 | B7–BGTD–Cartan–Q6 bridge | `D14_14_ponte_B7_BGTD_Cartan_Q6_BBGN.md` |
| D15 | Quadratic torsion invariant on Q6 and (K_T) | `D15_15_invariante_quadratico_torsione_Q6_KT.md` |
| D16 | Graded decomposition of (K_T), Clifford and Fano structures | `D16_16_decomposizione_graduata_KT_clifford_fano.md` |
| D17 | Parametric stability and perturbations of (K_T) | `D17_17_stabilita_parametrica_e_perturbazioni_KT.md` |
| D18 | Covariant B7 sheaf connection and Cartan torsion | `D18_18_connessione_covariante_fascio_B7_torsione_Cartan.md` |
| D19 | Index, exact rank, and Dirac stability on B7 | `D19_19_indice_rango_esatto_stabilita_dirac_B7.md` |
| D20 | Nilpotency, curvature defect, and B7 deformations | `D20_20_nilpotenza_difetto_curvatura_deformazioni_B7.md` |

**Numbering note:** the historical archive contains two distinct files labelled 13. Both are retained as D13a/D13b to prevent data loss. The earlier archive also contains a second D21; the Fano fibration dossier is kept separately as D21 and the index/rank stability dossier retains its descriptive filename in the source archive.

## Supplementary author/source notes

These notes are stored under `dossiers/author-sources/`; they do not replace or renumber the historical D01–D20 series.

| Note | Subject |
|---|---|
| BALDI-VESICA-2016 | Sparavigna–Baldi, mathematical study of the Vesica Piscis |
| BALDI-VESICA-2020 | Baldi, converse property of the Vesica Piscis |
| BALDI-PENTAGON-2017 | Sparavigna–Baldi, regular pentagon and golden ratio |
| BORGI-ESNN-2026 | Equivariant Sheaf Neural Networks |
| BORGI-HETSHEAF-2024 | Heterogeneous Sheaf Neural Networks |
| BORGI-POLYNSD-2025 | Polynomial Neural Sheaf Diffusion |
| GUADAGNUOLO-BOCHNER-WEITZENBOECK-2026 | Cellular sheaf Bochner–Weitzenböck framework |
| B7-EXAMPLE-5.3 | Heptagonal bipyramid and Example 5.3 |
| B7-SHEAF-WEIGHTS-q | Vertex weights and scalar sheaf restrictions |
| B7-CELLULAR-CARRIER | B7 combinatorics and oriented cellular structure |
| B7-FORMAN-CURVATURE-BOCHNER-THEOREM | Sheaf Forman curvature and discrete Bochner theorem |

## Supplementary GEOM sequence

These are mathematical extensions of the Q6/PR #18 bridge; they do not renumber the historical D01–D20 archive.

| ID | Subject | File |
|---|---|---|
| GEOM-15 | Full BGN operator intertwining: exact invariant-subspace criterion and obstruction to the naive anti-diagonal exterior restriction | `foundations/GEOM_15_BGN_OPERATOR_INTERTWINING.md` |
| GEOM-16 | Curved connection: Maurer–Cartan criterion for an augmented cochain complex | `foundations/GEOM_16_CURVED_MAURER_CARTAN_COMPLEX.md` |

GEOM-15 does not claim that the full BGN-to-PR16 intertwining is solved: it proves the exact obstruction to the naive exterior restriction and states the necessary-and-sufficient matrix test for any proposed reduction. GEOM-16 does not claim existence of an augmented complex: it converts that open question into a finite rational matrix problem with explicit nilpotency equations.

## Further dossier sequence

D21 is reserved for the Fano fibration of B7 and incidence data associated with (D=\{0,1,3\}). D22–D24 concern Kaniadakis deformations and are not part of the initial D01–D20 import. D25–D28 are the comparative and individual programme dossiers; they will be catalogued separately.

## Evidence labels

- **PROVED** — established by a mathematical proof.
- **EXACT_CERTIFICATE** — established by an exact, reproducible symbolic or finite certificate.
- **NUMERIC** — supported by numerical computation, not an exact proof.
- **CONDITIONAL** — valid under explicitly stated assumptions.
- **OPEN** — unresolved or not yet established.

A successful software test is not, by itself, a mathematical proof. Preserve the tested claim, method, input data, software environment, and complete result.

## Working principles

- Preserve the distinction between original authors' results and subsequent BBGN developments.
- Do not silently attribute a joint paper to one author.
- Do not promote numerical observations to theorems.
- Keep original source documents and later BBGN extensions in separate records.
- Do not merge pull requests unless explicitly requested.


## Current audit and next steps

The active audit register is [D01–D20 source and certificate audit](../audits/D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md), supplemented by the [mathematical claim review D05–D20](../audits/D05-D20_MATHEMATICAL_CLAIM_REVIEW.md). It records, separately, (i) what was imported, (ii) what has been compared with primary sources, and (iii) which computational artifacts have been recovered and verified in this repository. These are not interchangeable states.

**Initial finding:** the historical D01–D20 notes refer to scripts and JSON outputs from the previous repository, but those artifacts are not yet present in the new repository's `certificates/` directory. Until they are recovered and checked, historical `EXACT_CERTIFICATE` labels must be treated as claims awaiting revalidation, not as newly verified certificates.

**Work sequence:**
1. Complete the source-by-source audit of D01–D20.
2. Recover original scripts, exact inputs, outputs, software versions, and immutable source-repository commit links.
3. Correct attribution and separate proved, exact-certified, numerical, conditional, and open claims.
4. Prepare the focused author dossiers for Borgi and Guadagnuolo, based on their primary papers and explicit theorem/proof locations.
5. Address the separate inertia work only after the BBGN dossier phase is complete.

No CI workflow or automatic merge is part of this phase.

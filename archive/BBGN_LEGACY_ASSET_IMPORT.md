# BBGN legacy asset import and provenance

- Source repository: https://github.com/fabianleonaressi95/theorem
- Immutable source commit: `0c651784135666c04f95fd9b2d2d4dc6020de45e`
- Destination branch: `archive/bbgn-reproducibility-assets`
- Scope: B7 / BGTD / Fano / Q6 sheaf / Cartan / torsion assets only.
- Inertia-related material is intentionally excluded.

## Imported assets

### Historical certificate outputs (not freshly reproduced)
- `certificates/legacy/B7_CANONICAL_SHEAF_DATA.json`
- `certificates/legacy/B7_BGTD_SHEAF_TORSION.json`
- `certificates/legacy/B7_CARTAN_COFRAME_EXACT_GAUGE.json`
- `certificates/legacy/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json`
- `certificates/legacy/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json`
- `certificates/legacy/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json`
- `certificates/legacy/B7_ORBITS_AND_SELECTION_AUDIT.json`
- `certificates/legacy/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json`
- `certificates/legacy/Q6_BBGN_FANO_SHEAF_BENCHMARK.json`
- `certificates/legacy/Q6_BBGN_SIGN_20SEED_HOLM.json`
- `certificates/legacy/Q6_BBGN_SIGN_ABLATION.json`
- `certificates/legacy/Q6_BBGN_SIGN_STATISTICAL_AUDIT.json`
- `certificates/legacy/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json`

### Source implementations
- `scripts/audits/q6_fano_b7_audit.py`
- `scripts/audits/q6_heptagonal_bipyramid_singer_audit.py`
- `scripts/audits/q6_kt_graded_clifford_fano_audit.py`
- `scripts/audits/q6_quadratic_torsion_and_kt_audit.py`
- `scripts/audits/q6_torsion_exterior_operator.py`
- `scripts/audits/q6_fano_heawood_cellular_sheaf_bridge.py`
- `scripts/audits/q6_fano_product_incidence.py`
- `scripts/benchmark_q6_borgi_dossier.py`
- `scripts/compare_q6_coframe_torsion_prescriptions.py`
- `src/q6_discrete_cartan.py`
- `src/q6_degree_one_cubical_weitzenboeck.py`
- `src/q6_dynamic_sheaf.py`
- `src/q6_sheaf_gauge.py`
- `src/q6_sheaf_weitzenbock.py`
- `src/q6_vector_sheaf.py`

### Tests
- `tests/test_q6_bgn_minimal_fano_extension.py`
- `tests/test_q6_bgn_sheaf_descent_audit.py`
- `tests/test_q6_fano_heawood_cellular_sheaf_bridge.py`
- `tests/test_q6_degree_one_cubical_weitzenboeck.py`
- `tests/test_q6_discrete_cartan.py`
- `tests/test_q6_sheaf_gauge.py`
- `tests/test_q6_sheaf_weitzenbock.py`

### Archived workflows (intentionally inactive)
Historical workflow YAML files are stored under `archive/workflows/`, never under `.github/workflows/`. They are references for reconstructing a small, targeted CI suite; they are not automatically triggered.

## Scientific status and safeguards

1. A JSON output copied from the old repository is a **historical artifact**, not an independent current proof.
2. A script copied from the old repository is not yet a reproducible certificate until imports, inputs, runtime, and output hashes are checked in this repository.
3. No claim is upgraded to PROVED or EXACT_CERTIFICATE merely by copying a file.
4. The next step is a dependency audit and deterministic reproduction of the smallest core tests, beginning with B7 geometry/sheaf and then Q6/Fano/torsion.
5. The old repository contains many unrelated Q6 experiments. They are deliberately not bulk-copied; this import is scoped to the BBGN dossier chain and directly relevant dependencies.

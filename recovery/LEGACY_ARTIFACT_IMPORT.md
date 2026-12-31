# Legacy BBGN artifacts — import provenance

Date: 2026-12-31

## Result

Imported 37 files referenced by D01–D20 into this recovery branch.
The source is the public repository `fabianleonaressi95/theorem`, default branch
`main`, pinned at commit `4570ed2cb9b8c9cdf8cb37cd89d7e3e6d340954b`
(committer timestamp 2026-12-31T18:15:28Z).

The files were copied byte-for-byte through GitHub's file API. Their Git blob SHA-1
identifiers are listed below. One imported Python file had an indentation error at
line 456; its untouched source is preserved at
`recovery/source-originals/audit_q6_sheaf_gazebasevr.py`, and the working copy was
repaired by moving two `elif` branches back inside the model loop and removing a
duplicate metric append. Both source and repaired copies are covered by the blob test.
No dossier text was rewritten and no issue was closed.

## Imported paths and Git blob IDs

- `scripts/audit_q6_d6_bochner_weitzenbock.py` — `bc721495de49ec04ba27a1d41c1076d32ebd60fa`
- `docs/Q6_CELLULAR_SHEAF_BOCHNER_FORMAN_BRIDGE.md` — `df4cbcbef7ceda063b88c4935e4bce8e785823be`
- `scripts/benchmark_q6_sheaf_synthetic.py` — `6d1fecf2a3d0c77c7b38b97fb22d2f325bf16aa8`
- `audits/Q6_SHEAF_SYNTHETIC.json` — `ffc45767a2136589a95713c5884d1fef0490ff5c`
- `scripts/audit_q6_sheaf_gazebasevr.py` — `4e297ec08275d1406568b27e41b0eec45577af8a`
- `research/vesica_spacetime_audit/53_gazebasevr_sheaf_network.md` — `c16341acf80c6dc86b7cf1cc2df2b7ee5e4ac4ad`
- `scripts/audits/q6_bbgn_fano_sheaf_ablation_bench.py` — `e0cf5eaa5628c67bdeb51b55ca937a85043f855e`
- `audits/Q6_BBGN_FANO_SHEAF_BENCHMARK.json` — `98f11967cf508c39d720470b434585d540c576ae`
- `audits/Q6_SHEAF_GAZEBASEVR.json` — `586072c1ee52297a38a153745ff6111b77bb7af0`
- `scripts/audits/q6_bbgn_sign_ablation_controlled.py` — `0f944f833f5b240dced8964c3354704cbce4fd1b`
- `audits/Q6_BBGN_SIGN_ABLATION.json` — `bd3b517a1ef51cfc20072bbd6aa841b4e8d22e80`
- `scripts/audits/q6_bbgn_sign_statistical_audit.py` — `713537c966f0a0794843e8bae9247e7be4210dbc`
- `audits/Q6_BBGN_SIGN_STATISTICAL_AUDIT.json` — `2f7d920080db4de2e0f56e7fa0665808c61f0889`
- `scripts/audits/q6_bbgn_sign_20seed_holm.py` — `0065518a581a6ca99117dd55bcc82444ba97ea4e`
- `audits/Q6_BBGN_SIGN_20SEED_HOLM.json` — `620d21173317262b05d90ffb64ba6da822f984e0`
- `audits/B7_CANONICAL_SHEAF_DATA.json` — `10a2402e705e6869776554782598bf2f068f98ea`
- `scripts/audits/b7_gauge_curvature_symmetry_audit.py` — `1e0349cc11008b5c643c65bb9503469107143cd7`
- `audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json` — `e477ef173c57803df5ee2c095786427be4afc222`
- `audits/B7_BGTD_SHEAF_TORSION.json` — `e73c710b14f10b23cc04372f9aa9095ae8856f27`
- `scripts/audits/b7_orbits_and_selection_principle.py` — `071f6e99db56114b4cab89c451b27dcb80adb442`
- `audits/B7_ORBITS_AND_SELECTION_AUDIT.json` — `7fbcc99824a29d31814329235113c4ac20025cf6`
- `scripts/audits/b7_uniqueness_isometry_gauge_audit.py` — `b0de77e7dc83b2c9942d3f6398e96efc6281d883`
- `audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json` — `be1268e5b22c81ac717834d36bda9cb7192e8620`
- `audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json` — `db5d404353e7182e50a36e3524684d3c90f2454b`
- `scripts/audits/q6_b7_affine_reconstruction_stdlib.py` — `9c456ba23145cc5cc04f41c31c6b60f7f84b5313`
- `scripts/audits/b7_to_q6_cartan_torsion_bridge.py` — `ed2ecca6574d8a4c4b6e60fa3be137d7031027ad`
- `audits/B7_TO_Q6_CARTAN_TORSION_BRIDGE.json` — `dab690112d5990b530fedc26513907a587684d40`
- `audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json` — `d48800a1cbb9373fc0cf0c0860d1ff9ccb2a8780`
- `audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json` — `ee58d466a75584879a82a8f2e10d0309a3b6ccd5`
- `scripts/audits/q6_kt_stability_perturbations_symmetry_audit.py` — `e6c525babb19ff1ce6f05db3a19f3af93242d327`
- `audits/Q6_KT_STABILITY_PERTURBATIONS_AUDIT.json` — `fc1e429d7b8159186eb6134447cefb44409f1bb3`
- `scripts/audits/b7_covariant_cartan_sheaf_connection.py` — `738dcbbad1a5eadb276d72a1493a49565655f51e`
- `audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json` — `eca33fb0b93519162e49daa6b2fe0770a7ffd12a`
- `scripts/audits/b7_dirac_index_rank_gauge_audit.py` — `b49cd0d8d4f2ef01698dbb7fde0b61ecd43c279b`
- `audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json` — `5adf6dc1b5b4b7019f8a9741d31dbbf4a7e364f4`
- `scripts/audits/b7_nilpotency_defect_theorem_audit.py` — `d22bc6dc6597617162f72906236d3de08f016c1d`
- `audits/B7_NILPOTENCY_DEFECT_THEOREM.json` — `bc6c6a72b68310d87f8ddd1cde2adff9c93cd8d4`

## Audit interpretation

- The D01–D20 inventory was stale: the current BBGN `main` already contains
  several referenced artifacts (including the intrinsic B7 verifier and some
  B7/Q6 bridge scripts), while the 36 paths above were absent.
- Presence in the source repository and byte-preserving import establish
  provenance, **not** independent correctness.
- JSON outputs remain historical artifacts until their producing scripts are
  run in this repository and their inputs/dependencies are closed.
- The imported scripts may depend on modules or data outside this repository.
  Those dependencies must be identified before claiming reproducibility.
- `audits/Q6_SHEAF_GAZEBASEVR.json` is byte-preserved but fails JSON parsing
  because its source content contains duplicated/truncated sections. It is marked
  `INVALID_SOURCE` and excluded from the valid-JSON test; it must not be cited as
  a verified certificate until the original valid output is recovered.
- The matrix-1720 test previously compared the first whitespace-delimited token.
  This PR makes the intended schema explicit: `status` must be a string beginning
  with `EXACT_CERTIFICATE`. The focused workflow on PR #66 passed, but that
  workflow does not execute this matrix-1720 test; this PR changes the test path
  to trigger the dedicated matrix workflow. Its result is pending.

## Issue #26

The exact filename `pr19_geom17_22.patch` was not found in either repository's
main tree or by GitHub code search. The GEOM-17–22 source commits and their
original patch remain **OPEN / not recovered**. No reconstruction is presented
as the original patch.

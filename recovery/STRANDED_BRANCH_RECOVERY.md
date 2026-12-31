# Stranded branch recovery — provenance manifest

Date: 2026-12-31

## Scope

This recovery branch imports 85 branch-only files into a branch based on `main`.
It does not merge or close any existing pull request. Files already represented by
open PRs #46, #63, and #64 were deliberately excluded to avoid overlapping diffs.
The Geometric AI prototype in PR #65 was also left untouched.

## Source refs

The imported blobs are taken directly from these existing repository refs:

- `research/master-q6-majorana-psu-mobius-integration` at
  `289932d569af79c3a54de601120657fe45a8918c`
- `research/d34-cartan-torsion-hodge-decomposition` at
  `d0cf63a7025713d15915953c9ba006d93717c135`
- `docs/oriented-projective-enq-q6` at
  `ea2cddc12da3e289f11a7e581f1d8ce9f7bce733`
- `geom/dirichlet-polygonal-bipyramids-inertia` at
  `8e866b417096a531196e584d9d0dd17e97e25505`
- `nn/q6-heldout-patch-generalization` at
  `c16dfe8a8384dc41ef576a98a61f7d45c70bb8b7`
- `nn/q6-leakage-controlled-benchmark` at
  `5fca8f1d6d6e6d0643764a3884acbab2359dd671`

## Imported subject areas

- GEOM-BB-10/11/12 source, collaboration and geometry dossiers.
- Frolov/Poincare/celestial/Mobius bridge notes and provenance.
- Q6/Fano/Singer/Majorana/PSU audit scripts and exact certificates.
- Part XVII B–I certificates and master-integration dossiers.
- D29–D34 Singer/Hodge/Cartan dossiers, scripts, tests and certificates.
- Associated GitHub Actions workflows.

## Evidence status

The import preserves the original Git blob contents and source refs. This is a
provenance-preserving recovery, **not** an independent mathematical validation.
The imported Python tests and workflows must run on this branch before their
claims are promoted. Existing labels PROVED, EXACT_CERTIFICATE, NUMERIC,
CONDITIONAL and OPEN remain subject to their source dossier and reproducibility.

## Deliberate exclusions

- PR #46 files: left in their existing open PR.
- PR #63 and #64 benchmark files: left in their existing open PRs.
- PR #65 Geometric AI prototype: left unchanged.
- Issue #26 GEOM-17–22: no patch or original commit was found by the exact
  filename search performed for `pr19_geom17_22.patch`; issue remains OPEN.


## Additional recovered source dossiers

A second pass across the remaining historical geometry branches found eight further
files absent from this PR. They are imported byte-for-byte from
`geom/frolov-photon-sphere-optical-spectrum` at
`3fff5af67855f02bb005d1f064da9619eef1c284`:

- `collaborations/pellis/GEOM-BB-12C-P_BRENDAS_AJM_OCF_HODGE_CARTAN.md`
- `collaborations/rizzo/GEOM-BB-12C-R_BRENDAS_FIRST_ORDER_TETRAD_TORSION.md`
- `dossiers/GEOM-BB-12C_BRENDAS_PELLIS_RIZZO_READING_GUIDE.md`
- `dossiers/GEOM-BB-12D_BRENDAS_MAXWELL_CLAIM_AUDIT.md`
- `dossiers/GEOM-BB-12E_LORENTZIAN_HODGE_JORDAN_TRANSPOSE_NO_GO.md`
- `dossiers/GEOM-BB-12F_Q6_LORENTZIAN_DISCRETE_HODGE_3PLUS3.md`
- `dossiers/GEOM-BB-13A_CUT_AND_PROJECT_THREE_AXES_TWO_HEMISPHERES.md`
- `dossiers/GEOM-BB-13G_ORIENTED_PROJECTIVE_CELESTIAL_POINCARE_FROLOV_BRIDGE.md`

The GEOM-BB-08/09 files and Poincare quadrature package remain excluded here
because they are already part of open PR #46.

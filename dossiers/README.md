# Dossier catalogue

This catalogue separates the **historical technical dossier series** from the later **author/source notes**. The original numbering is preserved; supplementary source notes are not assigned those historical IDs.

## GEOM-BB optical and spinorial sequence

| ID | Subject | File |
|---|---|---|
| GEOM-BB-13 | Quaternionic/spinorial momentum, Maxwell duality, C3 trifase and Q6 Majorana modes | `GEOM-BB-13_QUATERNIONIC_MAXWELL_Q6_MAJORANA.md` |
| GEOM-BB-13A | Exact local Fano–C3 augmentation-ideal intertwiner and global orientation obstruction | `GEOM-BB-13A_FANO_C3_AUGMENTATION_IDEAL.md` |
| GEOM-BB-13B | Canonical incidence-defined Fano decomposition of the 14-dimensional phase module as 6+8 | `GEOM-BB-13B_CANONICAL_FANO_SIX_PLUS_EIGHT.md` |
| GEOM-BB-13C | Explicit faithful Fano (GL(3,2)) action on six Q6 Majorana directions; Euclidean intertwiner and induced (Cl(6)) automorphisms | `GEOM-BB-13C_FANO_Q6_MAJORANA_INTERTWINER.md` |
| GEOM-BB-13D | Exact obstruction to a homomorphic (GL(3,2)\to Spin(6)) lift; non-split central double cover of order 336 | `GEOM-BB-13D_SPIN_LIFT_OBSTRUCTION.md` |

## GEOM-BB-13D exact audit

- Certificate: `certificates/geom_bb_13d_spin_obstruction.py`
- Unit test: `tests/test_geom_bb_13d_spin_obstruction.py`
- Workflow: `.github/workflows/geom-bb-13d-spin-obstruction.yml`
- The obstruction is detected by the 21 involutions: each fixes three Fano points, has augmentation trace 2 and eigenvalue multiplicities (+1:4,-1:2). Its Spin preimages square to the nontrivial central element.
- **PROVED:** no homomorphic lift (GL(3,2)\to Spin(6)) exists for the GEOM-BB-13C representation.
- **OPEN:** identify the resulting 336-element double cover by a standard presentation and compute the chiral spinor restriction.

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

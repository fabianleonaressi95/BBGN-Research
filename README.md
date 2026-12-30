# BBGN Research Dossiers

Research archive for the **Baldi–Borgi–Guadagnuolo–Naressi (BBGN)** mathematical programme.

The repository collects, organizes, and audits research dossiers concerning the mathematical constructions and published work of Mauro Maria Baldi, Alessio Borgi, and Francesco Maria Guadagnuolo, together with the collaborative developments explicitly belonging to the BBGN programme.

## Scope

- Discrete and combinatorial geometry
- Fano geometry and incidence structures
- The heptagonal bipyramid (B7) and its sheaf constructions
- Bochner–Weitzenböck theory
- BGTD and Cartan connections
- Torsion, curvature, and holonomy
- Q6 constructions when they form part of a documented BBGN dossier
- Spectral and cohomological analysis
- Reproducible computational certificates and audits
- Research notes, references, and correspondence relevant to these dossiers

The separate inertia project is **not part of the initial dossier import**. It will be considered as a distinct, later phase.

## Dossier index

| ID | Dossier | Status |
|---|---|---|
| D01–D20 | Historical technical dossier series: B7, BGTD/Cartan, Q6 torsion, and associated audits | Imported; see `dossiers/original-series/` |
| D21 | Fano fibration of B7; incidence data associated with D = {0, 1, 3} | Imported; full map remains OPEN |
| D29 | Base-7 number spiral, Singer cycle, Fano incidence, and oriented Q6 | Exact finite-algebraic audit; candidate-axis stabilizer S3 (order 6), S3×C2 with channel swap (order 12); physical and BBGN bridges OPEN |
| D30 | Singer anisotropy, T170–T171 gradient–barycentre response, T173 Q6 gradient/curl spectrum, and T354 split-Hodge transfer | Conditional covariance naturality PROVED; exact seven-point permutation audit; standard cubical Singer/Hodge bridge and left/right identification OPEN |
| D31 | T171 probability response as a Q6 exact field; opposite left/right directional curls and coexact Hodge components | Exact rational 64/192/240-cell witness; general cancellation theorem PROVED; gauge-covariant and Singer-equivariant extensions OPEN |

A dossier receives a stable ID. IDs are not reused when a dossier is split, revised, or superseded.

## Evidence labels

Use these labels consistently:

- **PROVED** — established by a mathematical proof.
- **EXACT_CERTIFICATE** — established by an exact, reproducible symbolic or finite certificate.
- **NUMERIC** — supported by numerical computation, not an exact proof.
- **CONDITIONAL** — valid under explicitly stated assumptions.
- **OPEN** — unresolved or not yet established.

A successful software test is not, by itself, a mathematical proof. Record the tested claim, method, input data, software environment, and complete result.

## Repository organization

```text
.
├── README.md
├── audits/
│   └── D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md
├── certificates/
│   └── README.md
└── dossiers/
    ├── README.md
    ├── original-series/
    │   └── D01–D20 historical files
    └── author-sources/
        ├── Baldi source notes
        ├── Borgi source notes
        └── Guadagnuolo and B7 source notes
```

The `audits/` directory records the claim-by-claim verification state. The `certificates/` directory is the destination for reproducible scripts, exact input data, outputs, and provenance; a dossier's historical certificate label is not considered revalidated until those artifacts are present and checked.

## Dossier format

Each dossier should contain, where applicable:

1. **Identification** — title, authors, publication/preprint details, stable links.
2. **Source map** — relevant sections, pages, definitions, and theorem numbers.
3. **Mathematical content** — notation, hypotheses, constructions, and claims.
4. **Derivations** — proofs or explicit derivation steps, with dependencies.
5. **Computational audit** — code, exact inputs, outputs, and reproduction instructions.
6. **Evidence status** — one label for each substantive claim.
7. **Open questions** — unresolved points, counterexamples, and required next steps.
8. **Change log** — dated corrections and additions.

## Working principles

- Preserve the distinction between source authors' results and subsequent BBGN developments.
- Never attribute a conjecture, computational observation, or proposed bridge to an original author as a theorem.
- Keep exact and numerical evidence separate.
- Record source locations precisely; do not rely on uncited summaries.
- Do not merge pull requests unless explicitly requested by the repository owner.

## Current status

The historical D01–D20 series and supplementary author/source notes have been imported. The import preserves historical content; it is **not** a blanket re-verification of every claim.

The source-and-certificate audit is tracked in [`audits/D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md`](audits/D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md), with a mathematical claim review for D05–D20 in [`audits/D05-D20_MATHEMATICAL_CLAIM_REVIEW.md`](audits/D05-D20_MATHEMATICAL_CLAIM_REVIEW.md). Its initial inventory found that the historical dossiers refer to scripts and certificate outputs from the previous repository that have not yet been re-imported into this repository. Therefore, claims marked `EXACT_CERTIFICATE` in historical notes remain pending artifact recovery and verification here.

Current audit state:
- D01–D20 inventoried.
- Source comparison: in progress, dossier by dossier.
- Certificate recovery and reproduction: in progress.
- Borgi and Guadagnuolo author-specific dossiers: next phase after the D01–D20 source audit.
- Inertia work: explicitly deferred until the BBGN dossier phase is complete.

No workflow is required for this documentary audit. No pull request is merged unless explicitly requested.

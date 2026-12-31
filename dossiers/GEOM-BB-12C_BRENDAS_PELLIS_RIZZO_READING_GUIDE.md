# GEOM-BB-12C — Brändas paper: coordinated Pellis/Rizzo reading guide

**Purpose:** use Erkki J. Brändas, “Source-free Maxwell’s equations from a nilpotent Jordan operator algebra” (*Academia Quantum* 3(4), 3 Dec 2026, DOI [10.20935/AcadQuant8534](https://doi.org/10.20935/AcadQuant8534)) as a targeted input to the two collaborator workstreams, not as a generic bibliography entry.

## Separate technical notes

1. **Pellis — AJM/OCF, Hodge duality, Cartan IV and spectral realization:** [`collaborations/pellis/GEOM-BB-12C-P_BRENDAS_AJM_OCF_HODGE_CARTAN.md`](../collaborations/pellis/GEOM-BB-12C-P_BRENDAS_AJM_OCF_HODGE_CARTAN.md)
   - Core question: can the transpose-related AJM sector be realized as the metric Hodge star on a specified Lorentzian four-dimensional field bundle?
   - Additional checks: spin-one representation, LAT variation, gauge quotient/two helicities, and the correct relation (if any) to the ten-real-dimensional Riemannian Cartan domain (D^{IV}_5).

2. **Rizzo — first-order tetrad action, torsion and affine transport:** [`collaborations/rizzo/GEOM-BB-12C-R_BRENDAS_FIRST_ORDER_TETRAD_TORSION.md`](../collaborations/rizzo/GEOM-BB-12C-R_BRENDAS_FIRST_ORDER_TETRAD_TORSION.md)
   - Core question: can (d\star_eF=0) be derived from an explicitly varied action with independent tetrad and spin connection, while keeping electromagnetic, Lorentz and Q6 affine connections distinct?
   - Additional checks: all three variations, Nieh–Yan versus Maxwell identities, and missing cap-0/cap-7 edge data.

## Shared mathematical baseline

\[
F=dA\quad\Longrightarrow\quad dF=0
\]
is a kinematic identity. It does **not** by itself imply
\[
d\star_gF=0.
\]
The latter requires a metric-dependent Hodge star and a field equation, for example from variation of the Maxwell action. A transpose operation on a Jordan matrix is not a Hodge star until an explicit metric-compatible intertwiner is constructed.

## Coordination and provenance rules

- Keep the Pellis and Rizzo notes separate; they answer different mathematical questions.
- Do not claim that Cartan IV (D^{IV}_5) is physical Lorentzian spacetime: it is a ten-real-dimensional Riemannian symmetric space in the current Pellis programme unless a further map is constructed.
- Do not identify Q6 affine (GL(4))/(SE(3))-type transport with a (U(1)) electromagnetic connection without an explicit representation.
- Preserve Brändas's claims as source claims; label independent deductions and unresolved implications separately.
- Do not treat the article as a completed derivation of all four Maxwell equations. The (d\star F=0) step remains the decisive open proof obligation.
- No changes to the collaborator's original definitions are made by this audit note.

## Work-package registry

| Track | Tasks | Status |
|---|---|---|
| Pellis | P-B1 to P-B6 | OPEN |
| Rizzo | R-B1 to R-B6 | OPEN |
| Shared | define transpose-to-Hodge map and common bundle diagram | OPEN |

## Change log

- 2026-12-31: created as a coordinated reading guide for the Brändas paper.

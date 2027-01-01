# SageMath execution for the Q6 Fano saturation

This branch adds an executable SageMath runtime for the exact saturation script inherited from PR #106.

## Runtime discovery

Use the official Sage Mathematical Software System container:

- Image: `sagemath/sagemath:latest`
- Docker Hub: https://hub.docker.com/r/sagemath/sagemath/
- The published image includes the command-line Sage runtime and documents `docker run -it sagemath/sagemath:latest`.

The GitHub Actions workflow pulls this image, prints `sage --version`, and runs the repository's exact saturation script in the container. This avoids installing Sage from source on the runner.

## Execution

The workflow runs for pull requests targeting the saturation-classification branch and can also be started manually once available on the default branch. It performs the generic \\(\\mathbb Q(t)\\) saturation and the separate \\(t=1\\) fibre calculation, then uploads the log and machine-readable JSON report.

The job has a six-hour ceiling and a 6 GB container memory limit. A timeout or memory exhaustion is an execution failure, not a mathematical conclusion.

## Evidence discipline

- A successful runtime preflight proves SageMath is available in CI.
- A completed saturation report is required before classifying the generic non-scalar ideal.
- `generic_non_scalar_ideal_is_unit=true` is an exact exclusion certificate for generic non-scalar solutions in this model.
- A non-unit ideal requires further component/dimension analysis.
- The separate `t=1` fibre must retain the known non-scalar point `E_F=A_0+1/2 A_7-1/2 A_10`.
- The exceptional `t=-1` fibre remains outside the idempotent-coordinate parametrization and requires the original Hecke equations.

No merge is performed by this workflow.

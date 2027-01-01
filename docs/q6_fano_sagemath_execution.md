# SageMath execution for the Q6 Fano saturation

This branch adds an executable SageMath runtime for the exact Q6 25-orbital Hecke+braid saturation.

## Runtime

- Official image: `sagemath/sagemath:latest`
- Docker Hub: https://hub.docker.com/r/sagemath/sagemath/
- The workflow verifies the SageMath runtime before starting the computation.

## Execution design

The GitHub Actions workflow runs once for relevant pull-request updates (or manual dispatch); there is no duplicate push-triggered run.

The computation is split into two independent jobs:
- `generic`: the exact generic parameter field `QQ(t)`;
- `t1`: the special fibre `t=1`, including exact substitution of the known non-scalar idempotent `E_F=A_0+1/2 A_7-1/2 A_10` into every idempotent and braid generator before saturation.

Each job writes an atomic JSON checkpoint before and after each saturation stage and uploads its own log and checkpoint even if the job fails. This preserves completed intermediate work if a later stage runs out of memory or reaches its time limit.

Each stage has a 140-minute command ceiling and a 6 GB container memory limit. A timeout or exit code 137 is an execution failure, not a mathematical conclusion.

## Evidence discipline

- A successful runtime preflight proves only that SageMath is available in CI.
- A completed generic report with `non_scalar_ideal_is_unit=true` is the exact exclusion certificate for generic non-scalar solutions in this model.
- A non-unit ideal requires further component and dimension analysis.
- The separate `t=1` fibre is not conflated with the generic field calculation.
- The exceptional `t=-1` fibre remains outside the idempotent-coordinate parametrization and requires the original Hecke equations.

No merge is performed by this workflow.

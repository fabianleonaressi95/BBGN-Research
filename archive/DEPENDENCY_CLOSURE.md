# Dependency closure: BBGN B7–Q6 import

The first import review found that the principal audit scripts referenced additional modules not present in the new repository. Those direct local dependencies have now been added from the same immutable legacy source commit:

- `scripts/audits/b7_intrinsic_sheaf_exact_verify.py`
- `scripts/audits/b7_bgtd_sheaf_torsion_bridge.py`
- `scripts/audits/b7_cartan_coframe_and_exact_gauge.py`
- `scripts/audits/b7_to_q6_cartan_torsion_bridge.py`
- `scripts/audit_q6_discrete_cartan.py`
- `scripts/audit_q6_se3_cartan_bianchi.py`
- `src/q6_cubical_complex.py`
- `src/q6_cubical_bianchi.py`
- `src/q6_d6_binocular.py`
- `src/q6_sheaf_vision.py`
- `src/q6_sheaf_mpnn_prototype.py`

The dependency file `requirements-bbgn.txt` lists the external Python packages imported by the selected source and benchmark modules.

## Known direct dependency graph

- B7 KT / quadratic torsion scripts depend on the intrinsic B7 sheaf, BGTD bridge, Cartan coframe and B7→Q6 bridge scripts.
- The Borgi benchmark depends on the Q6 cubical complex, MPNN prototype, binocular sheaf vision, vector sheaf, NumPy, SciPy, NetworkX and Matplotlib.
- The Q6 cubical complex depends on the cubical Bianchi and binocular sheaf modules.
- The Q6 dynamic sheaf depends on the D6 binocular and sheaf vision modules.

## Verification status

This is a **static dependency closure**, not a successful runtime test. No test is marked PASS until it is executed in the destination repository with the declared dependencies. Transitive imports, data-file paths, numerical output equality and runtime limits still require verification. Historical JSON outputs remain historical artifacts.

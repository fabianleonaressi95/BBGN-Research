import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "certificates" / "geom_bb_13l_spin6_branching_audit.py"
SPEC = importlib.util.spec_from_file_location("geom_bb_13l_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class Spin6BranchingTests(unittest.TestCase):
    def test_exact_weight_and_centre_audit(self):
        MODULE.main()

    def test_chiral_weight_counts(self):
        self.assertEqual(len(MODULE.half_spin_weights("+")), 4)
        self.assertEqual(len(MODULE.half_spin_weights("-")), 4)

    def test_both_chiralities_have_same_two_factor_weights(self):
        self.assertEqual(
            sorted(MODULE.restricted_weights("+")),
            sorted(MODULE.restricted_weights("-")),
        )

if __name__ == "__main__":
    unittest.main()

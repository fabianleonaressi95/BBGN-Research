import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "certificates" / "geom_bb_13k_wigner_spinor_audit.py"
SPEC = importlib.util.spec_from_file_location("geom_bb_13k_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class WignerSpinorAuditTests(unittest.TestCase):
    def test_exact_rational_wigner_audit(self):
        MODULE.main()

    def test_eta_signature(self):
        self.assertEqual(MODULE.ETA[0][0], 1)
        self.assertEqual([MODULE.ETA[i][i] for i in range(1,4)], [-1,-1,-1])

if __name__ == "__main__":
    unittest.main()

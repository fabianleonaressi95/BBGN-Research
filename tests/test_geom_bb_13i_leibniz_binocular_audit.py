import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "certificates" / "geom_bb_13i_leibniz_binocular_audit.py"
SPEC = importlib.util.spec_from_file_location("geom_bb_13i_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class LeibnizBinocularAuditTests(unittest.TestCase):
    def test_exact_audit(self):
        MODULE.main()

    def test_rotation_generators_are_skew(self):
        K = [[0,0,0],[0,0,-1],[0,1,0]]
        self.assertTrue(MODULE.skew(K))

if __name__ == "__main__":
    unittest.main()

import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "certificates" / "geom_bb_13j_lorentz_tetrad_audit.py"
SPEC = importlib.util.spec_from_file_location("geom_bb_13j_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class LorentzTetradAuditTests(unittest.TestCase):
    def test_exact_rational_audit(self):
        MODULE.main()

    def test_boost_generator_is_lorentz_but_not_euclidean_skew(self):
        Kx = [[0,1,0,0],[1,0,0,0],[0,0,0,0],[0,0,0,0]]
        self.assertTrue(MODULE.lorentz_generator_ok(Kx))
        self.assertNotEqual(MODULE.tr(Kx), MODULE.scale(-1, Kx))

if __name__ == "__main__":
    unittest.main()

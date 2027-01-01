import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location(
    "geom_bb_13m_audit",
    Path(__file__).resolve().parents[1] / "certificates" / "geom_bb_13m_multiplicity_audit.py",
)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

class TestGeomBB13M(unittest.TestCase):
    def test_exact_audit(self):
        MOD.main()

if __name__ == "__main__":
    unittest.main()

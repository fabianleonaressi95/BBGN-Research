import unittest
import subprocess, sys
class TestFanoCanonicalSix(unittest.TestCase):
    def test_exact_audit(self):
        p = subprocess.run([sys.executable, "certificates/geom_bb_13b_canonical_six.py"],
                           check=True, capture_output=True, text=True)
        self.assertIn("GEOM-BB-13B EXACT PASS", p.stdout)
if __name__ == "__main__":
    unittest.main()

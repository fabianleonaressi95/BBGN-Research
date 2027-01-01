import subprocess, sys, unittest

class TestFanoQ6MajoranaIntertwiner(unittest.TestCase):
    def test_exact_representation_audit(self):
        p=subprocess.run([sys.executable,
            "certificates/geom_bb_13c_fano_q6_majorana.py"],
            check=True,capture_output=True,text=True)
        self.assertIn("GEOM-BB-13C EXACT RATIONAL PASS",p.stdout)

if __name__ == "__main__":
    unittest.main()

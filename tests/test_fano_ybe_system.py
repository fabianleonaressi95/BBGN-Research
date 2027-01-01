import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from fano_ybe_system import build_report
class FanoYbeSystemTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.r=build_report()
 def test_group_orbitals(self):
  self.assertEqual(self.r["group_order"],168); self.assertEqual(self.r["orbital_count"],25)
 def test_equations_generated(self):
  self.assertGreater(self.r["hecke_equation_count"],0); self.assertGreater(self.r["braid_equation_count"],0)
  self.assertEqual(self.r["variable_count"],26)
 def test_identity_flip_candidates(self):
  for c in self.r["candidate_checks"].values():
   for v in c.values(): self.assertTrue(v["hecke"] and v["braid"])
if __name__=="__main__": unittest.main()

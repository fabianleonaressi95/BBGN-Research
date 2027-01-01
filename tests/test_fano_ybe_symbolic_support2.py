import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from fano_ybe_system import gl32,orbital_index,hecke_equations,braid_equations
from fano_ybe_symbolic_support2 import classify_support

class SymbolicSupportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        g=gl32(); _,orb=orbital_index(g)
        cls.h=hecke_equations(orb,g); _,cls.b=braid_equations(g,orb)
    def test_identity_support_is_not_excluded(self):
        r=classify_support((0,),self.h,self.b)
        self.assertFalse(r["unit_ideal_q_nonzero"])
    def test_arbitrary_two_coefficient_support_is_symbolic(self):
        r=classify_support((0,10),self.h,self.b)
        self.assertIn("groebner_basis_size",r)
        self.assertEqual(r["support"],[0,10])

if __name__=="__main__": unittest.main()

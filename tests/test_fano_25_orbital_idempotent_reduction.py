import sys
from pathlib import Path
import unittest
from fractions import Fraction
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from fano_25_orbital_idempotent_reduction import (
    gl32,orbital_index,structure_constants,multiply_coeffs,run_audit
)

class OrbitalIdempotentReductionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.group=gl32()
        cls.reps,cls.orb=orbital_index(cls.group)
        cls.C=structure_constants(cls.reps,cls.orb)

    def test_exact_dimensions_and_structure_constants(self):
        report=run_audit()
        self.assertEqual(report["group_order"],168)
        self.assertEqual(report["orbital_count"],25)
        self.assertEqual(report["idempotent_equation_count"],25)
        self.assertGreater(report["structure_constant_nonzero_count"],0)

    def test_unit(self):
        unit=[0]*25
        unit[0]=unit[7]=1
        for i in range(25):
            basis=[0]*25
            basis[i]=1
            self.assertEqual(multiply_coeffs(unit,basis,self.C),basis)
            self.assertEqual(multiply_coeffs(basis,unit,self.C),basis)

    def test_known_projectors(self):
        zero=[0]*25
        identity=[0]*25
        identity[0]=identity[7]=1
        diagonal=[0]*25
        diagonal[0]=1
        signed=[Fraction(0)]*25
        signed[0]=Fraction(1)
        signed[7]=Fraction(1,2)
        signed[10]=Fraction(-1,2)
        for e in (zero,identity,diagonal,signed):
            self.assertEqual(multiply_coeffs(e,e,self.C),e)
        twice=[2*x for x in signed]
        self.assertEqual(multiply_coeffs(twice,twice,self.C),[2*x for x in twice])

if __name__=="__main__":
    unittest.main()

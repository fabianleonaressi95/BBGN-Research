import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from q6_25_orbital_ideal_export import build_ideal_data

class Q6OrbitalIdealExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=build_ideal_data()

    def test_exact_ideal_shape_and_scalar_loci(self):
        data=self.data
        self.assertEqual(data["group_order"],168)
        self.assertEqual(data["orbital_count"],25)
        self.assertEqual(data["triple_orbit_count"],6)
        self.assertEqual(len(data["idempotent_generators"]),25)
        self.assertEqual(len(data["braid_generators"]),2058)
        self.assertEqual(data["scalar_idempotents"]["zero"],[0]*25)
        self.assertEqual(data["scalar_idempotents"]["identity"][0],1)
        self.assertEqual(data["scalar_idempotents"]["identity"][7],1)
        self.assertEqual(sum(data["scalar_idempotents"]["identity"]),2)

    def test_known_non_scalar_idempotent_record(self):
        point=self.data["non_scalar_known_point_q1"]
        self.assertEqual(point["E"][0],"1")
        self.assertEqual(point["E"][7],"1/2")
        self.assertEqual(point["E"][10],"-1/2")
        self.assertEqual(point["t"],"1")

if __name__=="__main__":
    unittest.main()

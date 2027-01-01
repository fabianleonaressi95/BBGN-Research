import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from fano_orbital_commutant import verify


class FanoOrbitalCommutantTests(unittest.TestCase):
    def test_exact_orbit_certificate(self):
        group_size, orbit_count, sizes = verify()
        self.assertEqual(group_size, 168)
        self.assertEqual(orbit_count, 25)
        self.assertEqual(sizes, [1] + [42] * 13 + [168] * 11)


if __name__ == "__main__":
    unittest.main()

import unittest
from certificates.geom_bb_13f_explicit_binary_spinors import main

class ExplicitBinarySpinorTests(unittest.TestCase):
    def test_published_generators(self):
        main()

if __name__ == "__main__":
    unittest.main()

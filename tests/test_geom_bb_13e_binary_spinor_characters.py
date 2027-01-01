import unittest
from certificates.geom_bb_13e_binary_spinor_characters import DATA, main

class BinarySpinorCharacterTests(unittest.TestCase):
    def test_class_sizes_sum_to_336(self):
        self.assertEqual(sum(row[1] for row in DATA), 336)

    def test_all_eleven_exterior_square_classes(self):
        main()

if __name__ == "__main__":
    unittest.main()

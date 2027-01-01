import unittest
from certificates.geom_bb_13d_spin_obstruction import all_gl32, mat_mul, mat_vec
from itertools import product


class SpinObstructionTests(unittest.TestCase):
    def test_exact_involution_obstruction(self):
        points = [x for x in product((0, 1), repeat=3) if x != (0, 0, 0)]
        identity = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
        involutions = []
        for A in all_gl32():
            if A != identity and mat_mul(A, A) == identity:
                fixed = sum(mat_vec(A, x) == x for x in points)
                self.assertEqual(fixed, 3)
                self.assertEqual(fixed - 1, 2)
                self.assertEqual(((6 + fixed - 1) // 2,
                                  (6 - (fixed - 1)) // 2), (4, 2))
                involutions.append(A)
        self.assertEqual(len(involutions), 21)


if __name__ == "__main__":
    unittest.main()

import unittest

from scripts.audits.q6_kim_open_problems_30_32 import audit


class Q6KimOpenProblemsTests(unittest.TestCase):
    def test_problem_630_first_open_case_is_solved_exactly(self):
        result = audit()["problem_6_30_d5_m7"]
        self.assertEqual(result["length"], 14)
        self.assertEqual(result["dimension"], 6)
        self.assertEqual(result["minimum_distance"], 5)
        self.assertEqual(result["diagonal_intersection_size"], 16)
        self.assertEqual(result["zero_column_dependencies_by_size_1_to_5"]["1"], 0)
        self.assertEqual(result["zero_column_dependencies_by_size_1_to_5"]["2"], 0)
        self.assertEqual(result["zero_column_dependencies_by_size_1_to_5"]["3"], 0)
        self.assertEqual(result["zero_column_dependencies_by_size_1_to_5"]["4"], 0)

    def test_problem_631_threefold_spread_and_fano_obstruction(self):
        result = audit()["problem_6_31_s3"]
        for m, dimension in (("3", 5), ("4", 8), ("5", 11)):
            self.assertEqual(result["optimal_redundancy_cases"][m]["dimension"], dimension)
            self.assertEqual(
                result["optimal_redundancy_cases"][m]["diagonal_intersection_size"],
                2 ** int(m),
            )
        self.assertTrue(
            result["s3_m2_obstruction"]["every_two_lines_intersect_in_one_point"]
        )

    def test_problem_632_ternary_projective_star_obstruction(self):
        result = audit()["problem_6_32_q3"]
        self.assertEqual(result["q3_m4_diagonal_coherent"]["diagonal_intersection_size"], 27)
        self.assertEqual(result["q3_m5_unrestricted"]["dimension"], 7)
        self.assertEqual(result["q3_m5_unrestricted"]["minimum_distance"], 3)
        self.assertEqual(
            result["q3_m5_star_capacity_obstruction"]["maximum_diagonal_pairs"], 4
        )


if __name__ == "__main__":
    unittest.main()

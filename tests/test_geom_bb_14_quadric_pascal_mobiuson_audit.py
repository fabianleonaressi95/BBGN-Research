import unittest
import sympy as sp

from certificates.geom_bb_14_quadric_pascal_mobiuson_audit import (
    audit_a1_monodromy,
    audit_family,
    audit_pascal_brianchon,
)


class TestGeomBB14(unittest.TestCase):
    def test_family_and_fixed_conic(self):
        result = audit_family()
        self.assertEqual(result["discriminant"], "a**2 + 4*b")
        self.assertEqual(result["hessian_det"], -2)
        self.assertEqual(result["conic_det"], "-1/4")

    def test_pascal_and_brianchon_symbolically(self):
        result = audit_pascal_brianchon()
        self.assertEqual(result["pascal_determinant"], 0)
        self.assertEqual(result["brianchon_determinant"], 0)
        self.assertEqual(result["parameters"], 6)

    def test_a1_sign_monodromy(self):
        result = audit_a1_monodromy()
        self.assertEqual(result["endpoint_scalar"], -1)
        self.assertEqual(result["vanishing_H2_monodromy"], -1)


if __name__ == "__main__":
    unittest.main()

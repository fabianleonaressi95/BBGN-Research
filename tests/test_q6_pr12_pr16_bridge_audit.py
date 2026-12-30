import json
import unittest
from pathlib import Path

from scripts.audits.q6_pr12_pr16_bridge_audit import (
    A_VECS,
    B_VECS,
    EPS,
    MU,
    audit_cartan_diagonal_transport,
    audit_cochain_map_and_schur,
    audit_correspondence_and_dimensions,
    certify_endpoint_inertia,
)

REPO = Path(__file__).resolve().parents[1]
CERT_PATH = REPO / "certificates" / "Q6_PR12_PR16_BRIDGE_AUDIT.json"


class Q6PR12PR16BridgeAuditTests(unittest.TestCase):
    def test_correspondence_and_dimensions(self):
        res = audit_correspondence_and_dimensions()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        self.assertEqual(res["freudenthal_simplex_counts"], [64, 592, 1440, 960])
        self.assertEqual(res["pr12_family_A_dims"], [64, 1720, 5136, 3696])
        self.assertEqual(res["pr12_family_B_dims"], [64, 1712, 5088, 3648])
        self.assertEqual(res["pr16_cubical_dims"], {"C0": 192, "C1": 576, "C2": 720})
        self.assertTrue(res["inclusion_maps_strictly_block_diagonal"])

    def test_cartan_diagonal_transport(self):
        res = audit_cartan_diagonal_transport()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        flat = res["regimes"]["flat_teleparallel"]
        self.assertEqual(flat["both_zero"], 144)
        self.assertEqual(flat["torsion_only"], 96)
        self.assertEqual(flat["curvature_only"], 0)
        self.assertEqual(flat["curvature_and_torsion_nonzero"], 0)

        curved = res["regimes"]["curved_cayley_bbgn"]
        self.assertEqual(curved["both_zero"], 0)
        self.assertEqual(curved["torsion_only"], 16)
        self.assertEqual(curved["curvature_only"], 0)
        self.assertEqual(curved["curvature_and_torsion_nonzero"], 224)

    def test_cochain_map_and_schur(self):
        res = audit_cochain_map_and_schur()
        self.assertEqual(res["epistemic_status"], "EXACT_CERTIFICATE")
        self.assertEqual(res["flat_torsion_free_cochain_map_mismatches"], 0)
        exhaustive = res["flat_torsion_free_cochain_map_exhaustive_basis_audit"]
        self.assertEqual(exhaustive["edge_fibre_matrix_checks"], 1200)
        self.assertEqual(exhaustive["mismatches"], 0)
        self.assertEqual(exhaustive["edge_fibre_basis_coordinates_checked"], 1440)
        self.assertEqual(res["curved_cartan_residual_identity_matches"], 240)
        self.assertEqual(res["schur_diagonal_elimination_mismatches"], 0)
        self.assertFalse(res["pr16_is_schur_or_restriction_of_pr12"])

    def test_exact_inertia_endpoints(self):
        # The workflow runs the expensive exact audit once before unittest.
        # Tests validate that generated certificate instead of rebuilding four
        # 1.7k-dimensional matrices a second time.
        data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
        endpoints = data["exact_inertia_endpoints"]["endpoints"]
        self.assertEqual(
            [ep["inertia"]["negative"] for ep in endpoints],
            [7, 6, 6, 7],
        )
        self.assertEqual(
            [(ep["inertia"]["positive"], ep["inertia"]["negative"], ep["inertia"]["zero"])
             for ep in endpoints],
            [(1713, 7, 0), (1714, 6, 0), (1706, 6, 0), (1705, 7, 0)],
        )
        expected_sha = {
            "A_left": "6b12811f053439d3759ff201405d245985ce92c2eaab1549b014a825f2c11a52",
            "A_right": "35ecb60988f1f300d48e5a60b2cb69737419c8f81034267518443c51d22426bf",
            "B_left": "a0d7ef052a6db1df35c933be7b74f6ad777e79c1dc3f6a89ea58384ac78f6eeb",
            "B_right": "82826ae4b707ea8e0af2b362707d873e229b5ffcb28552c8ce7ca853fbc7b841",
        }
        self.assertEqual({ep["label"]: ep["canonical_coo_sha256"] for ep in endpoints}, expected_sha)
        for ep in endpoints:
            for comp in ep["components"]:
                self.assertEqual(comp["failed_gershgorin_rows"], 0)

    def test_antipodal_J_commutation_exact_over_Q(self):
        from scripts.audits.q6_pr12_pr16_bridge_audit import (
            build_pencil_q,
            local_basis_12,
            support_12,
        )

        M, _, levels = build_pencil_q(A_VECS, EPS[0], MU[0])
        basis_cache = {}
        vec_global = []
        vec_meta = []
        offset = 0
        for e in levels[1]:
            sd = support_12(e)
            if sd not in basis_cache:
                basis_cache[sd] = local_basis_12(A_VECS, sd)
            B = basis_cache[sd]
            for c in range(1, len(B[0])):
                vec_global.append(offset + c)
                vec_meta.append((e, c))
            offset += len(B[0])

        g2loc = {g: i for i, g in enumerate(vec_global)}
        edge_to_locs = {}
        for loc, (e, _) in enumerate(vec_meta):
            edge_to_locs.setdefault(e, []).append(loc)

        perm = {}
        for loc, (e, c) in enumerate(vec_meta):
            je = tuple(sorted((tuple(1 - b for b in e[0]), tuple(1 - b for b in e[1]))))
            perm[loc] = edge_to_locs[je][c - 1]

        for (i, j), v in M.items():
            if i in g2loc and j in g2loc:
                li, lj = g2loc[i], g2loc[j]
                pi, pj = vec_global[perm[li]], vec_global[perm[lj]]
                self.assertEqual(M.get((pi, pj), 0), v)


    def test_kim_six_hexagram_diagonal_coherent_code(self):
        # Kim, Propositions 4.5-4.6 and Corollary 4.7.
        def span(generators):
            out = {0}
            for g in generators:
                out |= {x ^ g for x in tuple(out)}
            return out

        # The displayed string is ordered from the bottom line upward:
        # its first character is coordinate/bit 0 of (L | R).
        def word(s):
            return sum(int(ch) << i for i, ch in enumerate(s))

        def reverse6(x):
            return sum(((x >> i) & 1) << (5 - i) for i in range(6))

        ca_generators = [word(s) for s in ("101101", "011011", "000111")]
        dual_generators = [word(s) for s in ("101101", "011011", "111000")]
        ca = span(ca_generators)
        ca_dual = span(dual_generators)

        # The six-bit cube is the set of all ordered lower/upper trigram pairs.
        hexagrams = {
            (tuple((x >> k) & 1 for k in range(3)),
             tuple((x >> k) & 1 for k in range(3, 6)))
            for x in range(64)
        }
        self.assertEqual(len(hexagrams), 64)

        diagonal = {x for x in range(64)
                    if (x & 0b111) == ((x >> 3) & 0b111)}
        even_diagonal = {
            x for x in diagonal
            if ((x & 1) + ((x >> 1) & 1) + ((x >> 2) & 1)) % 2 == 0
        }
        self.assertEqual(len(diagonal), 8)
        self.assertEqual(len(ca), 8)
        self.assertEqual(len(ca_dual), 8)
        self.assertEqual(ca & diagonal, even_diagonal)
        self.assertEqual(ca & ca_dual, even_diagonal)
        self.assertEqual(len(even_diagonal), 4)

        # Minimum Hamming distance is exactly three.
        weights = [((x ^ y).bit_count()) for x in ca for y in ca if x != y]
        self.assertEqual(min(weights), 3)

        # Reversing the six line positions exchanges the code and its dual.
        self.assertEqual({reverse6(x) for x in ca}, ca_dual)

        # K'un is the zero word; Ch'ien lies in the unique deep-hole coset
        # CA + 001001 described in Kim's six-bit case.
        self.assertIn(0, ca)
        deep_holes = {x ^ word("001001") for x in ca}
        self.assertIn(word("111111"), deep_holes)
        self.assertNotIn(int("111111", 2), ca)

    def test_certificate_json_matches_expected(self):
        self.assertTrue(CERT_PATH.exists())
        data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["exact_inertia_endpoints"]["negative_eigenvalue_pattern"], [7, 6, 6, 7])
        exhaustive = data["cochain_map_and_schur"]["flat_torsion_free_cochain_map_exhaustive_basis_audit"]
        self.assertEqual(exhaustive, {
            "edge_fibre_matrix_checks": 1200,
            "edge_fibre_basis_coordinates_checked": 1440,
            "mismatches": 0,
        })


if __name__ == "__main__":
    unittest.main()

import unittest
from neural_network.q6_geometry import (
    N_STATES, antipode, antipodal_orbit_split, audit, bits_of,
    exchange_hemispheres, flip_channel, golden_exchange_matrix,
    induced_edges, paired_golden_projection, squares, state_of, vertices,
)
class Q6GeometryTests(unittest.TestCase):
    def test_exact_finite_counts(self):
        self.assertEqual(len(vertices()),64); self.assertEqual(len(squares()),240)
        self.assertEqual(audit()["edges"],192); self.assertEqual(audit()["degree"],6)
    def test_antipodal_split_is_disjoint_and_complete(self):
        split=antipodal_orbit_split(23); groups=[set(v) for v in split.values()]
        self.assertEqual([len(v) for v in groups],[40,12,12])
        self.assertFalse(groups[0]&groups[1]); self.assertFalse(groups[0]&groups[2]); self.assertFalse(groups[1]&groups[2])
        self.assertEqual(set.union(*groups),set(range(N_STATES)))
        for states in groups: self.assertTrue(all(antipode(s) in states for s in states))
    def test_induced_edges_stay_inside_partition(self):
        split=antipodal_orbit_split(17)
        for states in split.values():
            chosen=set(states)
            self.assertTrue(all(e.source in chosen and e.target in chosen for e in induced_edges(states)))
    def test_bit_round_trip(self):
        for s in range(N_STATES): self.assertEqual(state_of(bits_of(s)),s)
    def test_distinct_involutions(self):
        for s in range(N_STATES):
            self.assertEqual(exchange_hemispheres(exchange_hemispheres(s)),s)
            self.assertEqual(antipode(antipode(s)),s)
        self.assertNotEqual(exchange_hemispheres(0),antipode(0))
    def test_single_channel_flip(self):
        self.assertEqual(bits_of(flip_channel(0,1,0)),(0,0,1,0,0,0))
    def test_golden_transform_is_orthogonal(self):
        for l in (0,1):
            for r in (0,1):
                p,w=paired_golden_projection((l,r,0,0,0,0))
                self.assertAlmostEqual(p[0]**2+w[0]**2,l+r,places=12)
    def test_exchange_matrix_matches_coordinate_swap(self):
        m=golden_exchange_matrix()
        for b in ((0,0),(1,0),(0,1),(1,1)):
            p,w=paired_golden_projection((*b,0,0,0,0))
            ps,ws=paired_golden_projection((b[1],b[0],0,0,0,0))
            self.assertAlmostEqual(m[0][0]*p[0]+m[0][1]*w[0],ps[0],places=12)
            self.assertAlmostEqual(m[1][0]*p[0]+m[1][1]*w[0],ws[0],places=12)
    def test_exchange_matrix_is_involution(self):
        m=golden_exchange_matrix()
        for i in range(2):
            for j in range(2):
                self.assertAlmostEqual(sum(m[i][k]*m[k][j] for k in range(2)),1.0 if i==j else 0.0,places=12)
if __name__=="__main__": unittest.main()

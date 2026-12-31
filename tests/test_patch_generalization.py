import unittest
from neural_network.patch_generalization import feature_matrix, grid_patch

class PatchGeneralizationTests(unittest.TestCase):
    def test_binary_q6_is_side_two_patch(self):
        coords,edges=grid_patch((2,2,2,2,2,2))
        self.assertEqual(len(coords),64)
        self.assertEqual(len(edges),192)
    def test_rectangular_patch_counts(self):
        shape=(2,3,2,2,2,2)
        coords,edges=grid_patch(shape)
        self.assertEqual(len(coords),48)
        expected=sum((shape[i]-1) * __import__("math").prod(shape[j] for j in range(6) if j!=i)
                     for i in range(6))
        self.assertEqual(len(edges),expected)
    def test_edge_labels_are_six_axis_directions(self):
        _,edges=grid_patch((2,2,2,2,2,2))
        self.assertEqual({e[2] for e in edges},set(range(6)))
    def test_features_mask_only_selected_node_coordinate(self):
        coords,_=grid_patch((2,2,2,2,2,2))
        target=7; axis=3
        features=feature_matrix(coords,target,axis)
        self.assertEqual(len(features),64)
        self.assertTrue(all(len(row)==18 for row in features))
        self.assertEqual(features[target][axis],0.0)
        self.assertEqual(features[target][6+axis],1.0)
        self.assertEqual(sum(features[target][6:12]),1.0)
        other=8
        self.assertEqual(features[other][6:12],[0.0]*6)
        self.assertEqual(features[other][:6],list(coords[other]))
    def test_invalid_shape_rejected(self):
        with self.assertRaises(ValueError):
            grid_patch((2,2,2,2,2))
if __name__=="__main__": unittest.main()

import numpy as np
import pytest
from src.middlebury_patch_cost import patch_match_features

def test_identical_patch_has_zero_sad_and_census_and_unit_correlation():
    image=np.zeros((12,14,3),dtype=np.uint8)
    yy,xx=np.indices((12,14))
    image[:,:,0]=(xx*13+yy*7)%255
    image[:,:,1]=(xx*5+yy*19)%255
    image[:,:,2]=(xx*11+yy*3)%255
    xy=np.array([[6.,6.],[8.,7.]])
    features,valid=patch_match_features(image,image,xy,xy)
    assert valid.tolist()==[True,True]
    assert np.allclose(features[:,0],0)
    assert np.allclose(features[:,1],1,atol=1e-5)
    assert np.allclose(features[:,2],0)

def test_subpixel_bilinear_patch_shift_and_invalid_border():
    image=np.zeros((10,12,3),dtype=np.uint8)
    yy,xx=np.indices((10,12))
    image[:]=np.stack((xx*10,yy*10,(xx+yy)*5),axis=-1)
    left_xy=np.array([[5.,5.],[0.,0.]])
    right_xy=np.array([[4.5,5.],[0.,0.]])
    features,valid=patch_match_features(image,image,left_xy,right_xy)
    assert valid.tolist()==[True,False]
    assert features[0,0]>0
    assert 0<=features[0,2]<=1

def test_rejects_bad_coordinate_shape():
    image=np.zeros((8,8,3),dtype=np.uint8)
    with pytest.raises(ValueError):
        patch_match_features(image,image,np.zeros((2,3)),np.zeros((2,3)))

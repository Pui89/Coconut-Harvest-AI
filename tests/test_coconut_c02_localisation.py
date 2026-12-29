import numpy as np
from tools.coconut_c02_localisation import localise
K=[[500,0,320],[0,500,240],[0,0,1]]
T=np.eye(4).tolist()
def test_center_pixel_maps_to_camera_axis():
 r=localise(320,240,4,K,T)
 assert r["status"]=="ESTIMATE_WITH_UNCERTAINTY"
 assert np.allclose(r["world_xyz_m"],[0,0,4])
def test_uncertainty_increases_with_depth():
 a=localise(320,240,2,K,T);b=localise(320,240,8,K,T)
 assert b["three_sigma_max_axis_radius_m"]>a["three_sigma_max_axis_radius_m"]
def test_missing_depth_fails_closed():
 assert localise(320,240,None,K,T)["status"]=="UNKNOWN"
def test_stale_timestamp_fails_closed():
 assert localise(320,240,4,K,T,timestamp_age_s=1)["reason"]=="stale_timestamp"
def test_high_occlusion_fails_closed():
 assert localise(320,240,4,K,T,occlusion_fraction=.9)["reason"]=="occlusion_too_high"

def test_non_orthonormal_camera_transform_fails_closed():
 bad=[row[:] for row in T];bad[0][0]=2.0
 assert localise(320,240,4,K,bad)["reason"]=="rotation_not_orthonormal"
def test_negative_uncertainty_fails_closed():
 assert localise(320,240,4,K,T,sigma_depth_m=-.1)["reason"]=="negative_uncertainty"

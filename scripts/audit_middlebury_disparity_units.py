#!/usr/bin/env python3
"""Audit Middlebury Eval3 disparity PFM units, calibration and candidate coverage."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.middlebury_eval3 import discover_scenes, load_scene_with_masks, load_scene_geometry
from src.q6_stereo_adapter import read_middlebury_calibration, bilinear_sample_rgb


def pfm_header(path):
    with Path(path).open("rb") as f:
        magic=f.readline().decode("ascii").strip()
        dims=f.readline().decode("ascii").strip()
        while not dims or dims.startswith("#"):
            dims=f.readline().decode("ascii").strip()
        scale=float(f.readline().decode("ascii").strip())
    return {"magic":magic,"dimensions":dims,"scale":scale,
            "endianness":"little" if scale<0 else "big","scale_abs":abs(scale)}


def stats(x):
    x=np.asarray(x,dtype=float)
    x=x[np.isfinite(x)]
    if not len(x): return {"count":0}
    q=np.quantile(x,[0,.01,.1,.25,.5,.75,.9,.99,1])
    return {"count":int(len(x)),"min":float(q[0]),"p01":float(q[1]),
            "p10":float(q[2]),"p25":float(q[3]),"median":float(q[4]),
            "p75":float(q[5]),"p90":float(q[6]),"p99":float(q[7]),
            "max":float(q[8]),"mean":float(np.mean(x))}



def patch_vertical_sign_audit(left,right,gt,vertical,nonocc,doffs,seed):
    radius=2
    h,w=gt.shape
    yy,xx=np.where(nonocc & np.isfinite(vertical) &
                   (np.indices(nonocc.shape)[1]>=radius) &
                   (np.indices(nonocc.shape)[1]<w-radius) &
                   (np.indices(nonocc.shape)[0]>=radius) &
                   (np.indices(nonocc.shape)[0]<h-radius))
    if not len(xx): return None
    rng=np.random.default_rng(seed)
    take=rng.choice(len(xx),size=min(256,len(xx)),replace=False)
    sx,sy=xx[take].astype(float),yy[take].astype(float)
    dx=gt[sy.astype(int),sx.astype(int)].astype(float)+float(doffs or 0.0)
    dy=vertical[sy.astype(int),sx.astype(int)].astype(float)
    offsets=np.asarray([(ox,oy) for oy in range(-radius,radius+1)
                        for ox in range(-radius,radius+1)],dtype=float)
    patch_x=sx[:,None]+offsets[None,:,0]
    patch_y=sy[:,None]+offsets[None,:,1]
    left_patch=left[patch_y.astype(int),patch_x.astype(int)].astype(float)
    coords_minus=np.stack((patch_x-dx[:,None],patch_y-dy[:,None]),axis=-1).reshape(-1,2)
    coords_plus=np.stack((patch_x-dx[:,None],patch_y+dy[:,None]),axis=-1).reshape(-1,2)
    right_minus,ok_minus=bilinear_sample_rgb(right,coords_minus)
    right_plus,ok_plus=bilinear_sample_rgb(right,coords_plus)
    n_offsets=len(offsets)
    valid=(ok_minus.reshape(len(sx),n_offsets).all(axis=1) &
           ok_plus.reshape(len(sx),n_offsets).all(axis=1))
    if not np.any(valid): return None
    lm=left_patch[valid]
    rm=right_minus.reshape(len(sx),n_offsets,3)[valid]
    rp=right_plus.reshape(len(sx),n_offsets,3)[valid]
    sad_minus=np.mean(np.abs(lm-rm),axis=(1,2))
    sad_plus=np.mean(np.abs(lm-rp),axis=(1,2))
    delta=sad_minus-sad_plus
    return {
        "pixels":int(valid.sum()),"patch_size":int(2*radius+1),
        "mean_rgb_patch_sad_yR_eq_yL_minus_dy":float(sad_minus.mean()),
        "mean_rgb_patch_sad_yR_eq_yL_plus_dy":float(sad_plus.mean()),
        "mean_minus_minus_plus_sad":float(delta.mean()),
        "median_minus_minus_plus_sad":float(np.median(delta)),
        "fraction_minus_convention_lower_sad":float(np.mean(delta<0)),
        "lower_sad_convention":"yR=yL-dy" if delta.mean()<0 else "yR=yL+dy",
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=Path("data/middlebury_eval3"))
    ap.add_argument("--output",type=Path,default=Path("reports/middlebury_disparity_units_audit.json"))
    args=ap.parse_args()
    scenes=discover_scenes(args.root)
    report={"dataset":"Middlebury Eval3 Q","scene_count":len(scenes),"scenes":[]}
    for s in scenes:
        left,right,gt,valid,nonocc=load_scene_with_masks(s)
        cal=read_middlebury_calibration(s.calibration_path)
        _, vertical = load_scene_geometry(s)
        values=gt[valid]
        vertical_stats = None
        vertical_header = None
        vertical_sign_check = None\n        vertical_patch_sign_check = None
        if vertical is not None:
            vmask = np.isfinite(vertical) & valid
            vertical_stats = stats(vertical[vmask])
            vertical_header = pfm_header(s.vertical_disparity_path)
            vertical_patch_sign_check = patch_vertical_sign_audit(
                left,right,gt,vertical,nonocc,cal.doffs,20261231+len(report["scenes"]))
            vy, vx = np.where(nonocc & np.isfinite(vertical))
            if len(vx):
                rng = np.random.default_rng(20261231 + len(report["scenes"]))
                take = rng.choice(len(vx), size=min(256,len(vx)), replace=False)
                sx, sy = vx[take].astype(float), vy[take].astype(float)
                dx = gt[sy.astype(int),sx.astype(int)].astype(float) + float(cal.doffs or 0.0)
                dy = vertical[sy.astype(int),sx.astype(int)].astype(float)
                left_rgb = left[sy.astype(int),sx.astype(int)].astype(float)
                right_minus, ok_minus = bilinear_sample_rgb(
                    right, np.column_stack((sx-dx,sy-dy)))
                right_plus, ok_plus = bilinear_sample_rgb(
                    right, np.column_stack((sx-dx,sy+dy)))
                both = ok_minus & ok_plus
                if np.any(both):
                    sad_minus = np.mean(np.abs(left_rgb[both]-right_minus[both]),axis=1)
                    sad_plus = np.mean(np.abs(left_rgb[both]-right_plus[both]),axis=1)
                    vertical_sign_check = {
                        "pixels":int(both.sum()),
                        "mean_rgb_sad_if_yR_equals_yL_minus_dy":float(sad_minus.mean()),
                        "mean_rgb_sad_if_yR_equals_yL_plus_dy":float(sad_plus.mean()),
                        "fraction_minus_convention_lower_sad":float(np.mean(sad_minus<sad_plus)),
                        "lower_sad_convention":"yR=yL-dy" if sad_minus.mean()<sad_plus.mean() else "yR=yL+dy",
                    }
        # Diagnostic hypotheses only: do not silently rescale training labels.
        scale_hypotheses={}
        for factor in (0.25,1.0,4.0,256.0,1/256.0):
            scaled=values*factor
            scale_hypotheses[str(factor)]={
                "gt":stats(scaled),
                "fraction_within_half_candidate_step_2px":float(np.mean(scaled<=1.0)),
                "fraction_within_one_candidate_step_2px":float(np.mean(scaled<=2.0)),
            }
        report["scenes"].append({
            "name":s.name,
            "left_path":str(s.left_path.relative_to(args.root)),
            "disparity_path":str(s.disparity_path.relative_to(args.root)),
            "pfm_header":pfm_header(s.disparity_path),
            "image_shape":[int(left.shape[0]),int(left.shape[1])],
            "right_shape":[int(right.shape[0]),int(right.shape[1])],
            "gt_shape":[int(gt.shape[0]),int(gt.shape[1])],
            "vertical_gt_path":str(s.vertical_disparity_path.relative_to(args.root)) if s.vertical_disparity_path else None,
            "vertical_pfm_header":vertical_header,
            "vertical_gt_stats":vertical_stats,
            "vertical_sign_check":vertical_sign_check,
            "vertical_patch_sign_check":vertical_patch_sign_check,
            "valid_pixels":int(valid.sum()),
            "nonoccluded_pixels":int(nonocc.sum()),
            "gt_stats":stats(values),
            "gt_plus_doffs_stats":stats(values + float(cal.doffs or 0.0)),
            "expected_correspondence_shift_min":float(np.min(values) + float(cal.doffs or 0.0)),
            "expected_correspondence_shift_max":float(np.max(values) + float(cal.doffs or 0.0)),
            "calibration":{
                "width":cal.width,"height":cal.height,"ndisp":cal.ndisp,
                "doffs":cal.doffs,"baseline":cal.baseline,"dyavg":cal.dyavg,"dymax":cal.dymax,
                "fx0":float(cal.cam0[0,0]),"fy0":float(cal.cam0[1,1]),
                "cx0":float(cal.cam0[0,2]),"cx1":float(cal.cam1[0,2]),
            },
            "scale_hypotheses":scale_hypotheses,
        })
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()

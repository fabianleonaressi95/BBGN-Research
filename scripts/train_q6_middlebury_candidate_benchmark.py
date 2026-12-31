#!/usr/bin/env python3
"""Leakage-safe four-way Q6 candidate-reranking benchmark on Middlebury Eval3.

This first executable experiment is horizontal-disparity only (dy=0). It uses
scene-family splits, candidate disparities independent of GT, and identical
SGD logistic budgets. The optional vertical-GT extension is deliberately not
silently imputed here.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.middlebury_eval3 import discover_scenes, load_scene_with_masks, scene_level_split, scene_family_name
from src.q6_stereo_adapter import read_middlebury_calibration, encode_stereo_correspondences, pool_q6_stereo_fano_features, q6_fano_posterior_features

def make_rows(scene, max_pixels, seed, candidate_step):
    left, right, gt, valid, nonocc = load_scene_with_masks(scene)
    calib = read_middlebury_calibration(scene.calibration_path)
    h,w = gt.shape
    # Keep a margin large enough for the largest candidate disparity.
    max_disp = min(int(calib.ndisp or 192), w-2)
    ys, xs = np.where(valid & (np.indices(valid.shape)[1] >= max_disp + 1))
    if len(xs) == 0: raise ValueError(f"no usable pixels in {scene.name}")
    rng = np.random.default_rng(seed)
    take = rng.choice(len(xs), size=min(max_pixels,len(xs)), replace=False)
    x, y = xs[take].astype(float), ys[take].astype(float)
    gt_d = gt[y.astype(int),x.astype(int)].astype(float)
    disparities = np.arange(0, max_disp+1, candidate_step, dtype=float)
    # Candidate set is fixed from calibration/range, never centred on ground truth.
    xx = np.repeat(x, len(disparities)); yy = np.repeat(y, len(disparities))
    dd = np.tile(disparities, len(x))
    pix = np.column_stack((xx,yy)); right_xy = pix - np.column_stack((dd,np.zeros_like(dd)))
    li = np.asarray(Image.open(scene.left_path).convert("RGB"),dtype=np.uint8)
    ri = np.asarray(Image.open(scene.right_path).convert("RGB"),dtype=np.uint8)
    lx = li[yy.astype(int),xx.astype(int)]
    rx = ri[right_xy[:,1].astype(int),right_xy[:,0].astype(int)]
    state, posterior = encode_stereo_correspondences(lx,rx,pix,right_xy,calib)
    pooled = pool_q6_stereo_fano_features(state,posterior)
    # Label only from GT after candidates have been fixed.
    labels = (np.abs(np.repeat(gt_d,len(disparities))-dd) <= candidate_step/2 + 1e-8).astype(int)
    # Ensure each pixel has a positive candidate: nearest grid point is within step/2.
    if np.any(np.bincount(np.repeat(np.arange(len(x)),len(disparities)),weights=labels,minlength=len(x)) < 1):
        raise AssertionError("candidate grid failed to cover a GT disparity")
    # Six typed Q6 direction energies for the metric and flat rank-two sheaf branches.
    p = posterior
    directional = np.column_stack([
        np.mean(np.abs(p - p[:,np.arange(64) ^ (1<<k)]),axis=1) for k in range(6)
    ])
    sheaf = np.column_stack([
        np.mean((p-p[:,np.arange(64) ^ (1<<k)])**2,axis=1) for k in range(6)
    ])
    # Shared 17 continuous binocular descriptors, 14 soft Fano evaluations.
    base = pooled[:,:17]
    fano = pooled[:,17:31]
    # Group id preserves pixel candidates for winner-takes-all evaluation.
    group = np.repeat(np.arange(len(x)),len(disparities))
    target = np.repeat(gt_d,len(disparities))
    return {"base":base,"anisotropic":np.column_stack((base,directional)),
            "sheaf":np.column_stack((base,sheaf)),
            "fano":np.column_stack((base,fano)),
            "labels":labels,"group":group,"gt":target,"disp":dd,
            "nonocc":np.repeat(nonocc[y.astype(int),x.astype(int)],len(disparities))}

def metrics(model, X, rows, scene):
    scores = model.predict_proba(X)[:,1]
    groups = rows["group"]; unique = np.unique(groups)
    chosen = np.asarray([np.flatnonzero(groups==g)[np.argmax(scores[groups==g])] for g in unique])
    pred, gt = rows["disp"][chosen], rows["gt"][chosen]
    epe = np.abs(pred-gt)
    return {"scene":scene,"pixels":int(len(epe)),"epe":float(epe.mean()),
            "bad1":float(np.mean(epe>1.0)),"bad3":float(np.mean(epe>3.0))}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=Path("data/middlebury_eval3"))
    ap.add_argument("--seed",type=int,default=20261231)
    ap.add_argument("--pixels-per-scene",type=int,default=96)
    ap.add_argument("--candidate-step",type=int,default=2)
    ap.add_argument("--output",type=Path,default=Path("reports/q6_middlebury_training.json"))
    args=ap.parse_args()
    scenes=discover_scenes(args.root)
    if len(scenes)<3 or any(s.calibration_path is None for s in scenes):
        raise SystemExit("Expected calibrated Middlebury Eval3 scenes; run prepare script first.")
    split=scene_level_split(scenes,seed=args.seed)
    available={s.name for s in scenes}
    data={}
    for part,members in split.items():
        data[part]=[]
        for i,s in enumerate(members):
            rows=make_rows(s,args.pixels_per_scene,args.seed+1009*i,args.candidate_step)
            data[part].append((s.name,rows))
    names=("isotropic","anisotropic","sheaf","fano")
    report={"dataset":"Middlebury Eval3 quarter-resolution","seed":args.seed,
      "candidate_step_px":args.candidate_step,"pixels_per_scene_cap":args.pixels_per_scene,
      "candidate_protocol":"calibration-bounded uniform disparity grid; no GT-centred proposals",
      "vertical_disparity":"not used in this first horizontal-only run; dy=0",
      "split_scene_names":{k:[s.name for s in v] for k,v in split.items()},"models":{}}
    for name in names:
        trainX=np.concatenate([r[name] for _,r in data["train"]])
        trainY=np.concatenate([r["labels"] for _,r in data["train"]])
        # Same optimizer, regularization, epochs and random seed for all four feature families.
        model=make_pipeline(StandardScaler(),SGDClassifier(loss="log_loss",alpha=1e-4,
            max_iter=1200,tol=1e-5,random_state=args.seed,class_weight="balanced"))
        model.fit(trainX,trainY)
        val=[metrics(model,r[name],r,s) for s,r in data["validation"]]
        test=[metrics(model,r[name],r,s) for s,r in data["test"]]
        report["models"][name]={"validation_per_scene":val,"test_per_scene":test,
          "validation_scene_mean":{"epe":float(np.mean([x["epe"] for x in val])),
            "bad1":float(np.mean([x["bad1"] for x in val])),"bad3":float(np.mean([x["bad3"] for x in val]))},
          "test_scene_mean":{"epe":float(np.mean([x["epe"] for x in test])),
            "bad1":float(np.mean([x["bad1"] for x in test])),"bad3":float(np.mean([x["bad3"] for x in test]))}}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()

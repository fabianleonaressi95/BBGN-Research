#!/usr/bin/env python3
"""Leakage-safe five-way Q6/Majorana 2D candidate-reranking benchmark on Middlebury Eval3.

It uses scene-family splits, calibration-bounded horizontal and vertical
candidate grids independent of GT, PFM disparity labels, and matched SGD
logistic budgets. Both vertical-GT sign conventions are evaluated separately.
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
from src.middlebury_eval3 import discover_scenes, load_scene_with_masks, load_scene_geometry, scene_level_split, scene_family_name
from src.q6_stereo_adapter import read_middlebury_calibration, encode_stereo_correspondences, pool_q6_stereo_fano_features, q6_fano_posterior_features, bilinear_sample_rgb, middlebury_right_coordinates
from src.middlebury_patch_cost import patch_match_features


def majorana_operator_and_exchange():
    """Build the certified local K_T on Lambda*(R^6), in blocked L|R basis."""
    K = np.zeros((64,64), dtype=float)
    triples=((0,1,2,1.0),(3,4,5,-1.0))
    def parity(seq):
        inv=sum(1 for i in range(len(seq)) for j in range(i+1,len(seq)) if seq[i]>seq[j])
        return -1.0 if inv%2 else 1.0
    for mask in range(64):
        occupied=[i for i in range(6) if mask&(1<<i)]
        for triple in triples:
            indices=triple[:3]
            if any(mask&(1<<i) for i in indices): continue
            seq=list(indices)+occupied
            target=sum(1<<i for i in sorted(seq))
            K[target,mask]+=triple[3]*parity(seq)
    K=K+K.T
    S=np.zeros((64,64),dtype=float)
    perm={i:(i+3)%6 for i in range(6)}
    for mask in range(64):
        src=[i for i in range(6) if mask&(1<<i)]
        mapped=[perm[i] for i in src]
        target=sum(1<<i for i in mapped)
        S[target,mask]=parity(mapped)
    assert np.allclose(K,K.T)
    assert np.linalg.matrix_rank(K)==28
    assert np.isclose(np.trace(K@K),32.0)
    assert np.allclose(S@S,np.eye(64))
    assert np.allclose(S@K@S.T,-K)
    return K,S


def majorana_stereo_features(posterior):
    """Apply local K_T after exact interleaved-to-(L_X,L_Y,L_Z|R_X,R_Y,R_Z) permutation."""
    p=np.asarray(posterior,dtype=float)
    if p.ndim!=2 or p.shape[1]!=64 or not np.allclose(p.sum(axis=1),1.0):
        raise ValueError("posterior must be a normalized (N,64) Q6 distribution")
    # Canonical Q6 bits are interleaved (LX,RX,LY,RY,LZ,RZ);
    # the exterior torsion certificate uses blocked (LX,LY,LZ,RX,RY,RZ).
    to_blocked=np.empty(64,dtype=int)
    for q in range(64):
        b=[(q>>i)&1 for i in range(6)]
        qb=b[0]|(b[2]<<1)|(b[4]<<2)|(b[1]<<3)|(b[3]<<4)|(b[5]<<5)
        to_blocked[q]=qb
    pb=np.zeros_like(p)
    pb[:,to_blocked]=p
    K,S=majorana_operator_and_exchange()
    kp=pb@K.T
    pe=0.5*(pb+pb@S.T)
    po=0.5*(pb-pb@S.T)
    # Features preserve the full local K_T response and the two exchange sectors.
    return np.column_stack((kp, np.linalg.norm(pe,axis=1),
                            np.linalg.norm(po,axis=1),
                            np.linalg.norm(kp,axis=1)))

def make_rows(scene, max_pixels, seed, candidate_step, candidate_dy_step, vertical_gt_sign):
    left, right, gt, valid, nonocc = load_scene_with_masks(scene)
    calib, vertical = load_scene_geometry(scene)
    h,w = gt.shape
    if calib.width is not None and (calib.width != w or calib.height != h):
        raise ValueError(
            f"{scene.name}: calibration dimensions {calib.width}x{calib.height} "
            f"do not match Q images {w}x{h}; refusing implicit rescaling"
        )
    if not np.isfinite(candidate_dy_step) or candidate_dy_step <= 0:
        raise ValueError("candidate_dy_step must be finite and positive")
    dymax = calib.dymax
    if dymax is None or not np.isfinite(dymax) or dymax < 0:
        raise ValueError(f"{scene.name}: a finite nonnegative calibration dymax is required")
    if vertical is None:
        if dymax > 1e-8:
            raise ValueError(f"{scene.name}: dymax={dymax} but disp0GTy.pfm is missing")
        gt_dy = np.zeros_like(gt,dtype=float)
    else:
        gt_dy = np.asarray(vertical,dtype=float) * int(vertical_gt_sign)
        if gt_dy.shape != gt.shape:
            raise ValueError(f"{scene.name}: vertical GT shape mismatch")
        valid &= np.isfinite(gt_dy)
        if np.max(np.abs(gt_dy[valid])) > dymax + 1e-3:
            raise ValueError(f"{scene.name}: vertical GT exceeds calibrated dymax")
    max_disp = min(int(calib.ndisp or 192)-1, w-2)
    disparities = np.arange(0.0, max_disp + candidate_step*0.5, candidate_step, dtype=float)
    candidate_dx = disparities
    dy_bound = np.ceil(dymax/candidate_dy_step - 1e-12)*candidate_dy_step
    dy_grid = (np.arange(-dy_bound,dy_bound+candidate_dy_step*0.5,candidate_dy_step,dtype=float)
               if dy_bound > 0 else np.asarray([0.0]))
    patch_radius = 2
    # Keep the complete 5x5 left and right windows inside both images.
    min_x = max(patch_radius, int(np.ceil(np.max(candidate_dx))) + patch_radius)
    max_x = min(w-1-patch_radius, int(np.floor(w-1 + np.min(candidate_dx))) - patch_radius)
    min_y = max(patch_radius, int(np.ceil(np.max(dy_grid))) + patch_radius)
    max_y = min(h-1-patch_radius, int(np.floor(h-1 + np.min(dy_grid))) - patch_radius)
    yy_all, xx_all = np.indices(valid.shape)
    keep = valid & (xx_all >= min_x) & (xx_all <= max_x) & (yy_all >= min_y) & (yy_all <= max_y)
    ys, xs = np.where(keep)
    if len(xs) == 0:
        raise ValueError(f"no usable pixels in {scene.name}")
    rng = np.random.default_rng(seed)
    take = rng.choice(len(xs), size=min(max_pixels,len(xs)), replace=False)
    x, y = xs[take].astype(float), ys[take].astype(float)
    gt_d = gt[y.astype(int),x.astype(int)].astype(float)
    gt_dy_selected = gt_dy[y.astype(int),x.astype(int)].astype(float)
    # Candidate Cartesian product is calibration-bounded and GT-independent.
    dm, dym = np.meshgrid(disparities,dy_grid,indexing="ij")
    pair_d, pair_dy = dm.ravel(), dym.ravel()
    per_pixel = len(pair_d)
    xx = np.repeat(x,per_pixel); yy = np.repeat(y,per_pixel)
    dd = np.tile(pair_d,len(x)); ddy = np.tile(pair_dy,len(x))
    pix = np.column_stack((xx,yy))
    right_xy = middlebury_right_coordinates(pix,dd,ddy)
    li = np.asarray(Image.open(scene.left_path).convert("RGB"),dtype=np.uint8)
    ri = np.asarray(Image.open(scene.right_path).convert("RGB"),dtype=np.uint8)
    lx = li[yy.astype(int),xx.astype(int)]
    rx, right_in_bounds = bilinear_sample_rgb(ri,right_xy)
    if not np.all(right_in_bounds):
        raise AssertionError("calibrated 2D candidate margin admitted out-of-bounds right samples")
    state, posterior = encode_stereo_correspondences(lx,rx,pix,right_xy,calib)
    pooled = pool_q6_stereo_fano_features(state,posterior)
    patch_features, patch_valid = patch_match_features(li,ri,pix,right_xy,radius=patch_radius)
    if not np.all(patch_valid):
        raise AssertionError("5x5 patch margin admitted an invalid correspondence")
    gt_d_rep=np.repeat(gt_d,per_pixel)
    gt_dy_rep=np.repeat(gt_dy_selected,per_pixel)
    labels=((np.abs(gt_d_rep-dd)<=candidate_step/2+1e-8) &
            (np.abs(gt_dy_rep-ddy)<=candidate_dy_step/2+1e-8)).astype(int)
    group=np.repeat(np.arange(len(x)),per_pixel)
    positive_counts=np.bincount(group,weights=labels,minlength=len(x))
    if np.any(positive_counts < 1):
        raise AssertionError("2D candidate grid failed to cover a GT correspondence")
    p=posterior
    directional=np.column_stack([
        np.mean(np.abs(p-p[:,np.arange(64)^(1<<k)]),axis=1) for k in range(6)
    ])
    sheaf=np.column_stack([
        np.mean((p-p[:,np.arange(64)^(1<<k)])**2,axis=1) for k in range(6)
    ])
    base=np.column_stack((pooled[:,:17],patch_features))
    fano=pooled[:,17:31]
    majorana=majorana_stereo_features(posterior)
    return {"base":base,"anisotropic":np.column_stack((base,directional)),
            "sheaf":np.column_stack((base,sheaf)),
            "fano":np.column_stack((base,fano)),
            "majorana":np.column_stack((base,majorana)),
            "labels":labels,"group":group,"gt":gt_d_rep,"disp":dd,
            "gt_dy":gt_dy_rep,"dy":ddy,
            "nonocc":np.repeat(nonocc[y.astype(int),x.astype(int)],per_pixel),
            "sad":patch_features[:,0],"patch_features":patch_features,
            "candidate_diagnostics":{
                "pixels":int(len(x)),"candidate_count_per_pixel":int(per_pixel),
                "positive_candidates_min":int(positive_counts.min()),
                "positive_candidates_max":int(positive_counts.max()),
                "horizontal_candidate_count":int(len(disparities)),
                "vertical_candidate_count":int(len(dy_grid)),
                "vertical_grid_min":float(dy_grid.min()),"vertical_grid_max":float(dy_grid.max()),
                "calibration_dymax":float(dymax),"vertical_gt_sign_hypothesis":int(vertical_gt_sign),
            }}

def metrics_from_scores(scores, rows, scene):
    scores=np.asarray(scores,dtype=float)
    groups=rows["group"]; unique=np.unique(groups)
    chosen=np.asarray([np.flatnonzero(groups==g)[np.argmax(scores[groups==g])] for g in unique])
    first=np.asarray([np.flatnonzero(groups==g)[0] for g in unique])
    pred, gt = rows["disp"][chosen], rows["gt"][chosen]
    pred_y, gt_y = rows["dy"][chosen], rows["gt_dy"][chosen]
    err_x=pred-gt; err_y=pred_y-gt_y
    epe_x=np.abs(err_x); epe_y=np.abs(err_y)
    epe=np.sqrt(err_x**2+err_y**2)
    nonocc=rows["nonocc"][first].astype(bool)
    epe_noc=epe[nonocc]
    counts=np.bincount(groups,weights=rows["labels"],minlength=len(unique))
    return {
        "scene":scene,"pixels":int(len(epe)),
        "epe":float(epe.mean()),"bad1":float(np.mean(epe>1.0)),
        "bad3":float(np.mean(epe>3.0)),
        "epe_horizontal":float(epe_x.mean()),"epe_vertical":float(epe_y.mean()),
        "nonoccluded_pixels":int(nonocc.sum()),
        "epe_nonoccluded":float(epe_noc.mean()) if len(epe_noc) else None,
        "bad1_nonoccluded":float(np.mean(epe_noc>1.0)) if len(epe_noc) else None,
        "bad3_nonoccluded":float(np.mean(epe_noc>3.0)) if len(epe_noc) else None,
        "candidate_count_per_pixel":int(rows["candidate_diagnostics"]["candidate_count_per_pixel"]),
        "positive_candidates_min":int(counts.min()),
        "positive_candidates_max":int(counts.max()),
        "predicted_disparity":pred.tolist(),"ground_truth_disparity":gt.tolist(),
        "predicted_vertical_disparity":pred_y.tolist(),
        "ground_truth_vertical_disparity":gt_y.tolist(),
        "_candidate_scores":scores,"_selected_index":chosen,
    }


def metrics(model, X, rows, scene):
    return metrics_from_scores(model.predict_proba(X)[:,1],rows,scene)


def feature_diagnostics(X):
    X=np.asarray(X,dtype=float)
    variances=np.var(X,axis=0)
    # Numerical rank is computed after centering; standardized columns with
    # zero variance are excluded by the scale-aware tolerance.
    centered=X-X.mean(axis=0,keepdims=True)
    singular=np.linalg.svd(centered,compute_uv=False)
    tol=(singular[0] if len(singular) else 0.0)*max(centered.shape)*np.finfo(float).eps
    rank=int(np.sum(singular>tol))
    return {
        "rows":int(X.shape[0]),"columns":int(X.shape[1]),
        "numerical_rank":rank,
        "zero_variance_columns":np.flatnonzero(variances<=1e-14).astype(int).tolist(),
        "column_variance_min":float(variances.min()),
        "column_variance_median":float(np.median(variances)),
        "column_variance_max":float(variances.max()),
    }


def pairwise_diagnostics(results):
    names=list(results); out={}
    for i,a in enumerate(names):
        for b in names[i+1:]:
            per_scene={}; joint=[]; horizontal=[]; vertical=[]; correlations=[]
            for (scene_a,ra),(scene_b,rb) in zip(results[a],results[b]):
                if scene_a!=scene_b: raise AssertionError("model scene ordering diverged")
                pa=np.asarray(ra["predicted_disparity"]); pb=np.asarray(rb["predicted_disparity"])
                ya=np.asarray(ra["predicted_vertical_disparity"]); yb=np.asarray(rb["predicted_vertical_disparity"])
                hx=pa==pb; vy=ya==yb; agree=hx&vy
                horizontal.extend(hx.tolist()); vertical.extend(vy.tolist()); joint.extend(agree.tolist())
                sa=ra["_candidate_scores"]; sb=rb["_candidate_scores"]
                corr=float(np.corrcoef(sa,sb)[0,1]) if np.std(sa)>0 and np.std(sb)>0 else None
                if corr is not None: correlations.append(corr)
                per_scene[scene_a]={
                    "selected_2d_disparity_agreement":float(np.mean(agree)),
                    "selected_horizontal_agreement":float(np.mean(hx)),
                    "selected_vertical_agreement":float(np.mean(vy)),
                    "candidate_score_pearson":corr,
                }
            out[f"{a}__vs__{b}"]={
                "selected_2d_disparity_agreement":float(np.mean(joint)),
                "selected_horizontal_agreement":float(np.mean(horizontal)),
                "selected_vertical_agreement":float(np.mean(vertical)),
                "candidate_score_pearson_mean":float(np.mean(correlations)) if correlations else None,
                "per_scene":per_scene,
            }
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=Path("data/middlebury_eval3"))
    ap.add_argument("--seed",type=int,default=20261231)
    ap.add_argument("--pixels-per-scene",type=int,default=96)
    ap.add_argument("--candidate-step",type=float,default=0.5)
    ap.add_argument("--candidate-dy-step",type=float,default=0.5)
    ap.add_argument("--vertical-gt-sign",type=int,choices=(-1,1),default=1)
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
            rows=make_rows(s,args.pixels_per_scene,args.seed+1009*i,args.candidate_step,args.candidate_dy_step,args.vertical_gt_sign)
            data[part].append((s.name,rows))
    names=("isotropic","anisotropic","sheaf","fano","majorana")
    report={"dataset":"Middlebury Eval3 quarter-resolution","seed":args.seed,
      "candidate_step_pfm_disparity":args.candidate_step,"candidate_step_vertical_disparity":args.candidate_dy_step,"pixels_per_scene_cap":args.pixels_per_scene,
      "candidate_protocol":"calibration-bounded 2D (d,dy) grid; PFM disparity d=uL-uR so image shifts are (d,dy); doffs is used only for depth conversion; no GT-centred proposals; full 5x5 patches",
      "photometric_features":"normalized RGB 5x5 SAD, grayscale 5x5 ZNCC, and 5x5 census Hamming; right patches bilinearly sampled",
      "vertical_disparity":"2D calibrated candidate grid; y_R=y_L-d_y",
      "vertical_gt_sign_hypothesis":args.vertical_gt_sign,
      "training_mask":"non-occluded GT pixels only; test metrics reported on all-valid and non-occluded samples",
      "split_scene_names":{k:[s.name for s in v] for k,v in split.items()},"candidate_diagnostics":{part:{s:r["candidate_diagnostics"] for s,r in members} for part,members in data.items()},"models":{},"feature_diagnostics":{},"pairwise_diagnostics":{}}
    prediction_results={}
    for name in names:
        feature_key = "base" if name == "isotropic" else name
        trainX=np.concatenate([r[feature_key][r["nonocc"]] for _,r in data["train"]])
        trainY=np.concatenate([r["labels"][r["nonocc"]] for _,r in data["train"]])
        # Same optimizer, regularization, epochs and random seed for all five feature families.
        model=make_pipeline(StandardScaler(),SGDClassifier(loss="log_loss",alpha=1e-4,
            max_iter=1200,tol=1e-5,random_state=args.seed,class_weight="balanced"))
        model.fit(trainX,trainY)
        train_prob=model.predict_proba(trainX)[:,1]
        train_loss=float(-np.mean(trainY*np.log(np.clip(train_prob,1e-12,1.0))+
                                  (1-trainY)*np.log(np.clip(1-train_prob,1e-12,1.0))))
        val=[metrics(model,r[feature_key],r,s) for s,r in data["validation"]]
        test=[metrics(model,r[feature_key],r,s) for s,r in data["test"]]
        prediction_results[name]=[(scene_name,result) for (scene_name,_),result in zip(data["test"],test)]
        report["feature_diagnostics"][name]=feature_diagnostics(trainX)
        report["models"][name]={"training_log_loss":train_loss,
          "validation_per_scene":[{k:v for k,v in x.items() if not k.startswith("_")} for x in val],
          "test_per_scene":[{k:v for k,v in x.items() if not k.startswith("_")} for x in test],
          "validation_scene_mean":{"epe":float(np.mean([x["epe"] for x in val])),
            "epe_horizontal":float(np.mean([x["epe_horizontal"] for x in val])),
            "epe_vertical":float(np.mean([x["epe_vertical"] for x in val])),
            "bad1":float(np.mean([x["bad1"] for x in val])),"bad3":float(np.mean([x["bad3"] for x in val])),
            "epe_nonoccluded":float(np.mean([x["epe_nonoccluded"] for x in val])),
            "bad1_nonoccluded":float(np.mean([x["bad1_nonoccluded"] for x in val])),
            "bad3_nonoccluded":float(np.mean([x["bad3_nonoccluded"] for x in val]))},
          "test_scene_mean":{"epe":float(np.mean([x["epe"] for x in test])),
            "epe_horizontal":float(np.mean([x["epe_horizontal"] for x in test])),
            "epe_vertical":float(np.mean([x["epe_vertical"] for x in test])),
            "bad1":float(np.mean([x["bad1"] for x in test])),"bad3":float(np.mean([x["bad3"] for x in test])),
            "epe_nonoccluded":float(np.mean([x["epe_nonoccluded"] for x in test])),
            "bad1_nonoccluded":float(np.mean([x["bad1_nonoccluded"] for x in test])),
            "bad3_nonoccluded":float(np.mean([x["bad3_nonoccluded"] for x in test]))}}
    sad_test=[metrics_from_scores(-r["sad"],r,s) for s,r in data["test"]]
    report["classical_baselines"]={"gray_5x5_patch_sad":{
      "test_per_scene":[{k:v for k,v in x.items() if not k.startswith("_")} for x in sad_test],
      "test_scene_mean":{
        "epe":float(np.mean([x["epe"] for x in sad_test])),
        "bad1":float(np.mean([x["bad1"] for x in sad_test])),
        "bad3":float(np.mean([x["bad3"] for x in sad_test])),
        "epe_nonoccluded":float(np.mean([x["epe_nonoccluded"] for x in sad_test if x["epe_nonoccluded"] is not None])),
        "bad1_nonoccluded":float(np.mean([x["bad1_nonoccluded"] for x in sad_test if x["bad1_nonoccluded"] is not None])),
        "bad3_nonoccluded":float(np.mean([x["bad3_nonoccluded"] for x in sad_test if x["bad3_nonoccluded"] is not None]))}}}
    census_test=[metrics_from_scores(-r["patch_features"][:,2],r,s) for s,r in data["test"]]
    zncc_test=[metrics_from_scores(r["patch_features"][:,1],r,s) for s,r in data["test"]]
    for key, values in (("census_5x5",census_test),("zncc_5x5",zncc_test)):
        report["classical_baselines"][key]={
          "test_per_scene":[{k:v for k,v in x.items() if not k.startswith("_")} for x in values],
          "test_scene_mean":{
            "epe":float(np.mean([x["epe"] for x in values])),
            "bad1":float(np.mean([x["bad1"] for x in values])),
            "bad3":float(np.mean([x["bad3"] for x in values])),
            "epe_nonoccluded":float(np.mean([x["epe_nonoccluded"] for x in values if x["epe_nonoccluded"] is not None])),
            "bad1_nonoccluded":float(np.mean([x["bad1_nonoccluded"] for x in values if x["bad1_nonoccluded"] is not None])),
            "bad3_nonoccluded":float(np.mean([x["bad3_nonoccluded"] for x in values if x["bad3_nonoccluded"] is not None]))}}
    report["pairwise_diagnostics"]=pairwise_diagnostics(prediction_results)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()

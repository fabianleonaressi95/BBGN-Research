#!/usr/bin/env python3
"""Select a Middlebury vertical-GT sign using validation only (never test)."""
from __future__ import annotations
import argparse, json
from pathlib import Path

MODELS=("isotropic","anisotropic","sheaf","fano","majorana")

def read_validation(path):
    report=json.loads(Path(path).read_text(encoding="utf-8"))
    return {name:float(report["models"][name]["validation_scene_mean"]["epe"])
            for name in MODELS}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--plus",type=Path,required=True)
    ap.add_argument("--minus",type=Path,required=True)
    ap.add_argument("--minimum-margin",type=float,default=0.5)
    ap.add_argument("--output",type=Path,default=Path("reports/middlebury_vertical_sign_selection.json"))
    args=ap.parse_args()
    if args.minimum_margin<0:
        raise ValueError("minimum-margin must be nonnegative")
    plus=read_validation(args.plus)
    minus=read_validation(args.minus)
    plus_mean=sum(plus.values())/len(plus)
    minus_mean=sum(minus.values())/len(minus)
    margin=abs(plus_mean-minus_mean)
    selected=(1 if plus_mean<minus_mean else -1) if margin>=args.minimum_margin else None
    result={
        "selection_basis":"mean validation 2D EPE across five variants only",
        "test_metrics_read":False,
        "minimum_margin_q_pixels":args.minimum_margin,
        "validation_mean_epe_sign_plus":plus_mean,
        "validation_mean_epe_sign_minus":minus_mean,
        "absolute_validation_margin":margin,
        "per_model_validation_epe_sign_plus":plus,
        "per_model_validation_epe_sign_minus":minus,
        "selected_vertical_gt_sign":selected,
        "status":"SELECTED" if selected is not None else "INCONCLUSIVE",
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()

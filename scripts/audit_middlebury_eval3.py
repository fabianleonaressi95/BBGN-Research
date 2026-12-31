#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.middlebury_eval3 import (
    discover_scenes, load_scene_with_masks, load_scene_geometry, scene_level_split,
)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/middlebury_eval3"))
    parser.add_argument("--seed", type=int, default=20261231)
    args = parser.parse_args()
    scenes = discover_scenes(args.root)
    if not scenes:
        raise SystemExit("No complete im0/im1/disp0GT PFM scenes found.")
    groups = scene_level_split(scenes, seed=args.seed)
    report = {"dataset": "Middlebury Stereo Evaluation v3 quarter resolution",
              "seed": args.seed, "scene_count": len(scenes), "splits": {}}
    for split, members in groups.items():
        rows = []
        for scene in members:
            left, right, disp, valid, nonocc = load_scene_with_masks(scene)
            calibration, vertical = (
                load_scene_geometry(scene) if scene.calibration_path else (None, None)
            )
            rows.append({
                "scene": str(scene.left_path.relative_to(args.root)),
                "shape": list(disp.shape),
                "valid_pixels_all_gt": int(valid.sum()),
                "valid_fraction_all_gt": float(valid.mean()),
                "nonoccluded_pixels": int(nonocc.sum()),
                "has_calibration": calibration is not None,
                "has_vertical_disparity_gt": vertical is not None,
                "left_shape": list(left.shape),
                "right_shape": list(right.shape),
            })
        report["splits"][split] = rows
    names = {k: {r["scene"] for r in v} for k, v in report["splits"].items()}
    assert names["train"].isdisjoint(names["validation"])
    assert names["train"].isdisjoint(names["test"])
    assert names["validation"].isdisjoint(names["test"])
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()

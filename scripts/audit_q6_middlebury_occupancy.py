#!/usr/bin/env python3
"""Audit real Middlebury ray-pair occupancy in the canonical 64-state Q6 lift."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.middlebury_eval3 import (  # noqa: E402
    discover_scenes, load_scene_with_masks, load_scene_geometry, scene_level_split,
)
from src.q6_stereo_adapter import pinhole_rays, soft_q6_state_probabilities  # noqa: E402
from src.q6_middlebury_occupancy import summarize_q6_posterior  # noqa: E402


def audit_subset(scene, left, disparity, valid, nonocc, calibration, vertical,
                 *, seed: int, max_samples: int, use_nonocc: bool):
    h, w = disparity.shape
    yy, xx = np.indices((h, w))
    if vertical is None:
        dy = np.zeros_like(disparity, dtype=float)
        vertical_available = False
    else:
        dy = np.asarray(vertical, dtype=float)
        vertical_available = True
    right_x = xx - disparity
    right_y = yy - dy
    geometry_valid = (
        valid & np.isfinite(dy) &
        (right_x >= 0) & (right_x <= w - 1) &
        (right_y >= 0) & (right_y <= h - 1)
    )
    selected_mask = geometry_valid & (nonocc if use_nonocc else True)
    ids = np.flatnonzero(selected_mask)
    if ids.size == 0:
        return {
            "sample_count": 0,
            "eligible_geometry_pixels": 0,
            "vertical_gt_available": vertical_available,
            "status": "NO_VALID_GEOMETRY_PIXELS",
        }
    rng = np.random.default_rng(seed)
    if ids.size > max_samples:
        ids = np.sort(rng.choice(ids, size=max_samples, replace=False))
    y, x = np.unravel_index(ids, (h, w))
    left_xy = np.column_stack((x, y)).astype(float)
    right_xy = np.column_stack((right_x[y, x], right_y[y, x])).astype(float)
    left_rays = pinhole_rays(left_xy, calibration.cam0)
    right_rays = pinhole_rays(right_xy, calibration.cam1)
    posterior = soft_q6_state_probabilities(left_rays, right_rays)
    result = summarize_q6_posterior(posterior)
    result.update({
        "eligible_geometry_pixels": int(selected_mask.sum()),
        "vertical_gt_available": vertical_available,
        "used_vertical_gt": vertical_available,
        "axis_frame": "identity_calibrated_camera_axes",
        "state_order": ["X_L", "Y_L", "Z_L", "X_R", "Y_R", "Z_R"],
    })
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/middlebury_eval3"))
    parser.add_argument("--seed", type=int, default=20261231)
    parser.add_argument("--max-samples-per-scene", type=int, default=4096)
    parser.add_argument("--output", type=Path, default=Path("reports/q6_middlebury_occupancy.json"))
    args = parser.parse_args()
    if args.max_samples_per_scene < 1:
        raise SystemExit("--max-samples-per-scene must be positive")
    scenes = discover_scenes(args.root)
    if len(scenes) != 15:
        raise SystemExit(f"Expected 15 labelled Eval3 scenes, discovered {len(scenes)}")
    splits = scene_level_split(scenes, seed=args.seed)
    report = {
        "dataset": "Middlebury Stereo Evaluation v3 quarter-resolution labelled training set",
        "audit": "continuous calibrated ray-pair posterior occupancy",
        "status": "NUMERIC_DATASET_AUDIT",
        "seed": args.seed,
        "sample_cap_per_scene_and_mask": args.max_samples_per_scene,
        "canonical_state_order": ["X_L", "Y_L", "Z_L", "X_R", "Y_R", "Z_R"],
        "split_counts": {key: len(value) for key, value in splits.items()},
        "splits": {},
    }
    for split_name, members in splits.items():
        rows = []
        for scene_index, scene in enumerate(members):
            left, right, disparity, valid, nonocc = load_scene_with_masks(scene)
            calibration, vertical = load_scene_geometry(scene)
            if calibration.width is not None and (calibration.width, calibration.height) != (left.shape[1], left.shape[0]):
                raise ValueError(f"calibration dimensions disagree with images in {scene.name}")
            common = dict(
                scene=scene, left=left, disparity=disparity, valid=valid,
                nonocc=nonocc, calibration=calibration, vertical=vertical,
                max_samples=args.max_samples_per_scene,
            )
            all_gt = audit_subset(**common, seed=args.seed + 1009 * (scene_index + 1), use_nonocc=False)
            non_occluded = audit_subset(**common, seed=args.seed + 2003 * (scene_index + 1), use_nonocc=True)
            rows.append({
                "scene": scene.name,
                "shape": list(disparity.shape),
                "all_valid_gt_pixels": int(valid.sum()),
                "non_occluded_gt_pixels": int(nonocc.sum()),
                "vertical_gt_available": vertical is not None,
                "all_valid_gt": all_gt,
                "non_occluded": non_occluded,
            })
        report["splits"][split_name] = rows
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "output": str(args.output),
        "split_counts": report["split_counts"],
        "scene_count": sum(report["split_counts"].values()),
        "scenes_with_vertical_gt": sum(
            int(row["vertical_gt_available"])
            for rows in report["splits"].values() for row in rows
        ),
    }, indent=2))


if __name__ == "__main__":
    main()

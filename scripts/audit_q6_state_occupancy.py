#!/usr/bin/env python3
"""Measure soft Q6 state occupancy on calibrated Middlebury image grids.

This is an observation-grid diagnostic, not a correspondence-accuracy metric:
left and right rays are sampled at the same image coordinates. It reports
posterior mass over all 64 states and never uses hidden test ground truth.
"""
from __future__ import annotations
import argparse
import json
import math
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.middlebury_eval3 import discover_scenes, load_scene
from src.q6_stereo_adapter import pinhole_rays, soft_q6_state_probabilities, read_middlebury_calibration


def sample_grid(height: int, width: int, max_points: int) -> np.ndarray:
    stride = max(1, int(math.ceil(math.sqrt((height * width) / max_points))))
    ys = np.arange(0, height, stride, dtype=float)
    xs = np.arange(0, width, stride, dtype=float)
    xx, yy = np.meshgrid(xs, ys)
    return np.column_stack((xx.ravel(), yy.ravel()))[:max_points]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/middlebury_eval3"))
    parser.add_argument("--max-points-per-scene", type=int, default=4096)
    parser.add_argument("--temperature", type=float, default=0.5)
    args = parser.parse_args()
    if args.max_points_per_scene < 1:
        raise SystemExit("--max-points-per-scene must be positive")
    scenes = discover_scenes(args.root)
    if not scenes:
        raise SystemExit("No complete Middlebury training scenes found.")
    total_mass = np.zeros(64, dtype=np.float64)
    total_points = 0
    rows = []
    for scene in scenes:
        if scene.calibration_path is None:
            raise SystemExit(f"Missing calib.txt: {scene.name}")
        left, right, _, _ = load_scene(scene)
        if left.shape[:2] != right.shape[:2]:
            raise SystemExit(f"Image shape mismatch: {scene.name}")
        calibration = read_middlebury_calibration(scene.calibration_path)
        h, w = left.shape[:2]
        xy = sample_grid(h, w, args.max_points_per_scene)
        left_rays = pinhole_rays(xy, calibration.cam0)
        right_rays = pinhole_rays(xy, calibration.cam1)
        posterior = soft_q6_state_probabilities(
            left_rays, right_rays, temperature=args.temperature
        )
        mass = posterior.mean(axis=0)
        total_mass += posterior.sum(axis=0)
        total_points += len(xy)
        rows.append({
            "scene": scene.name,
            "image_shape": [h, w],
            "sampled_grid_points": int(len(xy)),
            "posterior_mass_sum_error": float(np.max(np.abs(posterior.sum(axis=1) - 1.0))),
            "states_with_mass_gt_1e-8": int(np.count_nonzero(mass > 1e-8)),
            "states_with_mass_gt_1e-4": int(np.count_nonzero(mass > 1e-4)),
            "mean_posterior_entropy_nats": float(-np.mean(np.sum(
                posterior * np.log(np.maximum(posterior, 1e-300)), axis=1
            ))),
            "max_state_mean_mass": float(mass.max()),
            "min_state_mean_mass": float(mass.min()),
        })
    global_mass = total_mass / total_points
    report = {
        "diagnostic": "same-coordinate calibrated image-grid occupancy; not correspondence occupancy or accuracy",
        "temperature": args.temperature,
        "scene_count": len(rows),
        "sampled_points_total": total_points,
        "global_states_with_mass_gt_1e-8": int(np.count_nonzero(global_mass > 1e-8)),
        "global_states_with_mass_gt_1e-4": int(np.count_nonzero(global_mass > 1e-4)),
        "global_mean_posterior_entropy_nats": float(-np.sum(
            global_mass * np.log(np.maximum(global_mass, 1e-300))
        )),
        "global_mean_state_mass": global_mass.tolist(),
        "scenes": rows,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

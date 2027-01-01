"""Leakage-safe loader for the public Middlebury Stereo Evaluation v3 training data.

No data are vendored. Download/extraction is handled by the companion script.
The scene, not the pixel or patch, is the statistical unit.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import re
from typing import Iterable
import numpy as np

@dataclass(frozen=True)
class StereoScene:
    name: str
    left_path: Path
    right_path: Path
    disparity_path: Path
    mask_path: Path | None
    calibration_path: Path | None = None
    vertical_disparity_path: Path | None = None

def discover_scenes(root: str | Path) -> tuple[StereoScene, ...]:
    base = Path(root)
    if not base.exists():
        raise FileNotFoundError(base)
    scenes = []
    for left in sorted(base.rglob("im0.png")):
        folder = left.parent
        right = folder / "im1.png"
        if not right.is_file():
            continue
        candidates = (folder / "disp0GT.pfm", folder / "disp0.pfm", folder / "disp0gt.pfm")
        disparity = next((p for p in candidates if p.is_file()), None)
        if disparity is None:
            continue
        masks = (folder / "mask0nocc.png",)
        mask = next((p for p in masks if p.is_file()), None)
        calibration = folder / "calib.txt"
        vertical_candidates = (folder / "disp0GTy.pfm", folder / "disp0y.pfm")
        vertical = next((p for p in vertical_candidates if p.is_file()), None)
        scenes.append(StereoScene(folder.name, left, right, disparity, mask,
                                  calibration if calibration.is_file() else None, vertical))
    return tuple(sorted(scenes, key=lambda s: str(s.left_path)))

def read_pfm(path: str | Path, *, apply_scale: bool = True) -> np.ndarray:
    """Read PFM; return float32 with top row first.

    Middlebury Eval3 disparity PFM files encode disparity in the stored float
    samples and use the header magnitude (commonly 1/255) as an encoding
    convention, not a physical multiplier. Pass apply_scale=False for those
    benchmark maps; the sign still determines byte order. Generic PFM callers
    retain the standards-style scaling default.
    """
    with Path(path).open("rb") as f:
        header = f.readline().decode("ascii").strip()
        if header not in ("PF", "Pf"):
            raise ValueError(f"invalid PFM magic {header!r}")
        dims = f.readline().decode("ascii").strip()
        while dims.startswith("#") or not dims:
            dims = f.readline().decode("ascii").strip()
        match = re.fullmatch(r"(\d+)\s+(\d+)", dims)
        if match is None:
            raise ValueError(f"invalid PFM dimensions {dims!r}")
        width, height = map(int, match.groups())
        scale = float(f.readline().decode("ascii").strip())
        if scale == 0 or not np.isfinite(scale):
            raise ValueError("PFM scale must be finite and nonzero")
        endian = "<" if scale < 0 else ">"
        channels = 3 if header == "PF" else 1
        count = width * height * channels
        data = np.fromfile(f, dtype=endian + "f4", count=count)
        if data.size != count:
            raise ValueError(f"truncated PFM payload: expected {count}, got {data.size}")
    shape = (height, width, 3) if channels == 3 else (height, width)
    data = np.flipud(data.reshape(shape))
    if apply_scale:
        data = data * abs(scale)
    return data.astype(np.float32, copy=False)

def load_scene(scene: StereoScene):
    """Return RGB left/right, disparity, and valid-pixel mask. Requires Pillow."""
    try:
        from PIL import Image
    except ImportError as exc:
        raise RuntimeError("install Pillow to decode Middlebury PNG images") from exc
    left = np.asarray(Image.open(scene.left_path).convert("RGB"), dtype=np.uint8)
    right = np.asarray(Image.open(scene.right_path).convert("RGB"), dtype=np.uint8)
    disparity = read_pfm(scene.disparity_path, apply_scale=False)
    if disparity.ndim == 3:
        disparity = disparity[..., 0]
    if left.shape[:2] != right.shape[:2] or left.shape[:2] != disparity.shape:
        raise ValueError(f"image/GT shape mismatch in {scene.name}")
    valid = np.isfinite(disparity) & (disparity > 0)
    return left, right, disparity, valid


def load_scene_with_masks(scene: StereoScene):
    """Return images, disparity, all-GT validity, and non-occluded mask separately."""
    left, right, disparity, valid = load_scene(scene)
    nonoccluded = valid.copy()
    if scene.mask_path is not None:
        from PIL import Image
        mask = np.asarray(Image.open(scene.mask_path).convert("L"))
        if mask.shape != valid.shape:
            raise ValueError(f"mask/GT shape mismatch in {scene.name}")
        nonoccluded &= mask >= 255
    return left, right, disparity, valid, nonoccluded


def load_scene_geometry(scene: StereoScene):
    """Load calibrated geometry and optional vertical GT without guessing conventions."""
    if scene.calibration_path is None:
        raise FileNotFoundError(f"calib.txt missing for scene {scene.name}")
    from src.q6_stereo_adapter import read_middlebury_calibration
    calibration = read_middlebury_calibration(scene.calibration_path)
    vertical = None
    if scene.vertical_disparity_path is not None:
        vertical = read_pfm(scene.vertical_disparity_path, apply_scale=False)
        if vertical.ndim == 3:
            vertical = vertical[..., 0]
        if calibration.width is not None and calibration.height is not None:
            expected = (calibration.height, calibration.width)
            if vertical.shape != expected:
                raise ValueError(f"vertical GT/calibration shape mismatch in {scene.name}")
    return calibration, vertical

def scene_family_name(scene: StereoScene, available_names: set[str]) -> str:
    """Group exposure/rectification variants with their base scene when present."""
    name = scene.name
    if len(name) > 1 and name[-1] in {"E", "L", "P"} and name[:-1] in available_names:
        return name[:-1]
    return name


def _choose_group_subset(groups, target: int, max_groups: int, rng):
    """Choose a near-target scene count without splitting any family."""
    order = rng.permutation(len(groups))
    ordered = [groups[int(i)] for i in order]
    states = {0: ()}
    for index, group in enumerate(ordered):
        additions = {}
        for total, chosen in states.items():
            if len(chosen) < max_groups:
                new_total = total + len(group)
                additions.setdefault(new_total, chosen + (index,))
        for total, chosen in additions.items():
            states.setdefault(total, chosen)
    feasible = [(total, chosen) for total, chosen in states.items()
                if 1 <= len(chosen) <= max_groups]
    if not feasible:
        raise ValueError("unable to allocate scene families to nonempty splits")
    best_total, chosen = min(feasible, key=lambda item: (abs(item[0] - target),
                                                          item[0] > target))
    selected = {ordered[i][0] for i in chosen}
    picked = [group for group in ordered if group[0] in selected]
    remaining = [group for group in ordered if group[0] not in selected]
    return picked, remaining


def scene_level_split(scenes: Iterable[StereoScene], *, seed: int = 20261231,
                      train_fraction: float = 0.6, validation_fraction: float = 0.2):
    """Deterministic scene-family split; variants never cross train/validation/test."""
    items = tuple(scenes)
    if len(items) < 3:
        raise ValueError("at least three scenes are required for a held-out split")
    if not (0 < train_fraction < 1 and 0 < validation_fraction < 1
            and train_fraction + validation_fraction < 1):
        raise ValueError("split fractions must be positive and sum to less than one")
    rng = np.random.default_rng(seed)
    names = {scene.name for scene in items}
    families = {}
    for scene in items:
        families.setdefault(scene_family_name(scene, names), []).append(scene)
    groups = list(families.values())
    if len(groups) < 3:
        raise ValueError("at least three independent scene families are required")
    target_train = max(1, int(np.floor(len(items) * train_fraction)))
    target_val = max(1, int(np.floor(len(items) * validation_fraction)))
    train_groups, remaining = _choose_group_subset(
        groups, target_train, max_groups=len(groups) - 2, rng=rng
    )
    val_groups, test_groups = _choose_group_subset(
        remaining, target_val, max_groups=len(remaining) - 1, rng=rng
    )
    flatten = lambda selected: tuple(scene for group in selected for scene in group)
    return {
        "train": flatten(train_groups),
        "validation": flatten(val_groups),
        "test": flatten(test_groups),
    }

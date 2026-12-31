from pathlib import Path
import numpy as np
import pytest
from src.middlebury_eval3 import StereoScene, read_pfm, scene_level_split

def _write_pfm(path: Path, array: np.ndarray, *, scale: float = -1.0) -> None:
    h, w = array.shape
    endian = "<" if scale < 0 else ">"
    payload = np.flipud(array).astype(endian + "f4").tobytes()
    path.write_bytes(f"Pf\n{w} {h}\n{scale}\n".encode("ascii") + payload)

def test_pfm_roundtrip_little_endian_and_vertical_flip(tmp_path):
    expected = np.asarray([[1.0, 2.0], [3.0, 4.0]], dtype=np.float32)
    path = tmp_path / "disp.pfm"
    _write_pfm(path, expected)
    assert np.array_equal(read_pfm(path), expected)

def test_pfm_rejects_truncated_payload(tmp_path):
    path = tmp_path / "bad.pfm"
    path.write_bytes(b"Pf\n2 2\n-1.0\n" + np.zeros(2, dtype="<f4").tobytes())
    with pytest.raises(ValueError, match="truncated"):
        read_pfm(path)

def test_scene_split_is_deterministic_and_disjoint(tmp_path):
    scenes = tuple(StereoScene(f"scene-{i}", tmp_path / f"{i}/im0.png",
        tmp_path / f"{i}/im1.png", tmp_path / f"{i}/disp0GT.pfm", None) for i in range(15))
    a, b = scene_level_split(scenes, seed=123), scene_level_split(scenes, seed=123)
    assert a == b
    names = {k: {s.name for s in v} for k, v in a.items()}
    assert names["train"].isdisjoint(names["validation"])
    assert names["train"].isdisjoint(names["test"])
    assert names["validation"].isdisjoint(names["test"])
    assert sum(map(len, a.values())) == 15

def test_scene_variants_stay_in_same_split():
    names = ("Adirondack", "ArtL", "Jadeplant", "Motorcycle", "MotorcycleE",
             "Piano", "PianoL", "Pipes", "Playroom", "Playtable",
             "PlaytableP", "Recycle", "Shelves", "Teddy", "Vintage")
    scenes = tuple(StereoScene(name, Path(name) / "im0.png",
        Path(name) / "im1.png", Path(name) / "disp0GT.pfm", None) for name in names)
    groups = scene_level_split(scenes, seed=20261231)
    assignment = {scene.name: split for split, members in groups.items()
                  for scene in members}
    assert assignment["Motorcycle"] == assignment["MotorcycleE"]
    assert assignment["Piano"] == assignment["PianoL"]
    assert assignment["Playtable"] == assignment["PlaytableP"]
    assert sum(map(len, groups.values())) == len(scenes)


def test_scene_split_requires_three_scenes():
    with pytest.raises(ValueError):
        scene_level_split(())


def test_load_scene_decodes_pair_and_masks_invalid_disparity(tmp_path):
    Image = pytest.importorskip("PIL.Image")
    from src.middlebury_eval3 import load_scene, load_scene_with_masks
    folder = tmp_path / "toy"
    folder.mkdir()
    pixels = np.zeros((2, 3, 3), dtype=np.uint8)
    Image.fromarray(pixels).save(folder / "im0.png")
    Image.fromarray(pixels).save(folder / "im1.png")
    disp = np.asarray([[1.0, 2.0, 0.0], [3.0, np.inf, 4.0]], dtype=np.float32)
    _write_pfm(folder / "disp0GT.pfm", disp, scale=-0.003922)
    mask = np.asarray([[255, 255, 255], [255, 255, 0]], dtype=np.uint8)
    Image.fromarray(mask).save(folder / "mask0nocc.png")
    scene = StereoScene("toy", folder / "im0.png", folder / "im1.png",
                        folder / "disp0GT.pfm", folder / "mask0nocc.png")
    left, right, disparity, valid = load_scene(scene)
    assert left.shape == right.shape == (2, 3, 3)
    assert disparity.shape == valid.shape == (2, 3)
    assert valid.tolist() == [[True, True, False], [True, False, True]]
    _, _, _, all_valid, nonocc = load_scene_with_masks(scene)
    assert np.array_equal(all_valid, valid)
    assert nonocc.tolist() == [[True, True, False], [True, False, False]]


def test_discover_scene_finds_calibration_and_vertical_gt(tmp_path):
    folder = tmp_path / "toy"
    folder.mkdir()
    for name in ("im0.png", "im1.png", "disp0GT.pfm", "disp0GTy.pfm", "calib.txt"):
        (folder / name).write_bytes(b"x")
    from src.middlebury_eval3 import discover_scenes
    scenes = discover_scenes(tmp_path)
    assert len(scenes) == 1
    assert scenes[0].calibration_path == folder / "calib.txt"
    assert scenes[0].vertical_disparity_path == folder / "disp0GTy.pfm"

def test_middlebury_pfm_scale_header_is_endian_not_disparity_multiplier(tmp_path):
    expected = np.asarray([[12.5, 28.75], [50.0, 63.0]], dtype=np.float32)
    path = tmp_path / "middlebury_disp.pfm"
    _write_pfm(path, expected, scale=-0.003922)
    # Generic PFM mode follows the standard scale multiplier.
    assert np.allclose(read_pfm(path), expected * 0.003922)
    # Middlebury Eval3 disparity mode preserves stored pixel disparities.
    assert np.allclose(read_pfm(path, apply_scale=False), expected)

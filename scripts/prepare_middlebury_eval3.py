#!/usr/bin/env python3
"""Download the public Middlebury Eval3 quarter-resolution training bundle."""
from __future__ import annotations
import argparse
from pathlib import Path
import urllib.request
import zipfile

BASE = "https://vision.middlebury.edu/stereo/submit3/zip"
BUNDLES = {
    "data": f"{BASE}/MiddEval3-data-Q.zip",
    "ground_truth": f"{BASE}/MiddEval3-GT0-Q.zip",
    "vertical_ground_truth": f"{BASE}/MiddEval3-GTy-Q.zip",
}

def safe_extract(archive: Path, destination: Path) -> None:
    root = destination.resolve()
    with zipfile.ZipFile(archive) as zf:
        for member in zf.infolist():
            target = (destination / member.filename).resolve()
            if target != root and root not in target.parents:
                raise ValueError(f"unsafe archive member: {member.filename}")
        zf.extractall(destination)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/middlebury_eval3"))
    parser.add_argument("--keep-archives", action="store_true")
    args = parser.parse_args()
    args.root.mkdir(parents=True, exist_ok=True)
    for name, url in BUNDLES.items():
        archive = args.root / f"{name}.zip"
        if not archive.exists():
            print(f"Downloading {url}")
            urllib.request.urlretrieve(url, archive)
        print(f"Extracting {archive}")
        safe_extract(archive, args.root)
        if not args.keep_archives:
            archive.unlink()
    print(f"Prepared data under {args.root}")
    print("Next: python scripts/audit_middlebury_eval3.py --root", args.root)

if __name__ == "__main__":
    main()

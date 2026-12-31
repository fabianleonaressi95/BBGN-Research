#!/usr/bin/env python3
"""Reproduce the exact Q6 / dual-Fano equivariance certificate."""
from __future__ import annotations

import json
from pathlib import Path

from neural_network.q6_fano_equivariance import audit


if __name__ == "__main__":
    result = audit()
    output = Path(__file__).resolve().parents[2] / "certificates" / "Q6_SYM_01_CANONICAL_FANO_LIFT.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print("WROTE", output)
    print(json.dumps(result, indent=2))

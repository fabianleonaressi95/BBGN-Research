#!/usr/bin/env python3
"""Reproduce the exact Q6 / dual-Fano equivariance certificate."""
from __future__ import annotations

import json

from neural_network.q6_fano_equivariance import audit


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))

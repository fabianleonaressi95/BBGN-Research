#!/usr/bin/env bash
# Build Google's open-source kickmix package from the pinned Qualtran source.
# The competition data's prebuilt binary remains preferred when available.
set -euo pipefail
PYTHON=${PYTHON:-python}
QUALTRAN_COMMIT=638777fac4379bc62e2a1e4a52cf1a1753895d48
ROOT=${1:-"$(pwd)/.kickmix-build"}
mkdir -p "$ROOT"
if [ ! -d "$ROOT/Qualtran/.git" ]; then
  git clone --filter=blob:none --no-checkout https://github.com/quantumlib/Qualtran.git "$ROOT/Qualtran"
fi
git -C "$ROOT/Qualtran" fetch --depth 1 origin "$QUALTRAN_COMMIT"
git -C "$ROOT/Qualtran" checkout --detach "$QUALTRAN_COMMIT"
git -C "$ROOT/Qualtran" sparse-checkout init --cone
git -C "$ROOT/Qualtran" sparse-checkout set kickmix
"$PYTHON" -m pip install --upgrade pip setuptools wheel
"$PYTHON" -m pip install "numpy" "scipy" "pybind11==2.13.6"
NPY_NUM_BUILD_JOBS=${NPY_NUM_BUILD_JOBS:-4} "$PYTHON" -m pip install --no-build-isolation "$ROOT/Qualtran/kickmix"
"$PYTHON" -c 'import kickmix; print("kickmix import OK:", kickmix.__file__)'

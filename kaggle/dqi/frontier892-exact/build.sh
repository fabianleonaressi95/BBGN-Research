#!/usr/bin/env bash
# Experimental 892-qubit variant with exact (full 24-bit) pole carry tests.
# Usage: QCC_DATA=... QCC_ASSETS=... bash build.sh /kaggle/working/hybrid6-guard892-exact-build
set -euo pipefail
: "${QCC_DATA:?set QCC_DATA to competition data (kickmix/ and verifiers/)}"
: "${QCC_ASSETS:?set QCC_ASSETS to qcc-reproducible-circuit-assets}"
HERE=$(cd "$(dirname "$0")" && pwd)
WORK=$(realpath -m "${1:?usage: bash build.sh WORKDIR}")
BUNDLE_SHA=a7f22360aa7d1f5137b8cd2c6525e7eb05f826a031fcd751ce56f388aee5fafe
SCRIPT_SHA=80c39449bff91743b43d63e46e39a6e39ca40b46e252b9fff2f52acc56cacd8a
check() { echo "$2  $1" | sha256sum -c --quiet - || { echo "SHA-256 mismatch: $1" >&2; exit 1; }; }
check "$QCC_ASSETS/dqi-source-bundle.json" "$BUNDLE_SHA"
check "$QCC_ASSETS/build_dqi.py" "$SCRIPT_SHA"
RUN=$(mktemp -d)
trap 'rm -f "$RUN/build_dqi_g892.py" "$RUN/build_dqi_g892.py.orig"; rmdir "$RUN" 2>/dev/null || true' EXIT
sed 's/\r$//' "$QCC_ASSETS/build_dqi.py" > "$RUN/build_dqi_g892.py"
patch -s "$RUN/build_dqi_g892.py" < "$HERE/../frontier892/build_dqi_g892.patch"
cd "$RUN"
HYBRID_SRC="$HERE/../frontier892/hybrid_g892.py" PYTHONPATH="$QCC_DATA/kickmix${PYTHONPATH:+:$PYTHONPATH}" \
  python -B build_dqi_g892.py --guard 892 --zfset 18,19,20 --patches "$HERE/patches/g892-exact-pole.json" \
  --bundle "$QCC_ASSETS/dqi-source-bundle.json" --bundle-sha256 "$BUNDLE_SHA" --work "$WORK"
echo "EXPERIMENTAL_BUILD_OUTPUT=$WORK/dqi.kmb"
sha256sum "$WORK/dqi.kmb"

#!/usr/bin/env bash
# Run official DQI verifier on one or more salts; writes one JSON per salt.
# Usage: QCC_DATA=... bash verify.sh CIRCUIT OUTPREFIX '' s1 s2
set -euo pipefail
: "${QCC_DATA:?set QCC_DATA to competition data}"
CIRCUIT=$(realpath "$1")
OUT=$(realpath -m "$2")
shift 2
cd "$QCC_DATA/verifiers"
for SALT in "$@"; do
  TAG="${SALT:-none}"
  REPORT="${OUT}_salt_${TAG}.json"
  PYTHONPATH="$QCC_DATA/kickmix:$QCC_DATA/verifiers" \
    python -u -m dqi.verify_submission_dqi "$CIRCUIT" --max-workers 2 --salt "$SALT" > "$REPORT"
  python - "$REPORT" "$SALT" <<'PY'
import json,sys
d=json.load(open(sys.argv[1]))
print("salt=%r status=%s score=%s shots=%s value_errors=%s phase_errors=%s T=%s Q=%s hash=%s" %
      (sys.argv[2],d.get("status"),d.get("score"),d.get("verified_shots"),
       d.get("value_errors"),d.get("phase_errors"),d.get("toffoli_count"),
       d.get("num_qubits"),d.get("circuit_sha256")))
PY
done

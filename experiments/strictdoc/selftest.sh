#!/usr/bin/env bash
# Proves the check catches a link to the wrong kind and a missing required field, on broken copies of the slice.
set -uo pipefail
cd "$(dirname "$0")"
fail=0
run() { local tmp=$(mktemp -d); cp -R strictdoc_config.py docs "$tmp"; "$@" "$tmp"; (cd "$tmp" && strictdoc export docs --config strictdoc_config.py --output-dir _build 2>&1); }
wrong_kind() { python3 - "$1/docs/requirements.sdoc" <<'PY'
import sys; p = sys.argv[1]; s = open(p).read()
s = s.replace("  VALUE: REQ-STK-302\n  ROLE: DerivesFrom", "  VALUE: REQ-SYS-303\n  ROLE: DerivesFrom")  # sys -> sys
open(p, "w").write(s)
PY
}
missing_field() { awk '!(/^KIND: main$/ && !n++)' "$1/docs/scenarios.sdoc" > "$1/s" && mv "$1/s" "$1/docs/scenarios.sdoc"; }  # SCN-304 loses KIND

out=$(run wrong_kind); status=$?
echo "$out" | grep -E "REQ-SYS-302|error"
[ $status -ne 0 ] || { echo "FAIL: wrong-kind copy built cleanly"; fail=1; }
grep -q "REQ-SYS-302: DerivesFrom REQ-SYS-303 is a REQ_SYS, expected REQ_STK" <<<"$out" || { echo "FAIL: wrong-kind link not reported"; fail=1; }

out=$(run missing_field); status=$?
echo "$out" | grep -A1 "Semantic error"
[ $status -ne 0 ] || { echo "FAIL: missing-field copy built cleanly"; fail=1; }
grep -q "missing a field that is required by grammar: KIND" <<<"$out" || { echo "FAIL: missing required field not reported"; fail=1; }

[ $fail -eq 0 ] && echo "OK: both errors reported and the build failed"
exit $fail

#!/usr/bin/env bash
# Proves the check catches a link to the wrong kind and a missing required field, on a broken copy of the slice.
set -uo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
cp -R conf.py index.md items "$tmp"
sed -i.bak 's/^:derives_from: REQ-STK-302$/:derives_from: REQ-SYS-303/' "$tmp/items/requirements.md"  # sys -> sys
awk '!(/^:kind: main$/ && !n++)' "$tmp/items/scenarios.md" > "$tmp/s" && mv "$tmp/s" "$tmp/items/scenarios.md"  # first scenario, SCN-304, loses Kind
out=$(sphinx-build -W --keep-going -q -b html "$tmp" "$tmp/_build" 2>&1); status=$?
echo "$out"
[ $status -ne 0 ] || { echo "FAIL: broken copy built cleanly"; exit 1; }
grep -q "REQ-SYS-302' link 'REQ-SYS-303' in field 'derives_from'.*link_target_type" <<<"$out" || { echo "FAIL: wrong-kind link not reported"; exit 1; }
grep -q "Field 'kind' is not nullable" <<<"$out" || { echo "FAIL: missing required field not reported"; exit 1; }
echo "OK: both errors reported and the build failed"

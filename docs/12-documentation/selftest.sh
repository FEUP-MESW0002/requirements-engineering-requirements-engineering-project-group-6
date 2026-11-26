#!/usr/bin/env bash
# Builds throwaway goals written from the template: a clean tree must pass, and each broken copy must fail with its error.
set -uo pipefail
cd "$(dirname "$0")"
failed=0

# goal ID NAME [extra-sed]: writes goals/ID.md from the template into $tmp.
goal() { sed -e "s/G-<n>/$1/g" -e "s/<Name>/$2/g" ${3:+-e "$3"} templates/goal.md > "$tmp/goals/$1.md"; }

# run CASE EXPECTED-REGEX SETUP: builds a fresh tree changed by SETUP; EXPECTED-REGEX empty means it must build clean.
run() {
  tmp=$(mktemp -d); mkdir "$tmp/goals"; cp conf.py README.md "$tmp"
  goal G-1 "Students get help in time" 's/^:decomposition: —$/:decomposition: AND/;s/^:areas:$/:areas: availability, payment/;s/^:issues:$/:issues: 42, 57/'
  goal G-2 "Requests get a reply quickly" 's/^:super_goal:$/:super_goal: G-1/'
  goal G-3 "Helpers say when they are free" 's/^:super_goal:$/:super_goal: G-1/'
  eval "$3"
  out=$(sphinx-build -W --keep-going -q -b html "$tmp" "$tmp/_build" 2>&1); status=$?
  if [ -z "$2" ]; then
    [ $status -eq 0 ] && echo "OK: $1" || { echo "FAIL: $1 did not build"; echo "$out"; failed=1; }
  elif [ $status -ne 0 ] && tr "\n" " " <<<"$out" | grep -qE "$2"; then echo "OK: $1"
  else echo "FAIL: $1 (status $status, expected /$2/)"; echo "$out"; failed=1; fi
  rm -rf "$tmp"
}

run "a goal tree written from the template builds" "" ":"
run "missing basic attribute fails" "G-2.*'source'" "sed -i.bak '/^:source:/d' \$tmp/goals/G-2.md"
run "missing description fails" "goal_without_description.*G-2" "perl -0pi -e 's/<Goal description[^\\n]*>//' \$tmp/goals/G-2.md"
run "value outside its list fails" "G-2.*level.*galaxy|galaxy.*level" "sed -i.bak 's/^:level: —$/:level: galaxy/' \$tmp/goals/G-2.md"
run "link to a goal that doesn't exist fails" "G-2.*G-99" "sed -i.bak 's/^:requires:$/:requires: G-99/' \$tmp/goals/G-2.md"
run "second super-goal fails" "G-3.*super_goal" "sed -i.bak 's/^:super_goal: G-1$/:super_goal: G-1, G-2/' \$tmp/goals/G-3.md"
run "sub-goals without AND or OR fail" "decomposition.*G-1" "sed -i.bak 's/^:decomposition: AND$/:decomposition: —/' \$tmp/goals/G-1.md"
exit $failed

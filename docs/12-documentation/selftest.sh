#!/usr/bin/env bash
# Builds throwaway goals written from the template: a clean tree must pass, and each broken copy must fail with its error.
set -uo pipefail
cd "$(dirname "$0")"
failed=0

# goal ID NAME [extra-sed]: writes goals/ID.md from the template into $tmp.
goal() { sed -e "s/G-<n>/$1/g" -e "s/<Name>/$2/g" ${3:+-e "$3"} templates/goal.md > "$tmp/goals/$1.md"; }
# scenario ID NAME GOALS [extra-sed]: writes scenarios/ID.md from the template, a positive main scenario satisfying GOALS.
scenario() {
  sed -e "s/S-<n>/$1/g" -e "s/<Name>/$2/g" -e "s/^:satisfies: .*/:satisfies: $3/" \
    -e "s/^:goal_satisfaction: .*/:goal_satisfaction: positive/" -e "s/^:variant: .*/:variant: main/" ${4:+-e "$4"} \
    templates/scenario.md > "$tmp/scenarios/$1.md"
}

# run CASE EXPECTED-REGEX SETUP [CHECK]: builds a fresh tree changed by SETUP; EXPECTED-REGEX empty means it must build clean,
# and then CHECK, if given, must succeed against the built HTML in $tmp/_build.
run() {
  tmp=$(mktemp -d); mkdir "$tmp/goals" "$tmp/scenarios"; cp conf.py *.md "$tmp"
  goal G-1 "Students get help in time" 's/^:decomposition: —$/:decomposition: AND/;s/^:areas:$/:areas: availability, payment/;s/^:issues:$/:issues: 42, 57/'
  goal G-2 "Requests get a reply quickly" 's/^:super_goal:$/:super_goal: G-1/'
  goal G-3 "Helpers say when they are free" 's/^:super_goal:$/:super_goal: G-1/'
  scenario S-1 "Seeker gets a reply within the hour" G-2
  eval "$3"
  out=$(sphinx-build -W --keep-going -q -b html "$tmp" "$tmp/_build" 2>&1); status=$?
  if [ -z "$2" ]; then
    if [ $status -ne 0 ]; then echo "FAIL: $1 did not build"; echo "$out"; failed=1
    elif ! (cd "$tmp/_build" && eval "${4:-:}"); then echo "FAIL: $1 (check failed: $4)"; failed=1
    else echo "OK: $1"; fi
  elif [ $status -ne 0 ] && tr "\n" " " <<<"$out" | grep -qE "$2"; then echo "OK: $1"
  else echo "FAIL: $1 (status $status, expected /$2/)"; echo "$out"; failed=1; fi
  rm -rf "$tmp"
}

run "a goal tree written from the template builds" "" ":"
# The scenario's page links to G-2, and G-2's page links back (Tab. 8-1 row 16, Tab. 11-2 row 12).
run "a scenario written from the template builds, linked to its goal" "" ":" \
  "grep -q 'goals: <span class=\"satisfies\"><span><a [^>]*href=\"../goals/G-2.html' scenarios/S-1.html && grep -q 'scenarios: <span class=\"satisfies\"><span><a [^>]*href=\"../scenarios/S-1.html' goals/G-2.html && grep -q 'S-1-&gt;G-2' _images/*.svg"
run "missing basic attribute fails" "G-2.*'source'" "sed -i.bak '/^:source:/d' \$tmp/goals/G-2.md"
run "missing description fails" "goal_without_description.*G-2" "perl -0pi -e 's/<Goal description[^\\n]*>//' \$tmp/goals/G-2.md"
run "value outside its list fails" "G-2.*level.*galaxy|galaxy.*level" "sed -i.bak 's/^:level: —$/:level: galaxy/' \$tmp/goals/G-2.md"
run "link to a goal that doesn't exist fails" "G-2.*G-99" "sed -i.bak 's/^:requires:$/:requires: G-99/' \$tmp/goals/G-2.md"
run "second super-goal fails" "G-3.*super_goal" "sed -i.bak 's/^:super_goal: G-1$/:super_goal: G-1, G-2/' \$tmp/goals/G-3.md"
run "sub-goals without AND or OR fail" "decomposition.*G-1" "sed -i.bak 's/^:decomposition: AND$/:decomposition: —/' \$tmp/goals/G-1.md"
run "scenario with no goal fails" "scenario_without_goal.*S-1" "sed -i.bak 's/^:satisfies: .*/:satisfies:/' \$tmp/scenarios/S-1.md"
run "scenario missing short description fails" "scenario_without_description.*S-1" "perl -0pi -e 's/<Short description[^\\n]*>//' \$tmp/scenarios/S-1.md"
run "scenario missing goal satisfaction fails" "S-1.*goal_satisfaction" "sed -i.bak '/^:goal_satisfaction:/d' \$tmp/scenarios/S-1.md"
run "scenario missing variant fails" "S-1.*'variant'" "sed -i.bak '/^:variant:/d' \$tmp/scenarios/S-1.md"
run "scenario value outside its list fails" "S-1.*goal_satisfaction.*heroic|heroic.*goal_satisfaction" "sed -i.bak 's/^:goal_satisfaction: .*/:goal_satisfaction: heroic/' \$tmp/scenarios/S-1.md"
run "scenario satisfying a scenario fails" "S-2.*satisfies" "scenario S-2 'Helper replies late' S-1"
# G-1 and G-3 have no scenario: listed on the Gaps page and outlined red in the graph; G-2 has S-1, so it's neither.
red() { perl -0ne 'exit !/<(?:\w+:)?title>\Q'"$1"'\E<\/(?:\w+:)?title>\s*<[^>]*>\s*<[^>]*>\s*<(?:\w+:)?polygon [^>]*stroke="red"/' _images/*.svg; }
gap() { perl -0ne 'exit !(m{<tbody>(.*?)</tbody>}s && $1 =~ />\Q'"$1"'\E</)' gaps.html; }
run "goals without a scenario are gaps, and the build stays green" "" ":" \
  "gap G-1 && gap G-3 && ! gap G-2 && red G-1 && red G-3 && ! red G-2"
exit $failed

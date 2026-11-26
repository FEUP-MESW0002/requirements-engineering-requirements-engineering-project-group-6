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
# requirement ID NAME TYPE TRACES [extra-sed]: writes requirements/ID.md from the template, of TYPE, tracing to TRACES.
requirement() {
  sed -e "s/R-<n>/$1/g" -e "s/<Name>/$2/g" -e "s/^:req_type: .*/:req_type: $3/" -e "s/^:traces_to: .*/:traces_to: $4/" \
    ${5:+-e "$5"} templates/requirement.md > "$tmp/requirements/$1.md"
}

# run CASE EXPECTED-REGEX SETUP [CHECK]: builds a fresh tree changed by SETUP; EXPECTED-REGEX empty means it must build clean,
# and then CHECK, if given, must succeed against the built HTML in $tmp/_build.
run() {
  # Only the frame, never real artefacts: a real G-1 would clash with the fixture G-1.
  tmp=$(mktemp -d); cp conf.py *.md "$tmp"; for k in goals scenarios requirements; do mkdir "$tmp/$k"; cp "$k/README.md" "$tmp/$k"; done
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
# R-1 shows under S-1 in the trace graph and on S-1's page; R-2, a quality requirement, is in S-1's Qualities table (Tab. 11-2 row 18).
run "requirements written from the template build, under their scenario" "" \
  "requirement R-1 'Seeker sees the reply' functional S-1; requirement R-2 'Reply within an hour' quality S-1 's/^:quality_property: .*/:quality_property: availability/'" \
  "grep -q 'R-1-&gt;S-1' _images/*.svg && grep -q 'requirements: <span class=\"traces_to\"><span><a [^>]*href=\"../requirements/R-1.html' scenarios/S-1.html && perl -0ne 'exit !(m{Qualities.*?<tbody>(.*?)</tbody>}s && \$1 =~ />R-2</ && \$1 !~ />R-1</)' scenarios/S-1.html"
run "requirement tracing to a goal builds" "" "requirement R-1 'Helpers set hours' functional G-3"
run "requirement that traces to nothing fails" "requirement_without_trace.*R-1" "requirement R-1 'Orphan' functional ''"
run "quality requirement without its property fails" "quality_requirement_without_property.*R-1" "requirement R-1 'Fast' quality S-1"
run "requirement type outside the list fails" "R-1.*req_type.*stakeholder|stakeholder.*req_type" "requirement R-1 'A need' stakeholder S-1"
run "requirement without a type fails" "R-1.*'req_type'" "requirement R-1 'Untyped' functional S-1 '/^:req_type:/d'"
run "requirement tracing to a requirement fails" "R-2.*traces_to" "requirement R-1 'A' functional S-1; requirement R-2 'B' functional R-1"
run "no stakeholder-requirement kind exists" "stakeholder_requirement" \
  "requirement R-1 'A need' functional S-1 's/{requirement}/{stakeholder_requirement}/'"
# S-2, an alternative to S-1, is in S-1's Relationships table and S-1 in S-2's (Tab. 11-2 row 19).
rel() { perl -0ne 'exit !(m{Relationships to other scenarios.*?<tbody>(.*?)</tbody>}s && $1 =~ />\Q'"$2"'\E</)' "scenarios/$1.html"; }
run "an alternative and its main scenario list each other" "" \
  "scenario S-2 'Seeker gets a reply the next day' G-2 's/^:variant: .*/:variant: alternative/;s/^:main_scenario:$/:main_scenario: S-1/'" \
  "rel S-1 S-2 && rel S-2 S-1 && ! rel S-1 S-1"
# G-1 and G-3 have no scenario: listed on the Gaps page and outlined red in the graph; G-2 has S-1, so it's neither.
red() { perl -0ne 'exit !/<(?:\w+:)?title>\Q'"$1"'\E<\/(?:\w+:)?title>\s*<[^>]*>\s*<[^>]*>\s*<(?:\w+:)?polygon [^>]*stroke="red"/' _images/*.svg; }
gap() { perl -0ne 'exit !(m{<tbody>(.*?)</tbody>}s && $1 =~ />\Q'"$1"'\E</)' gaps.html; }
run "goals without a scenario are gaps, and the build stays green" "" ":" \
  "gap G-1 && gap G-3 && ! gap G-2 && red G-1 && red G-3 && ! red G-2"
exit $failed

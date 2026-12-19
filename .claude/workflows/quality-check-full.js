export const meta = {
  name: 'quality-check-full',
  description: 'Quality-check every goal, scenario and requirement issue from one snapshot and write the report docs/quality-checks/<date>.md',
  whenToUse: 'The full check of /quality-check with no issue (decision 15). args: {root, snapshotFile} — root: a checkout holding docs/books/pohl-2010-md/ and 29148 (docs/books/iso-29148-md/, or else docs/books/ISO-IEC-IEEE-29148-2018.pdf); snapshotFile: a JSON file outside the repo for the issue snapshot. Read-only on GitHub; writes only the report file, uncommitted.',
  phases: [
    { title: 'Snapshot', detail: 'read every issue once, check the inputs, group the artefacts by area' },
    { title: 'Check', detail: 'check-artefact per area, plus check-traceability and check-consistency on the whole set' },
    { title: 'Report', detail: 'merge the findings and write docs/quality-checks/<date>.md' },
  ],
}

const ROOT = args.root
const SNAP = args.snapshotFile
const SKILLS = `${ROOT}/.claude/skills`

const READ_ONLY = `Repo root: ${ROOT}. Work from it.
Read-only: never write to GitHub (no issue comment, label, edit, or anything else) and never run \`gh\` to read issues. Read every issue from the snapshot ${SNAP} instead. It is JSON: {"taken": "<UTC time>", "issues": [{number, title, state, body, labels, parent, subs: [[number, state]], comments: [{author, createdAt, body}]}]}. A parent's or sub-issue's title is that issue's entry in the snapshot. The one exception: a requirement's board Spec Section is not in the snapshot, so read it with the read-only \`gh api graphql\` query in ${SKILLS}/check-artefact/requirement-rules-29148.md (Read first). Edit no file.`

const ROW = {
  type: 'object',
  properties: {
    issue: { type: 'string', description: '`#N ID`; for a consistency row, every artefact involved' },
    field: { type: 'string', description: 'the template field, or each artefact\'s field' },
    rule: { type: 'string', description: 'the rule with its page, as the skill cites it' },
    problem: { type: 'string', description: 'the problem, with the words quoted from the issue' },
    fix: { type: 'string', description: 'the suggested fix; keep both ways when it gives two' },
  },
  required: ['issue', 'field', 'rule', 'problem', 'fix'],
}
const EXTRAS = {
  met: { type: 'string', description: 'the rules that hold, as the skill reports them' },
  templateSuggestions: { type: 'array', items: { type: 'string' } },
  mapGaps: { type: 'array', items: { type: 'string' } },
  leads: { type: 'array', items: { type: 'string' }, description: 'the skill\'s Not judged leads, one line each' },
  divergences: { type: 'array', items: { type: 'string' }, description: 'each place a requirement, field or rule differs from 29148: known ones by their entry in docs/references/29148-divergences.md, new ones marked new with clause and page' },
}

// --- Snapshot -------------------------------------------------------------

phase('Snapshot')
const GROUP = `python3 -I - "${SNAP}" <<'PY'
import json, re, sys
d = json.load(open(sys.argv[1]))
groups = {}
for i in d["issues"]:
    if i["state"] != "OPEN" or "status:rejected" in i["labels"] or not any(re.match(r"type:(goal|req-|scenario)", l) for l in i["labels"]):
        continue
    areas = sorted(l for l in i["labels"] if l.startswith("area:"))
    groups.setdefault(areas[0] if areas else "(no area)", []).append(i["number"])
print(json.dumps({"taken": d["taken"], "groups": [{"area": a, "issues": n} for a, n in sorted(groups.items())]}))
PY`
const snap = await agent(
  `In ${ROOT}, run these commands in order and report what they print. Edit nothing in the repo.
1. \`test -d docs/books/pohl-2010-md && ls docs/books/pohl-2010-md | wc -l\` — missing or 0 means Pohl's transcription is missing.
2. \`test -f docs/pohl/system-context.md && echo present\` — no output means the system context is missing.
3. \`test -f docs/books/iso-29148-md/README.md && echo markdown || { test -f docs/books/ISO-IEC-IEEE-29148-2018.pdf && echo pdf; }\` — no output means 29148 is missing. \`pdf\` is enough: the checks then read the PDF, as **Find the standard** in \`.claude/skills/check-artefact/requirement-rules-29148.md\` says.
4. \`python3 .claude/skills/check-traceability/check-links.py --save-snapshot "${SNAP}"\` — it reads every issue from GitHub once (read-only).
5. This command, verbatim:
\`\`\`sh
${GROUP}
\`\`\`
Report its JSON as taken and groups. If step 1, 2, 3 or 4 fails, say which in "missing" and skip the rest.`,
  {
    label: 'snapshot', phase: 'Snapshot', effort: 'low',
    schema: {
      type: 'object',
      properties: {
        missing: { type: 'array', items: { type: 'string' }, description: 'each required input that is missing or failed; empty when all are there' },
        taken: { type: 'string' },
        groups: { type: 'array', items: { type: 'object', properties: { area: { type: 'string' }, issues: { type: 'array', items: { type: 'integer' } } }, required: ['area', 'issues'] } },
      },
      required: ['missing'],
    },
  },
)
if (!snap || snap.missing.length || !snap.taken || !snap.groups) {
  const why = snap ? snap.missing.join('; ') || 'no snapshot' : 'snapshot agent died'
  log(`Stopped: ${why}`)
  return { stopped: why }
}
const groups = snap.groups
log(`Snapshot ${snap.taken}: ${groups.reduce((n, g) => n + g.issues.length, 0)} open artefacts in ${groups.length} group(s)`)

// --- Check ----------------------------------------------------------------

phase('Check')
const AREA = {
  type: 'object',
  properties: {
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          number: { type: 'integer' },
          checked: { type: 'boolean', description: 'false when quality-check step 1 says no check applies' },
          reason: { type: 'string', description: 'if not checked: why no check applies' },
          rows: { type: 'array', items: ROW },
          ...EXTRAS,
        },
        required: ['number', 'checked'],
      },
    },
  },
  required: ['issues'],
}
const areaPrompt = (g, extra) => `${READ_ONLY}

Quality-check these issues of ${g.area}, one by one: ${g.issues.map(n => `#${n}`).join(', ')}.
For each issue:
1. Decide whether checks apply with step 1 of ${SKILLS}/quality-check/SKILL.md, from the snapshot. If none applies, return it with checked=false and the reason.
2. Otherwise follow ${SKILLS}/check-artefact/SKILL.md in full on it. A requirement (type:req-*) takes ${SKILLS}/check-artefact/requirement-rules-29148.md by default, citing 29148 in the Pandoc form, such as [@iso29148, sec. 5.2.5, p. 12]; Pohl's requirement rules are not applied. A goal or scenario takes its Pohl rules file, the system context alignment and the §16.3 criteria, citing pages from Pohl's book. Read the issue, its parent, sub-issues and comments from the snapshot, not with the commands in its step 1. Read Pohl, the 29148 clauses, docs/references/29148-divergences.md, docs/pohl/system-context.md and GLOSSARY.md once, for all the issues.
Return exactly one entry per issue, in the order given, with that skill's report: its findings as rows, Met, divergences, template suggestion candidates, Not judged leads and map gaps.${extra || ''}`
const areaCheck = g => async () => {
  let r = await agent(areaPrompt(g), { label: `artefact:${g.area}`, phase: 'Check', schema: AREA })
  const covered = n => r ? r.issues.filter(i => g.issues.includes(i.number)).length : 0
  if (covered() < g.issues.length) {
    log(`${g.area}: ${covered()}/${g.issues.length} issues covered, retrying`)
    r = await agent(areaPrompt(g, `\nA previous attempt covered only ${covered()} of the ${g.issues.length} issues. Cover all of them.`), { label: `artefact:${g.area}:retry`, phase: 'Check', schema: AREA })
  }
  const got = new Set(r ? r.issues.map(i => i.number) : [])
  return { area: g.area, issues: r ? r.issues : [], missing: g.issues.filter(n => !got.has(n)) }
}

const SET = {
  type: 'object',
  properties: {
    rows: { type: 'array', items: ROW },
    dropped: { type: 'array', items: { type: 'object', properties: { row: ROW, reason: { type: 'string' } }, required: ['row', 'reason'] } },
    ...EXTRAS,
  },
  required: ['rows'],
}
const traceability = () => agent(
  `${READ_ONLY}

Follow ${SKILLS}/check-traceability/SKILL.md on the whole set, with these changes:
- Step 2: run \`python3 .claude/skills/check-traceability/check-links.py --snapshot "${SNAP}"\`, not the command that reads GitHub.
- Step 3: confirm each finding against the issue's field in the snapshot.
Return the kept rows, the dropped rows with the reason, and the report's other sections.`,
  { label: 'traceability', phase: 'Check', schema: SET },
)
const consistency = () => agent(
  `${READ_ONLY}

Follow ${SKILLS}/check-consistency/SKILL.md in whole-set mode. Read the set from the snapshot (quality-check passes it), not with the command in its step 2. Requirements are compared in 29148 terms (its Consistency rule 6), goals and scenarios with Pohl's rules. Return its findings as rows (issue: every artefact involved, \`#N ID\` each; field: each artefact's field), and the report's other sections, divergences included.`,
  { label: 'consistency', phase: 'Check', schema: SET },
)

// Barrier: the report needs every check's rows to merge duplicates across checks.
const [trace, cons, ...areas] = await parallel([traceability, consistency, ...groups.map(areaCheck)])
const gaps = []
if (!trace) gaps.push('check-traceability: agent died')
if (!cons) gaps.push('check-consistency: agent died')
areas.forEach((a, i) => {
  if (!a) gaps.push(`check-artefact ${groups[i].area}: agent died`)
  else if (a.missing.length) gaps.push(`check-artefact ${a.area}: not checked ${a.missing.map(n => `#${n}`).join(', ')}`)
})
if (gaps.length) log(`COVERAGE GAPS: ${gaps.join('; ')}`)

const reports = [trace, cons, ...areas.filter(Boolean).flatMap(a => a.issues)].filter(Boolean)
const artefactRows = areas.filter(Boolean).flatMap(a => a.issues.flatMap(i => (i.rows || []).map(r => ({ ...r, check: 'artefact' }))))
const results = {
  snapshot: snap.taken,
  groups: groups.map(g => ({ area: g.area, count: g.issues.length })),
  rows: [
    ...artefactRows,
    ...(trace ? trace.rows.map(r => ({ ...r, check: 'traceability' })) : []),
    ...(cons ? cons.rows.map(r => ({ ...r, check: 'consistency' })) : []),
  ],
  notApplicable: areas.filter(Boolean).flatMap(a => a.issues.filter(i => !i.checked).map(i => ({ number: i.number, reason: i.reason }))),
  met: {
    artefact: areas.filter(Boolean).flatMap(a => a.issues.filter(i => i.checked && i.met).map(i => `#${i.number}: ${i.met}`)),
    traceability: trace && trace.met, consistency: cons && cons.met,
  },
  dropped: trace ? trace.dropped || [] : [],
  templateSuggestions: reports.flatMap(x => x.templateSuggestions || []),
  divergences: reports.flatMap(x => x.divergences || []),
  mapGaps: reports.flatMap(x => x.mapGaps || []),
  leads: reports.flatMap(x => x.leads || []),
  gaps,
}
log(`${results.rows.length} rows before merging; ${results.notApplicable.length} issue(s) not applicable`)

// --- Report ---------------------------------------------------------------

phase('Report')
const date = snap.taken.slice(0, 10)
const report = await agent(
  `Repo root: ${ROOT}. Never write to GitHub; write only the report file below.

The full quality check ran these checks on one snapshot of the issues. Their results:
${JSON.stringify(results, null, 1)}

1. Merge the rows as step 3 of ${SKILLS}/quality-check/SKILL.md says: one table with the columns Issue, Field, Check, Rule, Problem, Suggested fix; two rows that name the same field of the same issue with the same problem become one row citing every rule and listing every check; never merge two different problems. Keep the quoted words, the pages and both ways of a two-way fix. Order the rows by issue number (a consistency row by its first artefact), and within one issue the severe ones first: a contradiction or goal conflict, a broken reference or link disagreement, a rule broken outright; then borderline ones.
2. Write the report to ${ROOT}/docs/quality-checks/${date}.md (if that file exists, use ${date}-2.md, -3.md and so on). Create the folder if needed. Plain Markdown, in this order:
   - \`# Quality check ${date}\`, then one paragraph: the snapshot time (${snap.taken}), the open artefacts checked per group, that every check read this one snapshot, and that the run wrote nothing to GitHub.
   - \`## Findings\`: the merged table, then one line with its row count. "None" when empty.
   - \`## Checks run\`: one line per check-artefact group (its issue count), check-traceability and check-consistency; then every coverage gap from "gaps", or "No coverage gaps".
   - \`## Not applicable\`: each issue no check applied to, with the reason. Omit when none.
   - \`## Met\`: one line for traceability, one for consistency, and per artefact group the rules that held on every issue in it.
   - \`## Dropped\`: each dropped traceability finding with its reason. Omit when none.
   - \`## Divergences from 29148\`: each once; known ones by their entry in docs/references/29148-divergences.md, new ones marked **new** with clause and page. Omit when none.
   - \`## Template suggestion candidates\`: each once, naming the issue that raised it already, such as #149. Omit when none.
   - \`## Map gaps\`: each once. Omit when none.
   - \`## Fixing\`: one line: findings are fixed through the writing skills (write-goal, write-scenario, write-requirement, decompose-goal; GLOSSARY.md through mattpocock-skills:domain-modeling), with Alef's OK on each draft; this report changes no issue.
   - \`## Not checked\`, last: *Correct* and *agreed*: only stakeholders can confirm them (§16.3, p. 300; for requirements, Correct [@iso29148, sec. 5.2.5, p. 13]). *Up to date* (p. 301). Traceability to later phases: the project has no design, code or tests. Then the leads, each once, one line each.
Return the report's path and the merged row count.`,
  {
    label: 'report', phase: 'Report',
    schema: { type: 'object', properties: { path: { type: 'string' }, rows: { type: 'integer' } }, required: ['path', 'rows'] },
  },
)
return { snapshot: snap.taken, report: report && report.path, rows: report && report.rows, gaps }

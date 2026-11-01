export const meta = {
  name: 'elicitation-audit',
  description: 'Audit the elicitation docs read-only and write a triaged, clustered issues list',
  whenToUse: 'Step 1 of /fix-elicitation-issues, and the re-audit inside elicitation-fix. args: {root, issuesFile, since?, extraIssues?} — since: only audit files changed since that commit; extraIssues: issues found elsewhere (e.g. a review) to triage with the rest',
  phases: [
    { title: 'Check', detail: 'mechanical checks and the list of units to audit' },
    { title: 'Audit', detail: 'one agent per batch of units, plus a fixed cross-doc checklist' },
    { title: 'Triage', detail: 'verify, apply rulings, dedupe, cluster, write the issues file' },
  ],
}

const ROOT = args.root
const ISSUES = args.issuesFile
const SINCE = args.since ? ` --since ${args.since}` : ''
const BATCHES = 6

const CONTEXT = `Repo root: ${ROOT}
Read ${ROOT}/.claude/elicitation-rules.md first. It defines the scope, what may change, what counts as an issue (raise nothing else) and the rulings and deferred items the authors already settled (never raise those again).`

const ISSUE = {
  type: 'object',
  properties: {
    location: { type: 'string', description: 'file:line (repo-relative), plus other locations involved' },
    problem: { type: 'string' },
    evidence: { type: 'string', description: 'quotes showing the contradiction or error' },
    proposedFix: { type: 'string' },
    needsDecision: { type: 'boolean', description: 'true if fixing it requires a content judgment only the authors can make (what the interviewee meant, which version is correct)' },
    question: { type: 'string', description: 'if needsDecision: the question for the authors' },
    options: { type: 'array', items: { type: 'string' }, description: 'if needsDecision: 2-4 concrete options' },
  },
  required: ['location', 'problem', 'evidence', 'proposedFix', 'needsDecision'],
}

phase('Check')
const checks = await agent(
  `In ${ROOT}, run these two commands and report their output. Edit nothing.
1. \`python3 -I scripts/check-elicitation.py\`: every line it prints on stdout is a problem.
2. \`python3 -I scripts/check-elicitation.py --units${SINCE} --batch count/${BATCHES}\`: it prints a JSON array of batch sizes.`,
  {
    label: 'checks', phase: 'Check', effort: 'low',
    schema: {
      type: 'object',
      properties: { problems: { type: 'array', items: { type: 'string' } }, batchSizes: { type: 'array', items: { type: 'integer' } } },
      required: ['problems', 'batchSizes'],
    },
  },
)
const sizes = checks.batchSizes
log(`${checks.problems.length} mechanical problem(s); ${sizes.reduce((a, b) => a + b, 0)} units in ${sizes.length} batch(es)`)

phase('Audit')
const KINDS = `Each unit is one line of a doc, with the kinds of check it needs:
- claim: open every message it cites in 04-interviews/*/03-transcript.md (bare [n] inside an interview folder means that interview's message n). The line must say only what those messages say: who said it, what happened, numbers, costs, and any quote word for word.
- id: every B<n> and F-I<n>-<kk> on the line is defined (01-context.md, the synthesis files), and whatever the line says about it matches its definition.
- describes: open what the line links to or describes; the description must be accurate and current.
- count: the count in words matches what it counts.
- finding: the finding's category fits the definitions, and its cited beliefs and evidence support it.
- quote: the line has a quote whose citation isn't right after it, so no script checked it. Every quoted phrase attributed to someone must be word for word in the message it comes from; a phrase quoted from a document (a setup prompt, a plan) must match that document.
- frozen-section: a heading of the frozen report. Compare that section's body with its counterpart in the working copies under docs/11; every change to or removal of the frozen content must be explained in the report's header note or a ruling, unless it is only the ID renaming 00-ids.md describes. Additions that contradict nothing need not be.`
const VERDICTS = {
  type: 'object',
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: { unit: { type: 'string', description: 'the unit id, exactly as listed' }, ok: { type: 'boolean' }, issues: { type: 'array', items: ISSUE } },
        required: ['unit', 'ok'],
      },
    },
  },
  required: ['verdicts'],
}
const batchPrompt = (k, extra) => `${CONTEXT}

Run \`python3 -I scripts/check-elicitation.py --units${SINCE} --batch ${k}/${BATCHES}\` in the repo root. It prints the units you must audit. Read-only: edit nothing.
${KINDS}
Return exactly one verdict per unit, in order, using the unit id as printed. ok=true only after you actually checked it. A unit may have several issues.${extra || ''}`
const unitAudits = sizes.map((n, i) => async () => {
  const k = i + 1
  let r = await agent(batchPrompt(k), { label: `audit:batch${k}`, phase: 'Audit', schema: VERDICTS })
  const covered = r ? new Set(r.verdicts.map(v => v.unit)).size : 0
  if (covered < n) {
    log(`batch ${k}: ${covered}/${n} units covered, retrying`)
    r = await agent(batchPrompt(k, `\nA previous attempt covered only ${covered} of the ${n} units. Cover all ${n}.`), { label: `audit:batch${k}:retry`, phase: 'Audit', schema: VERDICTS })
  }
  const got = r ? new Set(r.verdicts.map(v => v.unit)).size : 0
  return { batch: k, expected: n, covered: got, issues: r ? r.verdicts.flatMap(v => v.issues || []) : [] }
})

const CROSS = [
  'The frozen report in docs/10-deliverables/ against the working copies under docs/11: section by section, is everything it has either still present, deliberately changed (and explained in its header note or a ruling), or listed in a ruling? Is its header note accurate?',
  'Every README.md and index: does it list every file and folder that exists next to it, and nothing that does not?',
  'The two synthesis files (05-synthesis.md and 04-interviews/s3-tiago/05-synthesis.md), the debriefs and the workshop docs: do they agree on each finding, belief, next step, owner and date?',
  '00-ids.md and 01-context.md: is every ID kind and belief used in the docs defined, and does every definition match how it is used?',
]
const crossAudit = async () => {
  const r = await agent(
    `${CONTEXT}\n\nCheck each item below across the whole scope${args.since ? ` (focus on what changed since ${args.since}: \`git diff ${args.since}..HEAD\`, but follow its effects anywhere)` : ''}. Read-only: edit nothing. Return one entry per item.\n${CROSS.map((c, i) => `${i + 1}. ${c}`).join('\n')}`,
    {
      label: 'audit:cross-doc', phase: 'Audit',
      schema: {
        type: 'object',
        properties: { items: { type: 'array', items: { type: 'object', properties: { item: { type: 'integer' }, ok: { type: 'boolean' }, issues: { type: 'array', items: ISSUE } }, required: ['item', 'ok'] } } },
        required: ['items'],
      },
    },
  )
  return { issues: r ? r.items.flatMap(i => i.issues || []) : [], covered: r ? r.items.length : 0 }
}

const [cross, ...units] = await parallel([crossAudit, ...unitAudits])
const gaps = units.filter(Boolean).filter(u => u.covered < u.expected).map(u => `batch ${u.batch}: ${u.covered}/${u.expected} units`)
if (!cross || cross.covered < CROSS.length) gaps.push(`cross-doc: ${cross ? cross.covered : 0}/${CROSS.length} items`)
units.forEach((u, i) => { if (!u) gaps.push(`batch ${i + 1}: agent died`) })
if (gaps.length) log(`COVERAGE GAPS: ${gaps.join('; ')}`)

const raw = [
  ...checks.problems.map(p => ({ location: p.split(': ')[0], problem: p, evidence: 'reported by scripts/check-elicitation.py', proposedFix: '', needsDecision: false })),
  ...(args.extraIssues || []),
  ...(cross ? cross.issues : []),
  ...units.filter(Boolean).flatMap(u => u.issues),
]
log(`${raw.length} candidate issues`)
if (!raw.length) return { clusters: [], dropped: [], gaps }

phase('Triage')
const TRIAGE = {
  type: 'object',
  properties: {
    clusters: {
      type: 'array',
      items: {
        type: 'object',
        properties: { id: { type: 'string', description: 'C1, C2, ...' }, title: { type: 'string' }, issues: { type: 'array', items: ISSUE } },
        required: ['id', 'title', 'issues'],
      },
    },
    dropped: { type: 'array', items: { type: 'object', properties: { problem: { type: 'string' }, reason: { type: 'string' } }, required: ['problem', 'reason'] } },
  },
  required: ['clusters', 'dropped'],
}
const triage = await agent(
  `${CONTEXT}\n\nCandidate issues:\n${JSON.stringify(raw, null, 2)}\n
1. Verify each one by reading the cited files. Drop it (listing it in "dropped" with a reason) if it is a false positive, a duplicate, not one of the kinds in "What counts as an issue", or already settled by a ruling or deferred item. Problems from scripts/check-elicitation.py are real unless the script is wrong; fill in a proposed fix for them.
2. For each survivor that needs an author decision, make sure it has a clear question and 2-4 concrete options. Everything else needs a concrete proposed fix that obeys "What may change".
3. Group every survivor into clusters of issues that touch the same IDs, files or concept, so one agent can fix a cluster in one coherent commit. No limit on the number of clusters; never drop an issue to keep clusters few. Order clusters so upstream definitions (00-ids, findings) come before downstream mentions (syntheses, READMEs, deliverable header notes).
4. Write the result as a Markdown checklist to ${ISSUES} (outside the repo; do NOT create it inside the repo): one "## <id> <title>" section per cluster, each issue as "- [ ] location — problem — proposed fix", prefixed "[NEEDS DECISION]" where applicable, then a "## Dropped" section.
Do not edit any repo file.`,
  { label: 'triage', phase: 'Triage', schema: TRIAGE },
)
log(`${triage.clusters.reduce((n, c) => n + c.issues.length, 0)} issues in ${triage.clusters.length} clusters; ${triage.dropped.length} dropped`)
return { ...triage, gaps }

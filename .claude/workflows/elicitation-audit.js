export const meta = {
  name: 'elicitation-audit',
  description: 'Audit the elicitation docs read-only and write a triaged, clustered issues list',
  whenToUse: 'Step 1 of /fix-elicitation-issues. args: {root, issuesFile}',
  phases: [
    { title: 'Audit', detail: 'two auditors, different angles' },
    { title: 'Triage', detail: 'verify, dedupe, cluster, write the issues file' },
  ],
}

const ROOT = args.root
const ISSUES = args.issuesFile

const CONTEXT = `Repo root: ${ROOT}
The docs in scope are everything under docs/11-requirements-elicitation/ and docs/10-deliverables/ (plus the root README.md where it describes them).
The IDs are defined in docs/11-requirements-elicitation/00-ids.md. Category definitions are in docs/11-requirements-elicitation/04-interviews/s3-tiago/05-synthesis.md. The project skill .claude/skills/elicitation-consistency/SKILL.md lists the kinds of inconsistency that tend to occur — read it.
Rules: files in docs/10-deliverables/ are frozen snapshots — only their header note may change, never the report body. Historical files (plans, setup prompts, transcripts) record what was used at the time — add a note rather than rewriting them; never change what an interviewee said in a transcript.`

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
const AUDIT = { type: 'object', properties: { issues: { type: 'array', items: ISSUE } }, required: ['issues'] }

phase('Audit')
const ANGLES = [
  ['cross-refs', 'Cross-references and structure: IDs (B<n>, F-I<n>-<kk>, message IDs) used vs defined, counts in words ("four beliefs", "three interviews"), numbered table rows standing for beliefs, README/index notes that misdescribe files, broken relative links, stale mentions left after renames/splits. Also run `bash scripts/trace.sh -` and report what it flags.'],
  ['claims', 'Claims against evidence: every finding, debrief and synthesis sentence that cites transcript messages — open the cited messages in 04-interviews/*/03-transcript.md and check they say what is claimed; check each finding category against the definitions (a conflict needs two positions that cannot both be true); check the two synthesis files, debriefs and workshop docs agree with each other; check "What changed" sections are within 150–200 words.'],
]
const audits = await parallel(ANGLES.map(([key, a]) => () => agent(
  `${CONTEXT}\n\nAudit these docs for problems and inconsistencies. Read-only: do not edit anything.\nYour angle: ${a}\nReport only real problems with concrete evidence (quotes). No style nitpicks.`,
  { label: `audit:${key}`, phase: 'Audit', schema: AUDIT },
)))
const raw = audits.filter(Boolean).flatMap(a => a.issues)
log(`${raw.length} candidate issues found`)
if (!raw.length) return { clusters: [], dropped: [] }

phase('Triage')
const TRIAGE = {
  type: 'object',
  properties: {
    clusters: {
      type: 'array',
      maxItems: 6,
      items: {
        type: 'object',
        properties: {
          id: { type: 'string', description: 'C1, C2, ...' },
          title: { type: 'string' },
          issues: { type: 'array', items: ISSUE },
        },
        required: ['id', 'title', 'issues'],
      },
    },
    dropped: { type: 'array', items: { type: 'object', properties: { problem: { type: 'string' }, reason: { type: 'string' } }, required: ['problem', 'reason'] } },
  },
  required: ['clusters', 'dropped'],
}
const triage = await agent(
  `${CONTEXT}\n\nTwo auditors produced these candidate issues:\n${JSON.stringify(raw, null, 2)}\n\n1. Verify each one by reading the cited files; drop false positives and duplicates (list them in "dropped" with a reason).\n2. For each survivor that needs an author decision, make sure it has a clear question and 2-4 concrete options.\n3. Group the survivors into at most 6 clusters of issues that touch the same IDs/files/concept, so one agent can fix a cluster in one coherent commit. Order clusters so upstream definitions (00-ids, findings) come before downstream mentions (syntheses, READMEs, deliverable header notes).\n4. Write the result as a Markdown checklist to ${ISSUES} (outside the repo — do NOT create it inside the repo): one "## <id> <title>" section per cluster, each issue as "- [ ] location — problem — proposed fix", prefixed "[NEEDS DECISION]" where applicable, then a "## Dropped" section.\nDo not edit any repo file.`,
  { label: 'triage', phase: 'Triage', schema: TRIAGE },
)
log(`${triage.clusters.reduce((n, c) => n + c.issues.length, 0)} issues in ${triage.clusters.length} clusters; ${triage.dropped.length} dropped`)
return triage

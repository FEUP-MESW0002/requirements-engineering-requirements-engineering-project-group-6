export const meta = {
  name: 'elicitation-fix',
  description: 'Fix approved elicitation-doc issue clusters one at a time, verify each commit, stop on the first failure',
  whenToUse: 'Step 3 of /fix-elicitation-issues. args: {root, issuesFile, baseCommit, clusters} where clusters come from elicitation-audit, trimmed by the user, with each decided issue carrying a "decision" field',
  phases: [
    { title: 'Fix', detail: 'per cluster: fix + commit, then independent verify' },
    { title: 'Review', detail: 'fresh agent checks all commits together' },
  ],
}

const ROOT = args.root
const ISSUES = args.issuesFile

const CONTEXT = `Repo root: ${ROOT}
The docs in scope are everything under docs/11-requirements-elicitation/ and docs/10-deliverables/ (plus the root README.md where it describes them).
The IDs are defined in docs/11-requirements-elicitation/00-ids.md. Category definitions are in docs/11-requirements-elicitation/04-interviews/s3-tiago/05-synthesis.md.
Rules: files in docs/10-deliverables/ are frozen snapshots — only their header note may change, never the report body. Historical files (plans, setup prompts, transcripts) record what was used at the time — add a note rather than rewriting them; never change what an interviewee said in a transcript.`

const FIX = {
  type: 'object',
  properties: {
    status: { type: 'string', enum: ['committed', 'nothing-committed', 'blocked'] },
    commit: { type: 'string', description: 'short hash, or empty' },
    summary: { type: 'string', description: '1-3 sentences' },
    blocker: { type: 'string', description: 'if blocked: what needs the authors' },
  },
  required: ['status', 'commit', 'summary'],
}
const VERDICT = {
  type: 'object',
  properties: {
    ok: { type: 'boolean' },
    problems: { type: 'array', items: { type: 'string', description: 'file:line — problem' } },
  },
  required: ['ok', 'problems'],
}

const fixPrompt = (c, extra) => `${CONTEXT}\n\nFix cluster ${c.id} "${c.title}". Issues:\n${JSON.stringify(c.issues, null, 2)}\n\nIssues with a "decision" field were decided by the authors: apply that decision exactly. Issues with needsDecision but no decision were deferred: leave them alone. If you hit something else that needs an author judgment, don't guess: stop and return status "blocked" with the question.
The full issues list is at ${ISSUES}; earlier clusters may already be fixed, so re-read the current files rather than trusting old line numbers.
Run the elicitation-consistency skill (Skill tool, skill "elicitation-consistency") on your change before committing, and fix what it reports.
Commit on main in the repo's existing style (e.g. "docs(elicitation): ..."). Stage only the doc files you changed. Never push. Never commit ${ISSUES}. Tick fixed items [x] in ${ISSUES}.${extra || ''}`

phase('Fix')
const results = []
let stopped = null
for (const c of args.clusters) {
  let r = await agent(fixPrompt(c), { label: `fix:${c.id}`, phase: 'Fix', schema: FIX })
  if (!r || r.status === 'blocked') { stopped = { cluster: c.id, reason: r ? r.blocker : 'fix agent died' }; results.push({ id: c.id, ...(r || {}) }); break }
  if (r.status === 'committed') {
    let v = await agent(
      `${CONTEXT}\n\nIndependently verify commit ${r.commit} (git show ${r.commit}), which claims to fix cluster ${c.id}:\n${JSON.stringify(c.issues, null, 2)}\nTry to find problems: an issue claimed fixed but not fixed; a decision not applied as stated; a new inconsistency elsewhere in the docs (grep for dependent mentions, counts, IDs); a claim that the cited transcript messages don't support; an edited frozen deliverable body; a rewritten historical file. Run \`bash scripts/trace.sh -\` — it must exit 0. Read-only.`,
      { label: `verify:${c.id}`, phase: 'Fix', schema: VERDICT },
    )
    if (v && !v.ok) {
      log(`${c.id}: verifier found ${v.problems.length} problem(s), one repair attempt`)
      r = await agent(fixPrompt(c, `\n\nYour earlier commit ${r.commit} already addressed this cluster, but an independent verifier found:\n${v.problems.join('\n')}\nFix these in a new commit (do not amend).`), { label: `repair:${c.id}`, phase: 'Fix', schema: FIX })
      v = r && r.status === 'committed' ? await agent(
        `${CONTEXT}\n\nRe-verify cluster ${c.id} after repair commit ${r.commit}. Earlier problems:\n${v.problems.join('\n')}\nAre they fixed, and is nothing new broken? Run \`bash scripts/trace.sh -\`. Read-only.`,
        { label: `reverify:${c.id}`, phase: 'Fix', schema: VERDICT },
      ) : v
      if (!r || !v || !v.ok) { stopped = { cluster: c.id, reason: v ? v.problems.join('\n') : 'repair failed' }; results.push({ id: c.id, ...(r || {}) }); break }
    }
  }
  results.push({ id: c.id, ...r })
  log(`${c.id}: ${r.status}${r.commit ? ' ' + r.commit : ''}`)
}
if (stopped) {
  const left = args.clusters.slice(args.clusters.findIndex(c => c.id === stopped.cluster) + 1).map(c => c.id)
  log(`Stopped at ${stopped.cluster}; not started: ${left.join(', ') || 'none'}`)
}

phase('Review')
const review = await agent(
  `${CONTEXT}\n\nThe commits on main since ${args.baseCommit} fix inconsistencies in these docs. Review them together (git log ${args.baseCommit}..HEAD, git diff ${args.baseCommit}..HEAD), looking especially for interactions between commits: did a later fix contradict an earlier one, or leave a mention stale? Does \`bash scripts/trace.sh -\` exit 0? Read-only. Return a short list of concrete problems with file:line, or "no problems".`,
  { label: 'review', phase: 'Review' },
)

return { results, stopped, review }

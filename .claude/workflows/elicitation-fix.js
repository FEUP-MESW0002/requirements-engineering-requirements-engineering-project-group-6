export const meta = {
  name: 'elicitation-fix',
  description: 'Fix approved elicitation-doc issue clusters, re-audit what changed until nothing new turns up, then confirm with a full audit',
  whenToUse: 'Step 3 of /fix-elicitation-issues. args: {root, issuesFile, baseCommit, clusters, maxRounds?} where clusters come from elicitation-audit, trimmed by the user, with each decided issue carrying a "decision" field',
  phases: [
    { title: 'Fix', detail: 'per cluster: fix + commit, then independent verify' },
    { title: 'Review', detail: 'fresh agent checks the round\'s commits together' },
    { title: 'Re-audit', detail: 'audit the files the round changed; new issues start the next round' },
    { title: 'Confirm', detail: 'full audit; stable only if it finds nothing' },
  ],
}

const ROOT = args.root
const ISSUES = args.issuesFile
const MAX_ROUNDS = args.maxRounds || 3
const sibling = suffix => ISSUES.replace(/(\.md)?$/, `.${suffix}.md`)

const CONTEXT = `Repo root: ${ROOT}
Read ${ROOT}/.claude/elicitation-rules.md first: it defines what may change, what counts as an issue, and the rulings the authors already settled.`

const ISSUE = {
  type: 'object',
  properties: {
    location: { type: 'string' }, problem: { type: 'string' }, evidence: { type: 'string' }, proposedFix: { type: 'string' },
    needsDecision: { type: 'boolean' }, question: { type: 'string' }, options: { type: 'array', items: { type: 'string' } },
  },
  required: ['location', 'problem', 'evidence', 'proposedFix', 'needsDecision'],
}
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
  properties: { ok: { type: 'boolean' }, problems: { type: 'array', items: { type: 'string', description: 'file:line — problem' } } },
  required: ['ok', 'problems'],
}

const fixPrompt = (c, extra) => `${CONTEXT}\n\nFix cluster ${c.id} "${c.title}". Issues:\n${JSON.stringify(c.issues, null, 2)}\n\nIssues with a "decision" field were decided by the authors: apply that decision exactly. Issues with needsDecision but no decision were deferred: leave them alone. If you hit something else that needs an author judgment, don't guess: stop and return status "blocked" with the question.
Earlier clusters may already be fixed, so re-read the current files rather than trusting old line numbers. The issues list is at ${ISSUES}.
Run the elicitation-consistency skill (Skill tool, skill "elicitation-consistency") on your change before committing, and fix what it reports. Skip its step 5 (independent review): this workflow has a separate agent verify your commit.
\`python3 -I scripts/check-elicitation.py\` must report nothing your change introduced.
Commit on main in the repo's existing style (e.g. "docs(elicitation): ..."). Stage only the doc files you changed. Never push. Never commit ${ISSUES}. Tick fixed items [x] in ${ISSUES}.${extra || ''}`

const verifyPrompt = (c, commit) => `${CONTEXT}\n\nIndependently verify commit ${commit} (git show ${commit}), which claims to fix cluster ${c.id}:\n${JSON.stringify(c.issues, null, 2)}\nTry to find problems: an issue claimed fixed but not fixed; a decision not applied as stated; a new inconsistency elsewhere in the docs (grep for dependent mentions, counts, IDs); a claim the cited transcript messages don't support; a change that breaks "What may change". Run \`python3 -I scripts/check-elicitation.py\`: nothing it reports may come from this commit. Report only problems that are issues under the rules file. Read-only.`

async function fixClusters(clusters, results) {
  for (const c of clusters) {
    let r = await agent(fixPrompt(c), { label: `fix:${c.id}`, phase: 'Fix', schema: FIX })
    if (!r || r.status === 'blocked') { results.push({ id: c.id, ...(r || {}) }); return { cluster: c.id, reason: r ? r.blocker : 'fix agent died' } }
    if (r.status === 'committed') {
      let v = await agent(verifyPrompt(c, r.commit), { label: `verify:${c.id}`, phase: 'Fix', schema: VERDICT })
      if (v && !v.ok) {
        log(`${c.id}: verifier found ${v.problems.length} problem(s), one repair attempt`)
        const first = r
        r = await agent(fixPrompt(c, `\n\nYour earlier commit ${r.commit} already addressed this cluster, but an independent verifier found:\n${v.problems.join('\n')}\nFix these in a new commit (do not amend).`), { label: `repair:${c.id}`, phase: 'Fix', schema: FIX })
        if (r && r.status === 'committed') {
          results.push({ id: c.id, ...first })
          v = await agent(`${CONTEXT}\n\nRe-verify cluster ${c.id} after repair commit ${r.commit}. Earlier problems:\n${v.problems.join('\n')}\nAre they fixed, and is nothing new broken? Run \`python3 -I scripts/check-elicitation.py\`. Read-only.`, { label: `reverify:${c.id}`, phase: 'Fix', schema: VERDICT })
        }
        if (!r || !v || !v.ok) { results.push({ id: c.id, ...(r || {}) }); return { cluster: c.id, reason: v ? v.problems.join('\n') : 'repair failed' } }
      }
    }
    results.push({ id: c.id, ...r })
    log(`${c.id}: ${r.status}${r.commit ? ' ' + r.commit : ''}`)
  }
  return null
}

const results = []
let clusters = args.clusters
let roundBase = args.baseCommit
let stopped = null, pendingDecisions = [], remaining = [], rounds = 0

while (true) {
  rounds++
  phase('Fix')
  const before = results.length
  stopped = await fixClusters(clusters, results)
  if (stopped) {
    const left = clusters.slice(clusters.findIndex(c => c.id === stopped.cluster) + 1).map(c => c.id)
    log(`Stopped at ${stopped.cluster}; not started: ${left.join(', ') || 'none'}`)
    stopped.notStarted = left
    break
  }
  const commits = results.slice(before).map(r => r.commit).filter(Boolean)
  if (!commits.length) { log(`round ${rounds}: nothing committed`); break }

  phase('Review')
  const review = await agent(
    `${CONTEXT}\n\nThe commits on main since ${roundBase} fix inconsistencies in these docs. Review them together (git log ${roundBase}..HEAD, git diff ${roundBase}..HEAD), looking especially for interactions between commits: did a later fix contradict an earlier one, or leave a mention stale? Report only issues under the rules file. Read-only.`,
    { label: `review:round${rounds}`, phase: 'Review', schema: { type: 'object', properties: { issues: { type: 'array', items: ISSUE } }, required: ['issues'] } },
  )

  phase('Re-audit')
  const re = await workflow('elicitation-audit', { root: ROOT, issuesFile: sibling(`round${rounds}`), since: roundBase, extraIssues: review ? review.issues : [] })
  roundBase = commits[commits.length - 1]
  const next = re.clusters.map(c => ({ ...c, id: `R${rounds + 1}-${c.id}` }))
  const pending = next.flatMap(c => c.issues.filter(i => i.needsDecision && !i.decision).map(i => ({ ...i, cluster: c.id })))
  pendingDecisions.push(...pending.filter(p => !pendingDecisions.some(q => q.location === p.location && q.question === p.question)))
  clusters = next.map(c => ({ ...c, issues: c.issues.filter(i => !(i.needsDecision && !i.decision)) })).filter(c => c.issues.length)
  log(`round ${rounds}: re-audit found ${clusters.reduce((n, c) => n + c.issues.length, 0)} fixable issue(s), ${pending.length} needing a decision`)
  if (!clusters.length) break
  if (rounds >= MAX_ROUNDS) { remaining = clusters; log(`round limit (${MAX_ROUNDS}) reached; ${clusters.length} cluster(s) left`); break }
}

let confirm = null
if (!stopped && !remaining.length && !pendingDecisions.length) {
  phase('Confirm')
  confirm = await workflow('elicitation-audit', { root: ROOT, issuesFile: sibling('confirm') })
}
const stable = !!confirm && confirm.clusters.length === 0 && confirm.gaps.length === 0
log(stable ? 'STABLE: the full confirmation audit found nothing' : 'NOT STABLE: see stopped / pendingDecisions / remaining / confirm')

return { results, rounds, stopped, pendingDecisions, remaining, confirm, stable }

export const meta = {
  name: 'pohl-transcribe',
  description: "Transcribe spreads of Pohl's book to Markdown with Claude Haiku, one agent per spread",
  whenToUse: "Transcribing a page range of Pohl's scanned book (decisions 1-2 of docs/grilling/2026-11-26-pohl-requirements-skills.md). args: {root, books, first, last, outDir} — root: repo checkout holding scripts/; books: folder with the PDF and pohl-2010-ocr/; first/last: book pages (a spread is included when either page is in range; front matter counts as page 0); outDir: where pp-X-Y.md files go. Spreads whose file already exists are skipped.",
  phases: [
    { title: 'Render', detail: 'scripts/pohl-render.sh lists the spreads and renders their images' },
    { title: 'Transcribe', detail: 'one Haiku agent per spread', model: 'haiku' },
  ],
}

const { root, books, first, last, outDir } = args
const IMG = `${books}/pohl-2010-img`

phase('Render')
const render = await agent(
  `Run this command and report its output. Edit nothing.
POHL_BOOKS="${books}" "${root}/scripts/pohl-render.sh" ${first} ${last} "${IMG}"
It prints one spread name per line (pp-104-105, for example). Then list which of those spreads already have a non-empty file "${outDir}/<spread>.md".`,
  {
    label: 'render', phase: 'Render', model: 'haiku', effort: 'low',
    schema: {
      type: 'object',
      properties: {
        spreads: { type: 'array', items: { type: 'string' } },
        done: { type: 'array', items: { type: 'string' } },
        error: { type: 'string', description: 'stderr if the command failed' },
      },
      required: ['spreads', 'done'],
    },
  },
)
if (!render || render.error) throw new Error(`render failed: ${render ? render.error : 'no reply'}`)
const todo = render.spreads.filter(s => !render.done.includes(s))
log(`${render.spreads.length} spread(s), ${render.done.length} already transcribed, ${todo.length} to go`)

phase('Transcribe')
const results = await parallel(todo.map(spread => () => {
  const [left, right] = spread.replace('pp-', '').split('-')
  return agent(
    `Read ${root}/scripts/pohl-transcribe-prompt.md and follow it, with SPREAD = ${IMG}/${spread}, LEFT_PAGE = ${left}, RIGHT_PAGE = ${right}.
Look at the three images with the Read tool. Instead of replying with the Markdown, write it with the Write tool to "${outDir}/${spread}.md". Reply with only the word "done".`,
    { label: spread, phase: 'Transcribe', model: 'haiku' },
  )
}))
// Anything but "done" (a refusal, an error) means no file was written.
const failed = todo.filter((spread, i) => {
  if ((results[i] || '').trim() === 'done') return false
  log(`${spread} failed: ${results[i] || 'no reply'}`)
  return true
})
return { transcribed: todo.length - failed.length, failed }

// Issue bodies written by GitHub issue forms: one `### <Field>` heading per field. Also the small text helpers the other modules share.

export const escapeRegExp = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// An issue's labels come as objects from the API and as names in patches.
export const labelNames = (labels) => labels.map((l) => (typeof l === 'string' ? l : l.name));

// Returns [{ name, text }] in body order; GitHub's "_No response_" placeholder becomes ''.
export function parseSections(body) {
  const sections = [];
  for (const line of (body ?? '').replace(/\r\n/g, '\n').split('\n')) {
    const heading = line.match(/^### (.+?)\s*$/);
    if (heading) sections.push({ name: heading[1], lines: [] });
    else sections.at(-1)?.lines.push(line);
  }
  return sections.map(({ name, lines }) => {
    const text = lines.join('\n').trim();
    return { name, text: text === '_No response_' ? '' : text };
  });
}

// Distinct issue numbers referenced as #NN, in order of appearance.
export function issueRefs(text) {
  return [...new Set([...text.matchAll(/(?<![\w&])#(\d+)\b/g)].map((m) => Number(m[1])))];
}

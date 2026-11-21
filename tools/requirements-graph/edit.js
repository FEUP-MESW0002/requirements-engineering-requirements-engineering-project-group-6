// Pure helpers for editing an item: issue body sections, changelog rows, scoped labels.

// values: { <Field>: text }. Rewrites only sections whose trimmed text differs; every other byte
// is kept. An empty value becomes GitHub's `_No response_`; a field with no section is appended.
export function replaceSections(body, values) {
  let out = body ?? '';
  for (const [name, value] of Object.entries(values)) {
    const text = value.replace(/\r\n/g, '\n').trim() || '_No response_';
    const heading = new RegExp(`^### ${name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}[ \\t]*\\r?$`, 'm').exec(out);
    if (!heading) {
      if (text !== '_No response_') out = `${out ? out.replace(/\s*$/, '\n\n') : ''}### ${name}\n\n${text}\n`;
      continue;
    }
    const start = heading.index + heading[0].length;
    const next = out.slice(start).search(/^### /m);
    const end = next < 0 ? out.length : start + next;
    const region = out.slice(start, end);
    const current = region.trim();
    if ((current.replace(/\r\n/g, '\n') || '_No response_') === text) continue;
    const [lead, trail] = current ? [region.match(/^\s*/)[0], region.match(/\s*$/)[0]] : ['\n\n', next < 0 ? '\n' : '\n\n'];
    out = out.slice(0, start) + lead + text + trail + out.slice(end);
  }
  return out;
}

const CHANGELOG_HEADER = '| Version | Date | Change | Author |\n|---|---|---|---|';

// Appends `| version | date | change | author |` to a Changelog section's text (a table, possibly empty).
export function appendChangelogRow(text, { version, date, change, author }) {
  const cell = (s) => String(s ?? '').replace(/\|/g, '\\|').replace(/\s*\n\s*/g, ' ').trim();
  const row = `| ${[version, date, change, author].map(cell).join(' | ')} |`;
  return `${text.trim() || CHANGELOG_HEADER}\n${row}`;
}

// Label names with every `<scope>:` label replaced by `<scope>:<value>` (none if value is empty).
export function setScopedLabel(labels, scope, value) {
  const names = labels.map((l) => (typeof l === 'string' ? l : l.name)).filter((n) => !n.startsWith(`${scope}:`));
  return value ? [...names, `${scope}:${value}`] : names;
}

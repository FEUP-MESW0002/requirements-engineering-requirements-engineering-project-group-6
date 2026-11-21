// GitHub issue-form templates (.github/ISSUE_TEMPLATE/*.yaml) -> form fields.

// Returns { name, labels, fields: [{ type, label, description?, options?, value?, default?, required, ... }] }
// in template order. Markdown blocks are skipped: they produce no `### <Field>` section in the body.
export function parseTemplate(text) {
  const doc = parseYaml(text);
  return {
    name: doc.name,
    labels: doc.labels ?? [],
    fields: (doc.body ?? [])
      .filter((b) => b.type !== 'markdown')
      .map(({ type, id, attributes = {}, validations = {} }) => ({
        type,
        ...(id && { id }),
        ...attributes,
        required: validations.required === true,
      })),
  };
}

// shortcut: a YAML subset (block maps and sequences, flow arrays, quoted/plain scalars, `|` block scalars),
// enough for issue forms; switch to a real YAML parser if a template needs anchors, `>` or multi-line flow.
function parseYaml(text) {
  const lines = text.replace(/\r\n/g, '\n').split('\n');
  let i = 0;
  const indentOf = (line) => line.match(/^ */)[0].length;
  const skipBlank = () => {
    while (i < lines.length && /^\s*(#.*)?$/.test(lines[i])) i++;
  };

  function block() {
    skipBlank();
    const indent = indentOf(lines[i]);
    return lines[i].trimStart().startsWith('- ') ? seq(indent) : map(indent);
  }

  function seq(indent) {
    const items = [];
    for (skipBlank(); i < lines.length && indentOf(lines[i]) === indent && lines[i].trimStart().startsWith('- '); skipBlank()) {
      const rest = lines[i].slice(indent + 2);
      if (/^[\w-]+:(\s|$)/.test(rest)) {
        lines[i] = ' '.repeat(indent + 2) + rest; // re-read the item's first key as part of its map
        items.push(map(indent + 2));
      } else {
        items.push(scalar(rest));
        i++;
      }
    }
    return items;
  }

  function map(indent) {
    const obj = {};
    for (skipBlank(); i < lines.length && indentOf(lines[i]) === indent; skipBlank()) {
      const m = lines[i].slice(indent).match(/^([\w-]+):(?:\s+(.*))?$/);
      if (!m) throw new Error(`Unsupported YAML at line ${i + 1}: ${lines[i]}`);
      const [, key, rest = ''] = m;
      i++;
      if (/^\|-?$/.test(rest)) obj[key] = blockScalar(indent, rest === '|-');
      else if (rest && !rest.startsWith('#')) obj[key] = scalar(rest);
      else {
        skipBlank();
        const child = i < lines.length ? lines[i] : '';
        const nested = indentOf(child) > indent || (indentOf(child) === indent && child.trimStart().startsWith('- '));
        obj[key] = nested ? block() : null;
      }
    }
    return obj;
  }

  function blockScalar(indent, strip) {
    const body = [];
    while (i < lines.length && (lines[i].trim() === '' || indentOf(lines[i]) > indent)) body.push(lines[i++]);
    while (body.length && body.at(-1).trim() === '') body.pop();
    const pad = Math.min(...body.filter((l) => l.trim()).map(indentOf));
    const text = body.map((l) => l.slice(pad)).join('\n');
    return strip ? text : text + '\n';
  }

  return block();
}

function scalar(s) {
  s = s.trim();
  if (s.startsWith('"')) return JSON.parse(s.match(/^"(?:[^"\\]|\\.)*"/)[0]);
  if (s.startsWith("'")) return s.match(/^'((?:[^']|'')*)'/)[1].replace(/''/g, "'");
  if (s.startsWith('[')) return [...s.slice(1, s.lastIndexOf(']')).matchAll(/"(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[^,\s][^,]*/g)].map((m) => scalar(m[0]));
  s = s.replace(/\s+#.*$/, '');
  if (/^-?\d+$/.test(s)) return Number(s);
  if (s === 'true' || s === 'false') return s === 'true';
  return s;
}

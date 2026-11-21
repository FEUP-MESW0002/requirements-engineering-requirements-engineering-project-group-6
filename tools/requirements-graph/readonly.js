// Read-only items (beliefs, findings) are read from the elicitation docs named in the model.

// GitHub's heading anchor. shortcut: ignores the -1, -2 suffixes of repeated headings; add them if a doc repeats one.
const slug = (heading) => heading.trim().toLowerCase().replace(/[^\p{L}\p{N} _-]/gu, '').replace(/ /g, '-');

// nodes: [{ id, title, url, kind, colour, readOnly: true, sections: [] }], one per ID that starts a
// heading, list item or table row in a file of the kind's `definedIn`. IDs mentioned elsewhere are references.
// docs: { [path]: text }; blobBase: e.g. 'https://github.com/owner/repo/blob/main/'.
export function readOnlyItems(model, docs, blobBase) {
  const nodes = [];
  for (const kind of model.itemKinds.filter((k) => k.readOnly)) {
    const defines = new RegExp(`^(?:#+ |- |\\| ?)(?:\\*\\*)?(${kind.idPattern})\\b`);
    for (const path of kind.definedIn) {
      let anchor = '';
      for (const line of (docs[path] ?? '').split(/\r?\n/)) {
        const heading = line.match(/^#+ (.*)/);
        if (heading) anchor = slug(heading[1]);
        const id = line.match(defines)?.[1];
        if (!id) continue;
        const title = line.replace(/^(#+ |- |\| ?)/, '').replace(/\*\*/g, '').replace(/ ?\|\s*$/, '').trim();
        nodes.push({ id, title, url: `${blobBase}${path}#${anchor}`, kind: kind.name, colour: kind.colour, readOnly: true, sections: [] });
      }
    }
  }
  return nodes;
}

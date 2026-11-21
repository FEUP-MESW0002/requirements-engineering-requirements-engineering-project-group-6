// Edit form for one item, generated from its issue template. Logic lives in template.js, edit.js and github.js.
import { parseSections } from './sections.js';
import { replaceSections, appendChangelogRow, setScopedLabel } from './edit.js';

const el = (tag, props = {}, ...children) => {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
};

// A labelled control per template field, filled from `current` (Map field -> text). Returns { rows, controls }.
function fieldForm(template, current) {
  const controls = new Map();
  const rows = template.fields.map((f) => {
    const value = current.get(f.label) ?? '';
    let control;
    if (f.type === 'dropdown') {
      const options = f.options.includes(value) || !value ? f.options : [value, ...f.options];
      control = el('select', {}, el('option', { value: '', textContent: '—' }), ...options.map((o) => el('option', { value: o, textContent: o })));
    } else if (f.type === 'input') control = el('input', { type: 'text' });
    else control = el('textarea', { rows: 4 });
    control.value = value;
    controls.set(f.label, control);
    return el('label', {}, el('h3', { textContent: f.label + (f.required ? ' *' : '') }), f.description ? el('small', { textContent: f.description }) : '', control);
  });
  return { rows, controls };
}

// Form for a new item: a title and the template's fields, prefilled from `values`. onSubmit({ title, values }) creates it.
export function showCreator({ container, heading, template, values, onSubmit }) {
  const { rows, controls } = fieldForm(template, new Map(Object.entries(values)));
  const title = el('input', { type: 'text', required: true });
  const message = el('p', { role: 'alert' });
  const save = el('button', { type: 'submit', textContent: 'Create' });
  const form = el('form', { className: 'editor' }, el('h2', { textContent: heading }), el('label', {}, el('h3', { textContent: 'Title *' }), title), ...rows, message, save);
  form.addEventListener('submit', async (evt) => {
    evt.preventDefault();
    save.disabled = true;
    message.textContent = 'Creating…';
    try {
      await onSubmit({ title: title.value.trim(), values: Object.fromEntries([...controls].map(([name, c]) => [name, c.value])) });
    } catch (err) {
      message.textContent = `Not created: ${err.message}`;
      save.disabled = false;
    }
  });
  container.replaceChildren(form);
}

// template: parseTemplate() result; labels: the repo's labels; onSaved(issue) after a successful save.
export function showEditor({ container, issue, template, labels, github, onSaved }) {
  const { rows: fieldRows, controls } = fieldForm(template, new Map(parseSections(issue.body).map((s) => [s.name, s.text])));

  const scoped = (scope) => {
    const names = labels.map((l) => l.name).filter((n) => n.startsWith(`${scope}:`));
    const select = el('select', {}, el('option', { value: '', textContent: '—' }), ...names.map((n) => el('option', { value: n.slice(scope.length + 1), textContent: n.slice(scope.length + 1) })));
    select.value = issue.labels.map((l) => l.name ?? l).find((n) => n.startsWith(`${scope}:`))?.slice(scope.length + 1) ?? '';
    return select;
  };
  const statusSelect = scoped('status');
  const prioritySelect = scoped('priority');
  const message = el('p', { role: 'alert' });
  const save = el('button', { type: 'submit', textContent: 'Save' });

  const form = el(
    'form',
    { className: 'editor' },
    el('h2', { textContent: `Edit #${issue.number}` }),
    el('label', {}, el('h3', { textContent: 'Status' }), statusSelect),
    el('label', {}, el('h3', { textContent: 'Priority' }), prioritySelect),
    ...fieldRows,
    message,
    save,
  );
  form.addEventListener('submit', async (evt) => {
    evt.preventDefault();
    save.disabled = true;
    message.textContent = 'Saving…';
    try {
      const values = Object.fromEntries([...controls].map(([name, c]) => [name, c.value]));
      const { Changelog: changelog, ...content } = values;
      let body = replaceSections(issue.body, content);
      if (body !== (issue.body ?? '') && 'Changelog' in values) {
        const [version, author] = await Promise.all([github.currentMilestone(), github.login()]);
        const date = new Date().toISOString().slice(0, 10);
        const change = prompt(`Add a changelog row (${version ?? 'no milestone'}, ${date}, ${author})? Describe the change, or leave empty to skip.`);
        values.Changelog = change ? appendChangelogRow(changelog, { version, date, change, author }) : changelog;
      }
      if ('Changelog' in values) body = replaceSections(body, { Changelog: values.Changelog });
      const newLabels = setScopedLabel(setScopedLabel(issue.labels, 'status', statusSelect.value), 'priority', prioritySelect.value);
      const oldLabels = issue.labels.map((l) => l.name ?? l);
      const patch = {
        ...(body !== (issue.body ?? '') && { body }),
        ...(newLabels.join() !== oldLabels.join() && { labels: newLabels }),
      };
      if (!Object.keys(patch).length) {
        message.textContent = 'Nothing changed.';
        save.disabled = false;
        return;
      }
      onSaved(await github.updateIssue(issue.number, issue.updated_at, patch));
    } catch (err) {
      if (!err.conflict) {
        message.textContent = `Not saved: ${err.message}`;
        save.disabled = false;
        return;
      }
      // Keep the form so typed text can be copied, and show the newer version beside it.
      message.textContent = `Not saved: ${err.message}. Their version is below; copy what you need, then edit it.`;
      form.after(
        el('section', {}, el('h2', { textContent: 'Newer version on GitHub' }), ...parseSections(err.latest.body).flatMap((s) => [el('h3', { textContent: s.name }), el('pre', { textContent: s.text || '—' })]),
          el('button', { type: 'button', textContent: 'Edit the newer version', onclick: () => showEditor({ container, issue: err.latest, template, labels, github, onSaved }) })),
      );
    }
  });
  container.replaceChildren(form);
}

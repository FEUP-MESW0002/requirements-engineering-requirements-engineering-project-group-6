# Grilling record: requirements graph view

2026-11-21. Problem: navigating goals, requirements and scenarios through GitHub Issues is slow; the group wants to view and edit them as a graph, like Obsidian's graph view, and to define their own item and link kinds. Terms are defined in [GLOSSARY.md](../../GLOSSARY.md#requirements-model); storage is [ADR-0001](../adr/0001-issues-are-the-requirements-store.md).

## Decisions

### Store and runtime

1. **Store.** Issues stay the source of truth; the graph view reads and writes them through the GitHub API (ADR-0001).
2. **Users.** The whole group.
3. **Runtime.** Static single-page app on GitHub Pages (the org is on the Team plan). Each user signs in with a fine-grained PAT for this repo with Issues and Contents read/write, kept in the browser. The page holds no data. Opening it locally also works.
4. **Code.** In this repo under `tools/requirements-graph/`: plain HTML and JavaScript modules, no build step, Cytoscape.js from a CDN, deployed to Pages by a GitHub Actions workflow.

### Requirements model

5. **Model file.** One file in the repo declares the requirements model: item kinds (name, ID prefix, `type:` label, issue template, colour), their subkinds, and link kinds (name, from kinds, to kinds, one or many targets, required or not). The editor reads it at startup. Nothing about kinds is hard-coded.
6. **One model.** All kinds live in one model; a hierarchy is a link kind, and the graph filters by link kind. No separate taxonomies.
7. **Subkinds.** One level. A subkind shares its kind's template and fields and has its own ID prefix and `type:` label. A link rule names a kind (any subkind) or one subkind.
8. **Initial model.** Today's issues, unchanged:
   - Item kinds: goal; requirement with subkinds stakeholder (REQ-STK), system (REQ-SYS), quality (REQ-QLT) and functional (REQ-F); scenario; and the read-only kinds belief and finding.
   - Link kinds:

     | Link | From | To | Targets | Required |
     |---|---|---|---|---|
     | refines | goal, REQ-STK, REQ-F | goal | one | REQ-STK |
     | derives from | REQ-SYS, REQ-QLT | REQ-STK | one | yes |
     | satisfies | scenario | goal | one | yes |
     | traces to | scenario | requirement | many | no |
     | comes from | goal, requirement | belief, finding | many | yes |

   - Scenario's Kind dropdown stays a plain field. REQ-F issues are not migrated.
9. **Read-only kinds.** Belief and finding are declared with the ID patterns used in the elicitation docs; their items are read from the docs and link to their section, and are hidden by default. A Source entry that matches no known item (e.g. "Stakeholder 2") shows as text, not a node. No other read-only kinds in v1.
10. **Link storage.** Every link is a `### <Link kind>` section in the body of the item it goes from, listing `#NN` references or belief/finding IDs. No sub-issues; the reverse side is computed, not stored. The "Refined by" goal field is dropped; "Goal satisfied" becomes "Satisfies"; existing sub-issue relations are copied into sections and then removed (ADR-0001).
11. **Kinds create templates.** Adding an item kind creates its issue template (ID, Changelog, the fields you add, a subkind dropdown if it has subkinds, and a section per body link kind going from it) and its `type:` label, so items can still be created from GitHub.
12. **Model changes** are committed by the editor straight to `main` (only force-push and deletion are blocked there).
13. **Bulk edits.** With a preview of affected issues and a confirmation: rename an item kind, subkind, ID prefix, link kind or field (rewrites titles, ID fields, labels, headings); delete a link kind (removes its sections); move items to another kind or subkind; delete an item kind only once it has no items; change a link kind to one target only when no item has more than one (else list them).
14. **Bulk failure.** Issues are rewritten first and the model file committed last. An issue changed since the preview is skipped and reported. Re-running finishes the rest; the model changes only when every issue matches.

### Viewing

15. **Layout.** Obsidian-like: force-directed global graph, nodes coloured by kind, filters by kind, subkind, link kind and `area:`, and a local graph of the selected item (depth 1–2).
16. **Trace gaps.** An item missing a required link is highlighted; a "gaps only" filter lists them.

### Editing items and links

17. **Editing in v1.** Edit fields in a side panel; change status and priority labels; add and remove links; create items, including as a child or a parent of the selected item. Closing and deleting stay in GitHub.
18. **Forms** are generated at runtime from the issue templates; saving rewrites only the changed `### <Field>` sections.
19. **Conflicts.** Before saving, re-read the issue; if `updated_at` changed, refuse and show the newer version.
20. **Changelog.** When a content field changes, the save dialog offers a changelog row (version from the current milestone, date, author from the token's login). Optional.
21. **Link rules.** Drawing an edge infers the link kind from the model and asks if more than one fits; edges no rule allows are refused.
22. **One-target links.** Creating a parent for an item that has one inserts the new item between them. Drawing a new link of a one-target kind on an item that has one moves it, after confirmation.
23. **Goal refinement.** When a `leaf` goal gets its first sub-goal, ask AND or OR (default AND); when its last sub-goal goes, set it back to `leaf`. Requirements don't count.
24. **IDs.** The app asks once for the user's ID block and remembers it in the browser. A new item gets the next free number for its kind or subkind in that block, computed from live issues at save time; overridable. The `area:` label is copied from the selected item, or asked for.

### Follow-up

25. **Migration stays.** Reading links where they are today (sub-issues and the old text fields) was considered and rejected: links move to body sections as in decision 10. The old text and sub-issues disagree in a few issues (scenarios whose "Goal satisfied" names a REQ-STK, unfilled placeholders, unlinked REQ-F); the migration reports these for their authors instead of guessing (#44).
26. **Labels outside the model** (`traces:*`, `type:req-constraint`) stay in the repo and the editor ignores them.

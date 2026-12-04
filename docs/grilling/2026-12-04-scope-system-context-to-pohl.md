# Grilling record: scope the system context to the Pohl skills

2026-12-04.

**Problem:** The [system context grilling](2026-12-04-system-context-and-wiki.md) made the group's GitHub Wiki the published home of the system context. `scripts/sync-wiki.sh` then pushed `System-Context.md` to the Wiki next to João's `Home.md`. The group wants to keep its own Wiki and will likely redo much of this work there in its own way. So a page written by the Pohl skills crowds the group's Wiki, and mirroring the repository into it makes no sense.

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Decisions

1. **Unpublish from the group Wiki.** One Wiki commit deletes `System-Context.md` and keeps `Home.md`. The commit is pushed only after Alef's OK on its exact contents. From then on the group owns the Wiki, and no skill or script writes to it.
2. **Move the file to `docs/pohl/system-context.md`.** `docs/wiki/` is deleted. The name is lower case like the rest of the repository (`map.md`, `01-context.md`). We rejected the `write-system-context` skill folder because six skills read the file. We rejected `docs/references/pohl-2010/` because that folder holds the book.
3. **The file is the Pohl skills' working model, not a group deliverable.** It is an input that keeps skill drafts inside the system boundary. A line at its top says the group has not reviewed it and that the group Wiki is the team's own view. Its grey-zone open decisions stay with Alef.
4. **Delete the sync script.** `scripts/sync-wiki.sh` and its section in `scripts/README.md` are removed. The Wiki steps come out of `ask-pohl` and `write-system-context` (the publish reminder and the `.wiki.git` push rule). No copy is kept, because git history holds it.
5. **Point the skills at the new path.** `write-goal`, `decompose-goal`, `write-scenario`, `elaborate-scenarios`, `check-artefact` (with `context-rules.md`), `write-system-context` and `ask-pohl` read `docs/pohl/system-context.md`. The hard stop on a missing file and the boundary and grey-zone protocol (decisions 9–10 of the earlier grilling) stay as they are.
6. **Second amendment to ADR-0006.** It reverses the Wiki amendment, which stays as history. We rejected a new ADR as too heavy for reversing an amendment.
7. **Work on `t3/pohl-requirements-skills`.** Branch `docs/scope-system-context-to-pohl` starts from that branch and its PR targets it, because the files live there. A check on 2026-12-04 found every `t3/pohl-*` branch and `t3/system-context-and-wiki` (PR #187) merged into it. `main` was ahead by one commit (`968627a`), which merges with no conflicts.

## Overrides

This record overrides decisions 3, 4, 5 and 7 of the [system context grilling](2026-12-04-system-context-and-wiki.md), and the Wiki-sync part of its decision 12. Its other decisions stand, including the full Pohl ch. 4–6 structure (decision 6) and the skill wiring (decisions 8–11).

## Unchanged

- The Pohl terms in `GLOSSARY.md` (system vision, system boundary, grey zone and the rest) stay. They are Pohl's vocabulary, not the Wiki's.
- The "Wiki Link" field in the issue templates points at the group's Wiki and is not affected.

## Not checked

- Whether open issues mention the Wiki page in their prose. A search for `docs/wiki` matched #114–#117 and #139, most likely only through the "Wiki Link" template field. #139 should be checked when the tickets are written.
- Whether the group plans its own system context page. If it does, the two versions can drift apart. The line from decision 3 is the only guard.

# GitHub Issues are the requirements store, and links live in the issue body

Goals, requirements, scenarios and any item kinds the group adds stay GitHub Issues, and the requirements graph view is a client that reads and writes them through the GitHub API. We considered moving them to one markdown file each and opening the repo as an Obsidian vault, which would give the graph view for free, but rejected it to keep the issue templates, labels and baseline process the group already uses.

The requirements model (item kinds, subkinds, link kinds and their rules) is a file committed to the repo, not code, so the group can add kinds from the editor. The editor commits model changes straight to `main`.

Every trace link is stored once, as a `### <Link kind>` section in the body of the item it goes **from**, listing `#NN` references (or belief and finding IDs). We don't use GitHub sub-issues for links, though the group used them before: an issue has only one sub-issue parent across all link kinds, so a link kind stored that way couldn't later allow several targets, and two link kinds on one item kind couldn't both use it. The cost is losing GitHub's own sub-issue tree. The reverse side of a link ("refined by") isn't stored; the editor computes it.

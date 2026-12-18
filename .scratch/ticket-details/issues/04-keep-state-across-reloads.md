# 04: Served board keeps its state across reloads

**What to build:** On the served board, an open card stays open and the page keeps its scroll position while the board refreshes. Today a `<meta http-equiv="refresh">` tag reloads the page every 5 seconds, which closes every card and resets the scroll. A short inline script replaces it. Every 5 seconds it saves the open cards and the scroll position to `sessionStorage`, then reloads the page. The reloaded page restores them. A brief flash on reload is accepted. Fetching the page and swapping in only the changed parts was rejected, because it needs more code to remove the flash. Source: [grilling record 2026-12-18-ticket-details](../../../docs/grilling/2026-12-18-ticket-details.md), decision 5.

**Blocked by:** 01 (Expandable ticket cards with rendered details)

**Status:** ready-for-agent

- [ ] The served board has no meta refresh. An inline script reloads it every 5 seconds.
- [ ] Before each reload the script saves the open cards and the scroll position to `sessionStorage`. After the reload they are restored.
- [ ] The error page shown while a file is half-written still reloads until it settles.
- [ ] The static snapshot has no reload script.
- [ ] A browser without `sessionStorage` still gets the reload, without the saved state.
- [ ] `test-tickets-board.py` checks that only the served page carries the reload script.

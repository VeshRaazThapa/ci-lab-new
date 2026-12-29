---
date: 2026-12-29
status: accepted
bead: -
---
# The volunteer types the member and the tool for each loan

**Context** — A loan needs a member and a tool, and no feature says how lists of them get into the app.

**Decision** — There are no lists of members or tools. The volunteer types both names for each loan.
The user chose this over the recommended file on the desk computer.

**Rejected alternatives**
- A file the backend reads at start: the lists would survive a restart, but a volunteer must maintain
  the file, and it holds real names that must stay out of the public repository.
- Screens to add members and tools: more work in phase 1, and the lists are lost at each restart.

**Consequences** — Nothing to maintain, and a loan is the only entity. **A spelling mistake makes one
member look like two, so the limit of three tools can fail.** In the same way, a misspelled tool can
be lent twice. INV-1 and INV-2 therefore hold for names as typed, not for people and tools.

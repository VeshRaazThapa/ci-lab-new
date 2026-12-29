---
date: 2026-12-29
status: accepted
bead: -
---
# CI runs on GitHub Actions

**Context** — The code is in a public GitHub repository and needs automatic checks.

**Decision** — CI runs on GitHub Actions. The user chose this.

**Rejected alternatives**
- Another CI service, such as CircleCI: needs a second account and a connection to GitHub.

**Consequences** — No extra account, and standard machines are free for public repositories. The
workflows are tied to GitHub.

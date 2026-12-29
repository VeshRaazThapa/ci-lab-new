---
date: 2026-12-29
status: accepted
bead: tl-boc
---
# Backend PRs run the full backend suite

**Context** — The CI choice was to run only the tests related to the changed files. pytest cannot
do that without an extra package.

**Decision** — A PR that changes the backend runs every backend test. Frontend PRs still run only
related tests. The user chose this.

**Rejected alternatives**
- `pytest-testmon`: one more dependency and a CI cache to keep, for a suite that takes under a
  second today.

**Consequences** — Simpler backend CI that cannot miss a related test. Backend PR time grows with
the suite; look at this again when it gets slow.

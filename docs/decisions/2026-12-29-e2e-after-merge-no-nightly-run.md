---
date: 2026-12-29
status: superseded by 2026-12-29-nightly-run-of-every-suite.md
bead: -
---
# E2E tests run after a merge, only for changed parts, with no nightly run

**Context** — E2E tests use the whole app in a real browser and are slower than unit tests.

**Decision** — E2E tests run after a merge into `develop`, only for the parts that changed. There is
no nightly run; the user chose this over the recommended one. A release PR into `main` runs all
checks and every unit test for all parts, and does not wait for E2E.

**Rejected alternatives**
- E2E on every ready PR: every PR waits longer for its result.
- A nightly run of all E2E tests: more to set up and to watch.
- E2E required on the release PR: a slower release, and one unreliable test can delay it.

**Consequences** — PRs and releases stay fast. A problem shows only after the merge, and someone must
then repair `develop`. **No scheduled or automatic run covers all E2E tests**, so a problem in a part
that nobody changed can stay hidden. Before a release, a person checks the last E2E result by hand;
that result covers only the parts that changed.

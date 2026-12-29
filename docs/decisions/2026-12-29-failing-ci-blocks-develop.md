---
date: 2026-12-29
status: accepted
bead: tl-d2s
---
# Failing CI blocks a merge into develop

**Context** — Red pull requests got merged: failing checks were only shown. This replaces that
earlier choice. A required check from a workflow with `paths:` stays pending when the workflow does
not start, so the area workflows could not be required themselves.

**Decision** — `ci.yml` runs on every PR into `develop`, calls the workflows of the changed areas
and ends in `ci-ok`. A GitHub ruleset on `develop` requires `ci-ok` and a PR with no approvals. The
user chose: no bypass list, no up-to-date requirement, and `main` left as it is.

**Rejected alternatives**
- An admin bypass: the agents use the admin's GitHub account, so they could bypass too.
- Require the branch to be up to date: every merge would make the other open PRs update and rerun.
- Block release PRs into `main` too: not asked for.

**Consequences** — Nobody can push straight to `develop`; in an emergency an admin disables the
ruleset. Two PRs that pass alone can still break `develop` together, which shows after the merge. A
draft PR shows a failed `ci-ok` until it is ready. A red release PR into `main` can still be merged.
The ruleset is a repository setting, not a file in this repository. A PR runs its own copy of the
workflow files, so one that edits them can turn its own `ci-ok` green and merge with no approval:
"no bypass list" does not protect against that, only reading the diff does.

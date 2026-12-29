---
date: 2026-12-29
status: accepted
bead: tl-4t8
---
# Every test suite also runs at night on develop

**Context** — The earlier choice was no nightly run: a problem in a part that nobody changes could
stay hidden. The user has now asked for every suite to run each night. This replaces that record.

**Decision** — `nightly.yml` runs the backend, frontend and notifier workflows with the full suites
on `develop` at 02:17 Nepal time, also with no new commits. A failure is reported by GitHub's email
and by one issue assigned to the repository owner; later failures comment on the open issue. The
issue holds only the run link and the failed parts, because the repository is public. The user chose
all of this, and test suites only: no image build.

Still true from the earlier record: E2E tests run after a merge into `develop`, only for the parts
that changed, and a release PR into `main` does not wait for them. Once E2E tests exist, the nightly
run includes all of them.

**Rejected alternatives**
- Test `main` too: it gets every check at each release, and the shared workflows would need a branch
  input.
- Email only: no lasting record, and it depends on one account's notification settings.
- Build and health-check the backend image at night: it is built after every backend merge.
- Re-enable the schedule from the workflow itself: it needs `actions: write`, and GitHub does not
  document that this restarts the 60 days.

**Consequences** — A broken tool, runner or date-dependent test shows within a day. `main` is not
checked between releases. A night where a part only times out ends as cancelled, so GitHub may send
no failed-run email; the issue still reports it. The user chose to leave this. GitHub switches the schedule off after 60 days without repository activity;
someone must turn it on again. The `report` job is the only one that can write issues.

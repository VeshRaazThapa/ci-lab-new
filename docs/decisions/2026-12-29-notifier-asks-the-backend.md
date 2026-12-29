---
date: 2026-12-29
status: accepted
bead: -
---
# The notifier gets due loans from the backend over HTTP

**Context** — `notifier` is a separate Node script and must know which tools are due tomorrow.
The loans belong to the backend, and their storage will change when PostgreSQL arrives.

**Decision** — `notifier` calls the backend API for the loans due tomorrow and prints one
reminder for each. It never reads the stored loans itself. The user chose this.

**Rejected alternatives**
- `notifier` reads the stored loans directly: it would have to change with the storage.
- The backend writes a daily file: the list can be out of date, and the backend needs a daily job.

**Consequences** — Only the backend touches loan storage, so storage can change without a change
to `notifier`. The backend must be running when `notifier` runs.

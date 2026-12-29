---
date: 2026-12-29
status: accepted
bead: -
---
# The backend keeps loans in memory until PostgreSQL arrives

**Context** — Raw intent puts PostgreSQL later. The backend needs somewhere to keep loans until then.

**Decision** — Loans live only in the memory of the running backend. The user chose this over the
recommended SQLite file.

**Rejected alternatives**
- SQLite file: loans would survive a restart, but it is more work now than memory only.
- PostgreSQL from the start: every developer and test run would need a database server from day
  one, and raw intent says "later".

**Consequences** — This is the least work, and tests need no database. All loans are lost at each
restart, so **the app cannot replace the paper book yet**: the volunteers keep the book until
PostgreSQL arrives. The backend must run as one process, because two processes would each hold
different loans. PostgreSQL has no phase: the user decides on it later, outside the current plan.
Adds INV-4.

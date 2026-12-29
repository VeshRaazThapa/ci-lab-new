---
date: 2026-12-29
status: accepted
bead: -
---
# The lending rules are a text plus a JSON values file

**Context** — The backend (Python) and the frontend (TypeScript) must follow the same lending rules
and work out the same late fee. They cannot share code.

**Decision** — `contracts` holds a text that explains each rule and a JSON file that holds the
numbers. Both apps read the numbers from that file. Each app has its own fee code, and both test
suites check it against the example loans in `fixtures`. The user chose this.

**Rejected alternatives**
- Text only: a number could change in one app and not in the other until a test finds it.
- Full machine-readable rules: needs a small rule engine, too much to maintain for a few rules.

**Consequences** — A changed number reaches both apps. A changed fee *step* must be made twice, and
only the examples in `fixtures` catch a difference, so every fee rule needs an example there. A
change in `contracts` or `fixtures` affects both apps, so CI must test both. Adds INV-3.

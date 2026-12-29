---
date: 2026-12-29
status: accepted
bead: -
---
# The app accepts connections only from the computer it runs on

**Context** — The screens show members' names and loans, and accounts with passwords are out of scope.

**Decision** — The app listens only on the local address of the desk computer. The user chose this.

**Rejected alternatives**
- Local network: anyone on the library's network could see names and change loans.
- One shared desk code: close to a password, and needs limits on wrong guesses.

**Consequences** — No login to build, and no public endpoint. Anyone who can use the desk computer
can use the app. `notifier` must run on the same computer. **Access must be decided again before any
online hosting.** Adds INV-5.

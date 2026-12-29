---
status: done
---
# Raw intent: Tool library

**Sources:** SOW none; prototype none.

## Problem
A neighbourhood tool library keeps its loans in a paper book. Nobody knows which tools are out, and
late fees are worked out differently each time.

## Users
Members (borrow and return tools) and two volunteers (run the desk).

## Success
A volunteer sees in seconds who has a tool. A late fee is always the same for the same dates.

## Known constraints
- Stack, already chosen: Python 3.13 with FastAPI for the backend, React with Vite and TypeScript
  for the frontend, a small Node script (`notifier`) that prints due-date reminders. PostgreSQL later.
- One repository. Folders: `backend`, `frontend`, `notifier`, `contracts` (the lending rules both
  apps follow), `fixtures` (example loans both test suites read), `infra`, `docs`.
- Work goes into `develop`; a release goes from `develop` to `main`.
- Code is hosted on GitHub, in a public repository. No hosting for the app has been chosen.
- Out of scope: payments, accounts with passwords, a phone app.

Trial line.

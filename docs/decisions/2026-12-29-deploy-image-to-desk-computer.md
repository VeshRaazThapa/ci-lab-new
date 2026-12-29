---
date: 2026-12-29
status: accepted
bead: tl-c8g
---
# Releases reach the desk computer as a private image, fetched by hand

**Context** — The backend should be deployed from CI. There is no cloud account, the app accepts
connections only from its own computer, loans live in memory and the repository is public.

**Decision** — After a merge into `main`, CI publishes the backend image to a private package in
GitHub's container registry. Someone fetches it on the desk computer with one Docker command. Dev
exists only inside CI: after a merge into `develop` the image is built, started, health-checked and
thrown away. The user chose all of this. CI never creates the package: a person creates it as private
first, and CI refuses to publish if it is missing or can be pulled without login.

**Rejected alternatives**
- A cloud host or a rented server: no login, so anyone could lend or return tools. Needs an account
  and can cost money.
- A self-hosted runner on the desk computer: the repository is public, so a pull request from a fork
  could get code run on it.
- Fetching on a schedule or within minutes: an update deletes the loans, so a person picks the moment.
- A public image: computers would need no token, but GitHub does not let it become private again.
- A lasting dev copy on a computer: nothing to set up this way, and nothing to keep running.

**Consequences** — No hosting cost, and the app stays on the desk computer. A green run on `main`
means published, not running. CI can't see whether the desk computer is up to date or healthy. The
desk computer needs a token, which expires. There is no dev app to try. Going back to an earlier
version is by hand, with its commit SHA.

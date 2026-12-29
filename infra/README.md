# Running and updating the tool library

`compose.yaml` builds and runs the app from a checkout. `desk.yaml` runs the released backend on the
desk computer. Both accept connections only from the computer they run on.

After a merge into `main`, CI publishes the backend as a private image,
`ghcr.io/veshraazthapa/ci-lab-new/backend`, tagged `prod` and with the commit SHA. **Nothing on the
desk computer changes until someone runs the update command.** The frontend and the notifier are not
part of this.

## Update the desk computer

> **An update deletes all loans in memory.** Run it when the desk is closed, with the paper book up
> to date.

In a checkout of the repository, on `main`:

```sh
git switch main && git pull
docker compose -f infra/desk.yaml up -d --wait
```

It fetches the newest `prod` image and waits until the backend is healthy. Every release is a new
image, also one that changes only the frontend, so it restarts the backend. If it reports an unhealthy backend, the old one is already gone: go back to an earlier
version with its commit SHA, listed on the package page:

```sh
BACKEND_TAG=<commit sha> docker compose -f infra/desk.yaml up -d --wait
```

## A release that did not reach `prod`

`prod` moves only for the newest commit on `main`. If release B is merged while release A is still
running, and B then fails its checks, `prod` stays on the release before A. Fix B and release again,
or install A with the command above and A's commit SHA.

## Set up once: create the private package

Do this before the first release, on any computer with Docker. CI refuses to publish until it is
done, because a package that CI creates itself might be public, and a public package can't be made
private again.

1. Create a [classic token with `write:packages`](https://github.com/settings/tokens/new?scopes=write:packages&description=tool-library-bootstrap)
   that expires in 7 days. Use that link: ticking the box by hand also ticks `repo`.
2. Push a placeholder from an empty folder:

   When `docker login` asks for a password, paste the token.

   ```sh
   echo placeholder > note.txt
   printf 'FROM scratch\nCOPY note.txt /\n' > Dockerfile
   docker login ghcr.io --username VeshRaazThapa
   docker build --tag ghcr.io/veshraazthapa/ci-lab-new/backend:bootstrap .
   docker push ghcr.io/veshraazthapa/ci-lab-new/backend:bootstrap
   docker logout ghcr.io
   ```

3. [Delete the token](https://github.com/settings/tokens).
4. Open the new package from your profile's **Packages** tab and check that it says **Private**. If it
   says Public, stop and delete the package.
5. In **Package settings** → **Manage Actions access**, add the `ci-lab-new` repository with the role
   **Write**.

Keep the `bootstrap` tag: CI checks for it before each publish.

## Set up once: the desk computer

1. Install Docker Engine 28 or newer, with Compose. Older engines let other computers on the same network
   segment reach ports published to `127.0.0.1`. Check with `docker version` (the **Server**
   version). Then clone the `main` branch: the default branch, `develop`, has unreleased files.

   ```sh
   git clone --branch main https://github.com/VeshRaazThapa/ci-lab-new.git
   ```

2. Create a [classic token with only `read:packages`](https://github.com/settings/tokens/new?scopes=read:packages&description=tool-library-desk-computer).
   This is the narrowest token GitHub's registry accepts (it does not take fine-grained tokens), and
   it can read every package your account can read. Give it an expiry of one year and note the date.
3. Log in once and paste the token when asked for a password:

   ```sh
   docker login ghcr.io --username VeshRaazThapa
   ```

   Docker Desktop keeps it in the system keychain. Docker Engine on Linux writes it unencrypted to
   `~/.docker/config.json`, unless a credential helper is set up. Don't put it in a file in the
   repository.
4. If this computer already runs the app from `compose.yaml`, stop its backend, which holds port
   8000. **This deletes its loans in memory.** Keep only the frontend from that file:

   ```sh
   docker compose -f infra/compose.yaml stop backend
   docker compose -f infra/compose.yaml up -d --build frontend
   ```

5. Run the update command above.

When the token expires, updates fail at the fetch. The running backend keeps running. Create a new
token and log in again.

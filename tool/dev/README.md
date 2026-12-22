# Local Development Infrastructure — PocketBase (Practice Sync Phase 1)

This directory contains the local Compose configuration for testing Saranidhi's **Practice Sync** feature against a local [PocketBase](https://pocketbase.io/) instance. Run it with **Podman (preferred)** or Docker — the `docker-compose.yml` is the same for both.

## Prerequisites
- **Podman + `podman compose`** (preferred), or `podman-compose` (`pip install podman-compose`). Docker + Docker Compose works as a fallback.
- Flutter SDK 3.x+ (runs natively, not containerized).

## 1. Start PocketBase

From repository root:
```bash
cd tool/dev
podman compose up -d      # preferred
# or:  podman-compose up -d
# Docker fallback:  docker compose up -d
```

PocketBase will start on port `8090`:
- **API URL:** `http://localhost:8090`
- **Admin Dashboard:** `http://localhost:8090/_/`
- **Health Check:** `http://localhost:8090/api/health`

Data is persisted locally in `tool/dev/pb_data/` (this folder is `.gitignore`d).

## 2. Superuser & User Setup (PocketBase v0.40.6)

1. Either create a superuser from the CLI:
   ```bash
   /pb/pocketbase superuser upsert admin@saranidhi.local passphrase12345 --dir=/pb/pb_data
   ```
   (or via `podman exec -it saranidhi_pocketbase /usr/local/bin/pocketbase superuser upsert admin@saranidhi.local passphrase12345 --dir=/pb/pb_data`), or open the one-time installer URL printed in the container logs.
2. Open `http://localhost:8090/_/` in your browser and sign in.
3. Under the **Collections** view, verify that `sessions` and `journal` collections were automatically provisioned by `pb_migrations/1797947000_practice_sync_v040.js`.
4. In the `users` collection, create a test user (e.g. `practitioner@saranidhi.local` / `passphrase12345`).

## 3. Run Saranidhi against Local PocketBase

Flutter runs native on macOS / Chrome / iOS / Android. Point it at the local instance:

### Flutter Web / macOS Desktop
```bash
flutter run -d chrome --dart-define=POCKETBASE_URL=http://localhost:8090
```

### Android Emulator (Localhost mapping)
```bash
flutter run -d android --dart-define=POCKETBASE_URL=http://10.0.2.2:8090
```

Alternatively, enable **Practice Sync** in **Settings → Practice Sync**, tap **Sign In**, and enter `http://localhost:8090` in the Server URL field.

## 4. Stopping

```bash
cd tool/dev
podman compose down          # Docker fallback: docker compose down
```
To wipe local development data and start fresh:
```bash
cd tool/dev
podman compose down -v       # Docker fallback: docker compose down -v
rm -rf pb_data
```

> **Podman image note:** the compose file pins the fully-qualified image
> `ghcr.io/muchobien/pocketbase:0.40.6` (matching `deploy/pocketbase/Dockerfile`).
> Bump the Dockerfile, this compose file, and the private deploy together.


---

**Hosted backend?** For the Fly.io production/preview instance (one-time setup + redeploy steps), see
the full runbook: [`docs/deployment/pocketbase-hosting.md`](../../docs/deployment/pocketbase-hosting.md).
Local and hosted share the SAME migrations in `pb_migrations/`, so schema never drifts.

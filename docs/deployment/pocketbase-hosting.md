[← docs index](../README.md)

# PocketBase — Practice Sync backend runbook

> **Reviewed:** v1.13.0-web
>
> **What this backs.** The **PocketBase** instance behind **Practice Sync** (Sprint 47, v1.13.0):
> SQLite + auth + REST, reached through a swappable **`SyncTransport`** — so **the host is just a
> base-URL config value**. Everything you need is **in this repo** (no files in your home folder).
>
> **How to read this doc** — it is split by *how often you do it*:
> - **[Part A — Local dev](#part-a--local-dev-everyday)** — run PocketBase on your machine so a locally-run front-end syncs to it. **Everyday.**
> - **[Part B — Hosted, one-time setup](#part-b--hosted-backend-one-time-setup)** — stand up the Fly.io instance. **Once per environment.**
> - **[Part C — Hosted, repeated](#part-c--hosted-repeated-operations)** — redeploy, check health, view logs. **Every release / schema change.**
> - **[Part D — Reference](#part-d--reference)** — schema, rules, provider choice, ops, host-swap.
>
> **Files in the repo (single source of truth):**
> | Path | Purpose |
> |---|---|
> | `tool/dev/docker-compose.yml` | Local PocketBase (Part A) — run with **Podman** (preferred) or Docker |
> | `tool/dev/pb_migrations/*.js` | Collections + rules — used by **both** local and hosted |
> | `deploy/pocketbase/Dockerfile` | Hosted image (bakes the same migrations) |
> | `deploy/pocketbase/fly.toml` | Fly.io app config (name, region, volume, port) |
>
> **PocketBase version:** **v0.40.6** (pinned). **Version rule:** bump `deploy/pocketbase/Dockerfile`,
> `tool/dev/docker-compose.yml`, and the private deploy (`~/prod-home/saranidhi`) together.
>
> **Schema source of truth:** the migrations in `tool/dev/pb_migrations/`. Local and hosted run the
> *same* files, so they cannot drift.

---

## Part A — Local dev (everyday)

Goal: a PocketBase on `http://localhost:8090`, and a locally-run Saranidhi that syncs to it.

### A1. Start PocketBase (one command)

**Podman (preferred):**
```bash
cd tool/dev
podman compose up -d
```
> If `podman compose` isn't wired up on your machine, use the drop-in: `podman-compose up -d`
> (`pip install podman-compose` / `brew install podman-compose`). The `docker-compose.yml` is
> unchanged — Podman reads the same file.

**Docker (secondary / fallback):**
```bash
cd tool/dev
docker compose up -d
```

- API: `http://localhost:8090` · Admin: `http://localhost:8090/_/` · Health: `http://localhost:8090/api/health`
- Data persists in `tool/dev/pb_data/` (git-ignored). The `sessions`/`journal` collections + rules are
  auto-provisioned from `tool/dev/pb_migrations/` on first boot.

### A2. One-time local superuser + test user (PocketBase v0.40.6)
1. Create a local superuser from the CLI:
   ```bash
   podman exec -it saranidhi_pocketbase /usr/local/bin/pocketbase superuser upsert admin@saranidhi.local passphrase12345 --dir=/pb/pb_data
   ```
   (or open the one-time installer link printed in `podman logs saranidhi_pocketbase`).
2. Open `http://localhost:8090/_/` and sign in, then confirm `sessions` + `journal` exist under **Collections**.
3. In the `users` collection, add a test user (e.g. `practitioner@saranidhi.local` / `passphrase12345`).

### A3. Run the front-end against local PocketBase
```bash
# Web / macOS desktop
flutter run -d chrome --dart-define=POCKETBASE_URL=http://localhost:8090

# Android emulator (localhost maps to 10.0.2.2)
flutter run -d android --dart-define=POCKETBASE_URL=http://10.0.2.2:8090
```
Or leave the default and just type `http://localhost:8090` into **Settings → Practice Sync → Server URL**
at sign-in. Then enable sync, sign in with the A2 test user, and Sync Now hits your local instance.

### A4. Stop / reset
```bash
cd tool/dev
podman compose down            # stop   (Docker: docker compose down)
podman compose down -v && rm -rf pb_data   # wipe local data, start fresh
```

---

## Part B — Hosted backend (one-time setup)

Do this **once** to create the Fly.io instance. Owner's chosen host is **Fly.io** (see [§D3](#d3-provider-choice) for why / alternatives).

### B1. Install + log in (once per machine)
```bash
brew install flyctl            # or: curl -L https://fly.io/install.sh | sh
fly auth login                 # GitHub-linked account
```

### B2. Create the app + persistent volume (once per environment)
The app config already exists at `deploy/pocketbase/fly.toml` (`app = "saranidhi-pb"`, region `sin`).
Create the app record and the volume that holds the SQLite file:
```bash
# from the repo root
fly apps create saranidhi-pb                       # skip if it already exists
fly volumes create pb_data --size 1 --region sin   # must match primary_region in fly.toml
```

### B3. First deploy
```bash
# from the repo root — context MUST be repo root so the image can COPY tool/dev/pb_migrations
fly deploy --config deploy/pocketbase/fly.toml --dockerfile deploy/pocketbase/Dockerfile .
```

### B4. Create the hosted admin + test users (once)
```bash
fly open /_/                   # opens the PocketBase Admin UI
```
- Create the **superuser** (private ops account — never commit it).
- In `users`, create the test accounts for smoke (e.g. `usera@…`, `userb@…`). Creds stay out-of-band.
- Base URL is `https://saranidhi-pb.fly.dev` (already wired into the app build via
  `scripts/vercel_build.sh` `--dart-define POCKETBASE_URL=…`).

---

## Part C — Hosted (repeated operations)

### C1. Redeploy (after any schema/migration or PocketBase-version change)
```bash
# from the repo root — same canonical command as B3
fly deploy --config deploy/pocketbase/fly.toml --dockerfile deploy/pocketbase/Dockerfile .
```
> **Build context.** The context is the repo root (so the Dockerfile can `COPY tool/dev/pb_migrations`),
> but the repo-root `.dockerignore` whitelists ONLY the migrations, so the upload stays tiny (~KB) even
> though your working dir may hold a 1.4 GB Flutter `build/` + `.dart_tool/`. If you ever see a Fly
> "Build context is N GB" warning, check that `.dockerignore` still excludes `build/`/`.dart_tool/`.
> The final image is ~32 MB regardless (only PocketBase + migrations are `COPY`-ed).
>
> New migration files in `tool/dev/pb_migrations/` are baked into the image and applied on boot.
> Migrations run **once per filename** — to change already-applied schema, ADD a new migration file
> (do not edit an applied one). Example: `1710000001_relax_required_data_fields.js`.

### C2. Health / status / logs
```bash
curl https://saranidhi-pb.fly.dev/api/health     # {"code":200,...}
fly status                                        # machine running/stopped/crashed
fly logs                                          # boot + migration errors
```

### C3. Common gotchas
- **`Error: the config for your app is missing an app name`** — you ran `fly deploy` without pointing
  at the config. Use the full canonical command in C1 (or `cd` to the folder holding a `fly.toml` that
  has `app = "..."`). Our `deploy/pocketbase/fly.toml` has the app name.
- **`COPY tool/dev/pb_migrations` fails / migrations missing** — the build context wasn't the repo
  root. The trailing `.` in the canonical command sets context = repo root. Always deploy from there.
- **Schema edit didn't take** — you edited an already-applied migration. Add a NEW numbered migration
  instead, then redeploy (C1).

### C4. Upgrade to v0.40 (owner runbook — Fly.io)

> **Owner-only.** Every `fly` command below is run by the owner. Deploying while users are offline
> is safe: Practice Sync is opt-in, offline-first, and push is idempotent. **The Vercel app needs
> no redeploy** (it already ships `pocketbase` Dart SDK `0.25.3`, which targets v0.23+ servers).

PocketBase v0.40 automatically upgrades an existing v0.22 `pb_data/data.db` on first boot. The
new migration `tool/dev/pb_migrations/1797947000_practice_sync_v040.js` is idempotent: when
`sessions` and `journal` already exist, it leaves them untouched.

#### Step 1 — Take and verify backups (mandatory before deploy)
```bash
# Ensure the machine is awake (auto_stop_machines may have stopped it).
curl -fsS https://saranidhi-pb.fly.dev/api/health

# 1a. Primary backup: PocketBase's own consistent SQLite backup (WAL-safe).
#     Admin UI: open https://saranidhi-pb.fly.dev/_/ -> Settings -> Backups ->
#     "Initialize new backup" -> download the generated .zip to
#     ~/saranidhi-pb-backups/pre-v040/ (outside the repo; never commit user data).
#
#     Or via REST with a superuser token (v0.22 admin auth):
mkdir -p ~/saranidhi-pb-backups/pre-v040
#     POST /api/backups                (Authorization: <superuser token>)
#     GET  /api/backups/{backupKey}    (save zip to ~/saranidhi-pb-backups/pre-v040/)

# 1b. Second copy: Fly volume snapshot (for fast restore-based rollback in Step 5).
#     flyctl takes a VOLUME ID, not the volume name "pb_data".
fly volumes list --app saranidhi-pb                # record the pb_data <volume-id>
fly volumes snapshots create <volume-id>           # returns when scheduled, not complete
fly volumes snapshots list <volume-id>             # repeat until the new snapshot is complete; record <snapshot-id>
```
Verify the downloaded backup zip opens cleanly with SQLite:
```bash
mkdir -p ~/saranidhi-pb-backups/pre-v040/extracted
unzip ~/saranidhi-pb-backups/pre-v040/<backup>.zip -d ~/saranidhi-pb-backups/pre-v040/extracted
sqlite3 ~/saranidhi-pb-backups/pre-v040/extracted/data.db "PRAGMA integrity_check; SELECT name FROM _collections ORDER BY name;"
```
Expect `ok` and the collection names (`users`, `sessions`, `journal`). Keep both the backup zip
filename and the Fly snapshot ID for `RESUME.md`.

#### Step 2 — Optional local rehearsal on your unzipped backup (outside the repo)
```bash
# Rehearse on the whole unzipped pb_data folder (not a lone data.db).
mkdir -p ~/saranidhi-pb-backups/rehearsal-dir
cp -R ~/saranidhi-pb-backups/pre-v040/extracted/. ~/saranidhi-pb-backups/rehearsal-dir/
# Start your local v0.40.6 binary with the new migration against the copy:
/path/to/pocketbase-0.40.6 serve --http=127.0.0.1:18099 \
  --dir=$HOME/saranidhi-pb-backups/rehearsal-dir \
  --migrationsDir=$(pwd)/tool/dev/pb_migrations
```
Verify `/api/health` returns 200, sign in at `/_/`, and confirm `sessions` and `journal` record
counts match before stopping the process (`Ctrl+C`). Delete `rehearsal-dir` when done.

#### Step 3 — Deploy the v0.40.6 image to Fly
```bash
# From the repo root on merged main (after this PR is merged):
fly deploy --config deploy/pocketbase/fly.toml --dockerfile deploy/pocketbase/Dockerfile .
```
Because `auto_stop_machines = "stop"`, the first request after deploy cold-starts the machine and
runs the automatic v0.22 → v0.40 DB upgrade plus the idempotent migration.

#### Step 4 — Verify health and one real sync round trip
```bash
# Wait for health 200 before testing sync (first request triggers the upgrade).
curl -fsS https://saranidhi-pb.fly.dev/api/health
fly logs --app saranidhi-pb --no-tail | tail -n 40
```
Then open the live Saranidhi app: sign in (or confirm existing session), log or edit one journal
entry, tap **Sync now**, verify the entry arrives on a second device or after clearing site data
and syncing again.

*Optional cleanup (owner's call):* the old v0.22 migration filenames remain harmlessly in the
`_migrations` history table. To sync the history table with the single v0.40 file on disk:
```bash
fly ssh console --app saranidhi-pb -C "/pb/pocketbase migrate history-sync --dir=/pb/pb_data --migrationsDir=/pb/pb_migrations"
```

#### Step 5 — Rollback (restore-based; mandatory if anything fails)
> **Critical:** a database opened by PocketBase v0.40 **cannot** be reopened by v0.22. Rolling
> back the image alone is NOT enough — you must restore the Step 1b snapshot volume **and**
> redeploy the previous v0.22.21 commit (`ff7fb92`).

```bash
# 1. From the repo root, check out the last v0.22.21 commit in a worktree under ~/saranidhi-pb-backups/.
git worktree add ~/saranidhi-pb-backups/saranidhi-pb-v022 ff7fb92

# 2. Record the current (upgraded v0.40) volume ID, then stop/detach it by scaling to 0.
fly volumes list --app saranidhi-pb
fly scale count 0 --app saranidhi-pb

# 3. Create a NEW pb_data volume from the Step 1b snapshot ID.
fly volumes create pb_data --snapshot-id <snapshot-id> --region sin --app saranidhi-pb

# 4. Destroy the old upgraded v0.40 pb_data volume so only the restored snapshot volume exists.
#    (Verify the ID carefully — do NOT destroy the newly created restored volume.)
fly volumes destroy <old-v040-volume-id> --app saranidhi-pb
#    Note: a destroyed volume can still be restored from its snapshots (https://fly.io/docs/volumes/snapshots/).

# 5. Deploy the v0.22.21 image from the pre-upgrade worktree onto the restored volume.
cd ~/saranidhi-pb-backups/saranidhi-pb-v022
fly deploy --config deploy/pocketbase/fly.toml --dockerfile deploy/pocketbase/Dockerfile .

# 6. Check machine status (scale back to 1 if no machine is running), confirm health 200, and remove the worktree.
fly status --app saranidhi-pb
#    If no machine is running:
fly scale count 1 --app saranidhi-pb
curl -fsS https://saranidhi-pb.fly.dev/api/health
cd -
git worktree remove ~/saranidhi-pb-backups/saranidhi-pb-v022
```

*Fallback (if restoring from the Step 1a zip instead of the Fly snapshot):* with the v0.22.21
image running (on a fresh/clean `pb_data` volume), open `https://saranidhi-pb.fly.dev/_/` →
**Settings → Backups** → upload the Step 1a `.zip` → **Restore**, then confirm
`curl -fsS https://saranidhi-pb.fly.dev/api/health` returns 200.

---

## Part D — Reference

### D1. Collections & fields (provisioned by the migrations)
- **`sessions`** (Base): `uuid`*, `ownerId`*, `timestamp`, `totalDurationMs`, `nostril`,
  `inhaleLengthMs`, `holdAfterInhaleMs`, `exhaleLengthMs`, `holdAfterExhaleMs`, `completedCycles`,
  `mood`, `consciousnessRating`, `notes`.
- **`journal`** (Base): `uuid`*, `ownerId`*, `timestamp`, `expectedFlow`, `actualFlow`, `nostril`,
  `isAligned`, `inhaleDurationMs`, `holdDurationMs`, `exhaleDurationMs`, `activeYama`, `activeBird`,
  `activeBirdState`, `activeElement`, `notes`, `isPinned`, `wasForcedShift`.

> \* **Only `uuid` + `ownerId` are `required`** (identity fields, `min:1`). **All other fields are
> `required: false`** — this is deliberate: PocketBase's `required` validator rejects a type's ZERO
> VALUE (`bool false`, `number 0`, empty text) with `validation_required`, which would block valid
> rows like a misaligned journal entry (`isAligned:false`) or `holdAfterExhaleMs:0`. The app always
> sends every field, so DB-level `required` adds no safety and only breaks on falsy data.
> **Rule of thumb: never mark a `bool` required; mark a `number` required only if `0` is truly invalid.**
> (Fixed in `1710000001_relax_required_data_fields.js` after the v1.13.0 smoke caught it;
> consolidated into `1797947000_practice_sync_v040.js` in `pocketbase-v040-upgrade`.)

> **Unique index is PER OWNER, not global.** `uuid` is indexed as a **composite unique `(ownerId, uuid)`**
> on both collections — NOT `UNIQUE (uuid)` alone. A per-tenant natural key must be scoped to the owner;
> a global-unique `uuid` breaks when two owners legitimately hold the same uuid (e.g. the same physical
> row synced under two accounts) with `uuid: validation_not_unique`. This matches the engine's
> `ownerId+uuid` upsert logic. (Fixed in `1710000002_uuid_unique_per_owner.js` after the v1.13.0 S5 smoke;
> consolidated into `1797947000_practice_sync_v040.js` in `pocketbase-v040-upgrade`.)

### D2. Owner-scoped access rules (server-side owner-guard)
On **both** collections:

| Rule | Value |
|---|---|
| List / View / Create / Update | `@request.auth.id != "" && ownerId = @request.auth.id` |
| Delete | `null` / locked (append-only) |

The **Create** rule binds each row's `ownerId` to the authenticated user's id → a user can't write
under a foreign `ownerId`; List/View/Update scope every row to the caller. So `ownerId` (the app's
Practice ID, bound to the PocketBase user id on sign-in) is both the cross-device grouping key AND the
server-enforced isolation boundary. No separate relation field needed.

### D3. Provider choice
For one PocketBase binary + one SQLite file on a persistent disk, 1–6 users, on-demand sync:

| | **Fly.io** (chosen) | **Railway** | **Render** |
|---|---|---|---|
| Persistent disk | ✅ Volumes | ✅ Volumes | ⚠️ paid only |
| Cheap floor | ~$2–3/mo | ~$5/mo Hobby | free can't persist → ~$7/mo paid |
| Idle | scale-to-zero (~1–2s cold) | stays warm | free sleeps; paid always-on |
| Verdict | cheapest + scale-to-zero | smoothest DX, warm | free tier is a data-loss trap |

Because the host is a config URL, switching is low-stakes (see D5).

### D4. Ops
- **Backups:** SQLite lives on the `pb_data` volume — `fly volumes snapshots list`, or `fly ssh console`
  + copy `pb_data`. Low urgency at 1–6 users.
- **Upgrade PocketBase:** bump `PB_VERSION` and `PB_SHA256` in `deploy/pocketbase/Dockerfile`,
  the image tag in `tool/dev/docker-compose.yml`, and the private deploy together, then follow C1
  (or C4 for major/minor upgrades like v0.22 → v0.40).
- **Cost control:** `auto_stop_machines` idles to zero; first request cold-starts ~1–2s.
- **Security-review:** the hosted instance (network path, auth token, owner-scoped rules, egress) is
  covered in the Sprint 47 security-review redo.

### D5. Host swap (Fly → Railway/other)
1. Copy the `pb_data` SQLite file to the new host's volume.
2. Deploy the same `deploy/pocketbase/Dockerfile` there (Railway: Deploy-from-Dockerfile + a volume at
   `/pb/pb_data`, port 8080).
3. Change `POCKETBASE_URL` (in `scripts/vercel_build.sh` / the app config). The app is otherwise
   unaffected — it only knows the URL.

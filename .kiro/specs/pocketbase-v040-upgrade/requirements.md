<!--
  Canonical path: ~/dev-home/personal/saranidhi/.kiro/specs/pocketbase-v040-upgrade/requirements.md
  Saranidhi Kiro Spec — REQUIREMENTS (EARS acceptance criteria = Definition of Done).
  Authored by the Operator 2026-12-22; merged to main via /plan-done (merge-first) BEFORE /spec-run.
  Last verified: 2026-12-22 (main at 6cfaf15).
-->
# PocketBase v0.22 → v0.40 Upgrade (Practice Sync backend) — Requirements

| Property | Value |
| :--- | :--- |
| **Spec ID** | `pocketbase-v040-upgrade` |
| **Feature** | Move Saranidhi's Practice Sync backend from PocketBase v0.22.21 to v0.40.6: rewrite the migrations for the v0.23+ API, pin the version everywhere, and give the owner a tested upgrade and rollback runbook for the live Fly instance |
| **Backlog** | `TSK-pbupgrade-01` (prerequisite of `TSK-private-01`, MyHome MH-012 B) |
| **Status** | 🟡 Proposed (Operator-authored; executed by the Executor) |
| **CONF** | `n/a` (non-doctrinal) |
| **Enables** | `TSK-private-01`: the private iMac PocketBase on the shared `~/prod-home/_shared/bin/pocketbase` (v0.40.6) |
| **Executor** | `/spec-run pocketbase-v040-upgrade` |
| **Work class** | **Spec tier**: sync and security boundary, schema migrations, live production backend (`collaboration-guardrails.md` §3) |

---

## 1. Introduction
Owner decision 2026-12-22: upgrade Saranidhi to PocketBase v0.40 before the private deploy, so that the
private instance can use the shared v0.40.6 binary and Fly and private run the same version. PocketBase
v0.23 removed the `Dao` API and renamed collection `schema` to `fields`; Saranidhi's three migrations use
the old API. PocketBase upgrades an existing `pb_data/data.db` automatically on first start of the new
executable, but migrations and hooks must be rewritten by hand (PocketBase v0.23 upgrade guide,
pocketbase.io/v023upgrade/jsvm, read 2026-12-22). The upgrade also removes a client/server mismatch: the
app already ships Dart SDK `pocketbase 0.25.3`, and the Dart SDK changelog states that 0.19.0 and later
"work only with PocketBase v0.23.0+", while Fly runs v0.22.21.

## 0. Preconditions (enforced by tasks.md T0)
- **P1 — Surface:** Executor on the owner's Mac; `flutter 3.47.5`; `just env-doctor` green.
- **P2 — Branch:** `sprint/pocketbase-v040-upgrade` off up-to-date `main`; clean tree.
- **P3 — Merge-first:** this Spec is on `main`.
- **P4 — Baseline green:** `just validate-local` green except the 4 known CloudKit macOS failures.
- **P5 — Release freeze:** off (`RESUME.md`). If a freeze starts mid-build, STOP and hold the PR.
- **P6 — No production access by the Executor:** the Executor never runs `fly`, never reads the Fly volume, and never handles real user data. Everything below is tested against fresh and seeded local instances. The owner runs every `fly` command from the runbook (R5).

## 2. Current-state facts (verified 2026-12-22 on `main` at 6cfaf15)
- `deploy/pocketbase/Dockerfile`: `alpine:3.20`, `ARG PB_VERSION=0.22.21`, downloads the zip without a checksum, copies `tool/dev/pb_migrations` to `/pb/pb_migrations`, runs `serve --http=0.0.0.0:8080 --dir=/pb/pb_data --migrationsDir=/pb/pb_migrations`. No `pb_hooks`.
- `deploy/pocketbase/fly.toml`: app `saranidhi-pb`, region `sin`, volume `pb_data` at `/pb/pb_data`, `auto_stop_machines = "stop"`, `min_machines_running = 0`. Live health 200 (`{"canBackup":true}`).
- `tool/dev/docker-compose.yml`: image `ghcr.io/muchobien/pocketbase:latest` (floating).
- Migrations (v0.22 API, `migrate((db) => { const dao = new Dao(db) ... })`):
  - `1710000000_init_practice_sync.js` — collections `sessions` and `journal` (type `base`), rules `@request.auth.id != "" && ownerId = @request.auth.id` for list/view/create/update, `deleteRule: null`; text, number and bool fields; unique index on `(ownerId, uuid)` per collection.
  - `1710000001_relax_required_data_fields.js` — data fields `required: false`; identity fields (`uuid`, `ownerId`) stay required with min 1.
  - `1710000002_uuid_unique_per_owner.js` — drops any `uuid`-only unique index, keeps `(ownerId, uuid)`.
- Client: `pocketbase` Dart SDK 0.25.3 (`pubspec.lock`). `lib/features/cloud_backup/data/pocketbase_sync_transport.dart` uses `collection('users').authWithPassword`, `authStore.record`, `getFullList(filter: "ownerId = '<id>'")`, `create`, `update`. No batch, OTP or realtime calls.
- Accounts: the app never creates users; the `users` auth collection is managed in the admin UI.
- **Must stay UNCHANGED:** every file under `lib/` except `pocketbase_sync_transport.dart` (and that one only if a v0.40 behaviour forces it); the collection names, field names, field types, required flags, rules and the `(ownerId, uuid)` unique indexes; the default `POCKETBASE_URL`; `scripts/vercel_build.sh`; the Flutter pin; the app's offline-first behaviour with sync OFF.

## 3. Requirements (EARS)

### R1 — Version pinned everywhere
- **R1.1** `deploy/pocketbase/Dockerfile` SHALL use `PB_VERSION=0.40.6` and verify the downloaded zip against a pinned `PB_SHA256` (published checksum for `pocketbase_0.40.6_linux_amd64.zip`, as Arivagam Lab's backend Dockerfile does); a checksum mismatch SHALL fail the build.
- **R1.2** `tool/dev/docker-compose.yml` SHALL pin an image tag that runs PocketBase v0.40.6 (no `latest`), or switch to the official binary the same way the Dockerfile does.
- **R1.3** The hosting doc SHALL state the version once, with the rule "bump the Dockerfile, the compose file and the private deploy together".

### R2 — Migrations rewritten for v0.40
- **R2.1** The three v0.22 migration files SHALL be replaced by one v0.40-API migration (`migrate((app) => { ... })`) that creates `sessions` and `journal` with exactly the fields, types, required flags, min lengths, rules and indexes in §2.
- **R2.2** WHEN the migration runs on an instance where `sessions` and `journal` already exist (the upgraded Fly database), THEN it SHALL change nothing (idempotent): it checks for each collection and skips it if present. It SHALL NOT drop, rename or recreate a collection, field or index that holds data.
- **R2.3** WHEN it runs on a fresh instance, THEN both collections SHALL exist with the §2 schema, and the default `users` auth collection SHALL be present.
- **R2.4** The migration's down function SHALL delete only collections it created on a fresh instance, and be documented as never to be run on Fly.
- **R2.5** API rules SHALL use v0.23+ syntax (`@request.body.*` where request data is referenced; `@request.auth.id` is unchanged).

### R3 — Client compatibility
- **R3.1** The app's sync round trip (sign in, pull, union-merge, push create, push update) SHALL work against a fresh v0.40.6 instance started from the new migration, shown by the V2 run (§4b) and by `pocketbase_sync_transport_test.dart` staying green.
- **R3.2** `getFullList` SHALL return every record when an owner has more than 1,000 records in a collection (seed 1,200 in the V3 run). Record the count returned.
- **R3.3** IF a v0.40 behaviour requires a transport change, THEN only `pocketbase_sync_transport.dart` and its test SHALL change, and the PR SHALL name the behaviour.

### R4 — Upgrade rehearsal on an upgraded v0.22 database (no real data)
- **R4.1** The Executor SHALL build a v0.22.21 instance locally with the old migrations, seed it with synthetic data (one user, at least 50 sessions and 50 journal rows, including `false`, `0` and empty values), stop it, then start v0.40.6 with the new migration on the same `pb_data`.
- **R4.2** The rehearsal SHALL show: same record counts per collection before and after; the same `(ownerId, uuid)` set; rules unchanged; the user can still sign in; a sync pull returns the seeded rows. Record the numbers.

### R5 — Owner runbook for Fly (the Executor writes it; only the owner runs it)
- **R5.1** `docs/deployment/pocketbase-hosting.md` SHALL gain an "Upgrade to v0.40" section with numbered owner steps: (1) download a backup of the Fly `pb_data` and verify it opens; (2) optionally rehearse the upgrade locally on that copy, kept outside the repo; (3) `fly deploy` the new image; (4) health check and one real sync round trip; (5) rollback.
- **R5.2** Rollback SHALL state that a database opened by v0.40 is not reopened by v0.22: rollback means redeploying the v0.22.21 image (the previous commit) AND restoring the step-1 backup to the volume. The exact owner commands SHALL be given.
- **R5.3** The runbook SHALL note that deploying while users are offline is safe (sync is opt-in, offline-first, idempotent push), and that the Vercel app needs no redeploy.

### R6 — Close-out in this PR
- **R6.1** `CHANGELOG.md` `[Unreleased]`, a `SPRINT_TRACKER.md` row (✅ Done, this PR), the `BACKLOG.md` `TSK-pbupgrade-01` row closed, `RESUME.md` updated (the Fly upgrade itself is pending until the owner runs R5).

### RT — Tamil
- **RT.1** `n/a`: no user-facing string changes. `git diff --stat origin/main -- lib/l10n` is empty.

### RC — CONF
- **RC.1** `n/a`. Engine firewall: zero files under `lib/features/astro_engine/`.

### RQ — Gates / no regression
- **RQ.1** `just validate-local` green except the 4 CloudKit failures; coverage at least 19%; integration gate green; Docs Check green.
- **RQ.2** The changed-file list SHALL be limited to `design.md` §2.
- **RQ.3** The §2 "unchanged" schema is pinned by V1: a script compares the fresh v0.40 collection export with the v0.22 schema field by field and prints no difference other than documented v0.40 system additions.

## 4. Out of scope
- The private iMac deploy (`TSK-private-01`, next Spec).
- A production guard hook (part of `TSK-private-01`).
- Running `fly` or touching the live Fly volume (owner only, via R5).
- MFA, OTP, OAuth, batch API, realtime, or any new sync feature.
- Changing the filter string building in the transport (flagged separately below).

## 4b. Human Verification Plan
- **V1 — Schema parity:** fresh v0.40.6 from the new migration; the comparison script output (RQ.3).
- **V2 — App round trip:** `just start-local` with `POCKETBASE_URL` pointing at the local v0.40.6; sign in, log one journal entry, sync, clear site data, sign in again, sync, entry is back.
- **V3 — Large list:** 1,200 seeded records for one owner; pull returns 1,200.
- **V4 — Rehearsal:** the R4 numbers table.
- **V5 — Owner, after merge:** run the R5 runbook against Fly; record health, one sync round trip and the backup file name in `RESUME.md` (via the next batched tidy).
- **VQ:** gates as RQ.1.

## 4c. Evidence summary
- **Accepting:** v0.40.6 everywhere, an idempotent v0.40 migration, a client proven against v0.40, and an owner runbook with a real rollback.
- **Could affect:** live sync for anyone who opted in (only after the owner deploys), local dev, CI-free tooling.
- **Why believe it:** V1 to V4 outputs with the commit they ran on; the transport tests.
- **Unresolved:** behaviour on the real Fly data is shown only when the owner runs R5 (optionally rehearsed on a private copy first).

## Flagged, not folded
- `pocketbase_sync_transport.dart` builds filters by string interpolation (`"ownerId = '$ownerId'"`). The value is a local UUID, so the risk is low, but `pb.filter()` is the safe form. Separate backlog row.
- Fly currently pairs Dart SDK 0.25.3 with server v0.22.21, outside the SDK's stated support. Any sync oddity seen before the upgrade may come from this; the upgrade removes it.

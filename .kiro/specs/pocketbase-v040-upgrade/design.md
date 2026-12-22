<!--
  Canonical path: ~/dev-home/personal/saranidhi/.kiro/specs/pocketbase-v040-upgrade/design.md
  Last verified: 2026-12-22 (main at 6cfaf15).
-->
# PocketBase v0.22 → v0.40 Upgrade — Design

| Property | Value |
| :--- | :--- |
| **Spec ID** | `pocketbase-v040-upgrade` |
| **CONF** | `n/a` |
| **Surface** | Executor — local PocketBase instances only; the owner runs Fly |

---

## 1. Approach
Follow PocketBase's own upgrade path: keep the data, rewrite the code. One new migration written in the
v0.40 JSVM API replaces the three v0.22 files. It is idempotent, so the same file is safe on a fresh
instance (creates everything) and on the upgraded Fly database (finds the collections and does nothing).
PocketBase records applied migrations by file name, so on Fly the new file name runs once and is a no-op;
the old names stay in the history table harmlessly (`migrate history-sync` is optional and owner-run).

Reference for the v0.40 API: PocketBase JSVM docs and the v0.23 upgrade guide; Arivagam Lab's backend
(`~/dev-home/personal/arivagam-lab/backend`) already runs v0.40.6 with a checksum-pinned Dockerfile.

## 2. Files in scope (complete list)
| File | Change |
| :--- | :--- |
| `deploy/pocketbase/Dockerfile` | `PB_VERSION=0.40.6`, `PB_SHA256` check, same `serve` flags |
| `tool/dev/docker-compose.yml` | pinned v0.40.6 image (or official binary) |
| `tool/dev/pb_migrations/1710000000_init_practice_sync.js`, `1710000001_relax_required_data_fields.js`, `1710000002_uuid_unique_per_owner.js` | deleted |
| `tool/dev/pb_migrations/<new timestamp>_practice_sync_v040.js` | new, v0.40 API, idempotent |
| `tool/dev/README.md` | local dev steps for v0.40 (superuser is created with `pocketbase superuser upsert` or the installer link) |
| `tool/dev/pb_schema_check.py` (new, stdlib) | V1 comparison: reads the collections JSON from a running instance and the expected schema, prints differences |
| `docs/deployment/pocketbase-hosting.md` | version rule (R1.3) and the "Upgrade to v0.40" owner runbook (R5) |
| `lib/features/cloud_backup/data/pocketbase_sync_transport.dart`, `test/features/cloud_backup/pocketbase_sync_transport_test.dart` | only if R3.3 applies |
| `CHANGELOG.md`, `SPRINT_TRACKER.md`, `BACKLOG.md`, `RESUME.md` | close-out (R6) |

## 3. The migration (shape, not final code)
```js
migrate((app) => {
  ensure(app, "sessions", [/* fields from §2 of requirements */], ["CREATE UNIQUE INDEX idx_sessions_owner_uuid ON sessions (ownerId, uuid)"]);
  ensure(app, "journal",  [/* ... */], ["CREATE UNIQUE INDEX idx_journal_owner_uuid ON journal (ownerId, uuid)"]);
}, (app) => { /* delete only if created by this migration on a fresh instance */ });
```
`ensure` uses `app.findCollectionByNameOrId(name)` in a try/catch; when missing it builds
`new Collection({ type: "base", name, listRule, viewRule, createRule, updateRule, deleteRule: null,
fields: [...], indexes: [...] })` and `app.save(collection)`. Field definitions copy the v0.22 values,
translated to v0.40 field types (`text` with `min`, `number`, `bool`), with `required` exactly as in
`1710000001` (identity required, data not required).

## 4. Rehearsal (R4) without real data
Two local binaries in `$TMPDIR` or a scratch folder (never in the repo): v0.22.21 and v0.40.6, both
checksum-verified. Run v0.22.21 with the OLD migrations from `git show origin/main:tool/dev/pb_migrations/...`,
create a test user, seed synthetic rows through the REST API, record counts and the `(ownerId, uuid)` set,
stop, then run v0.40.6 with the NEW migration on the same `--dir`, and compare. Use absolute `--dir` and
`--migrationsDir`. Stop servers by exact PID. Test emails use the `.invalid` TLD.

## 5. Risks
- **Field-type translation mistakes** (for example a `number` with `noDecimal`, or `text` `min`): V1 catches them; on doubt, STOP and report the field.
- **Default `users` collection differences** between a v0.22-created and a v0.40-created instance: the rehearsal shows sign-in still works on the upgraded one.
- **Rollback is restore-based** (a v0.40-opened database is not v0.22-compatible): the runbook makes the backup step 1 and mandatory.
- **Fly auto-stop:** the first request after deploy cold-starts the machine and runs the upgrade; the runbook says to wait for health 200 before testing sync.

## 6. Open questions
- **OQ-1** Run `migrate history-sync` on Fly after the upgrade to clean the old file names? Lean: optional, owner's call, listed in the runbook as an optional step.

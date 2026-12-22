<!--
  Canonical path: ~/dev-home/personal/saranidhi/.kiro/specs/pocketbase-v040-upgrade/tasks.md
  Last verified: 2026-12-22 (main at 6cfaf15).
-->
# PocketBase v0.22 → v0.40 Upgrade — Tasks (`/spec-run` build plan)

## Execution header
- **Kickoff:** `/spec-run pocketbase-v040-upgrade`
- **Surface:** Executor on the owner's Mac; local PocketBase instances only (never Fly)
- **Branch to create:** `sprint/pocketbase-v040-upgrade` (off up-to-date `main`)
- **EARS target (DoD):** `requirements.md` §3 R1–R6 and RT / RC / RQ; verify against §4b V1–V4, VQ
- **Merge-first:** this Spec must be on `main` before kickoff

> Never run `fly`, never touch real user data, never merge or tag. Scope is `design.md` §2; flag anything else.

- [ ] **T0 — Preflight (STOP on any ❌)**
  - P1–P6 hold. Download v0.22.21 and v0.40.6 darwin binaries to a scratch folder outside the repo and verify their published SHA-256 checksums. Record both checksums.

- [ ] **T1 — Regression capture first (RQ.3)**
  - Start v0.22.21 fresh with the CURRENT migrations; export the collections JSON (superuser auth); save it as the expected schema input for `tool/dev/pb_schema_check.py`. Write the script (stdlib only).

- [ ] **T2 — New migration (R2)**
  - Write `<timestamp>_practice_sync_v040.js` per `design.md` §3; delete the three v0.22 files. Run V1 on a fresh v0.40.6: no differences except documented v0.40 system additions. Run the migration twice on the same instance to show idempotence (no change, no error).

- [ ] **T3 — Pin the version (R1)**
  - Dockerfile `PB_VERSION=0.40.6` + `PB_SHA256` check (test: a wrong checksum fails `docker build`/`podman build`); compose file pinned; hosting doc version rule.

- [ ] **T4 — Client round trip and large list (R3)**
  - V2 against a local v0.40.6; V3 with 1,200 seeded records. Transport tests green. Change the transport only if R3.3 applies, and name the behaviour.

- [ ] **T5 — Upgrade rehearsal (R4)**
  - The `design.md` §4 run; record the before/after table.

- [ ] **T6 — Owner runbook (R5)**
  - "Upgrade to v0.40" section in `docs/deployment/pocketbase-hosting.md`: backup, optional local rehearsal on the owner's copy, deploy, health and sync check, restore-based rollback with exact commands, optional `migrate history-sync`.

- [ ] **TG — Close-out in this PR (R6)**
  - CHANGELOG, tracker (✅ Done, this PR), backlog row closed, `RESUME.md` ("code merged; Fly upgrade pending owner runbook").

- [ ] **TQ — Gates (RQ)**
  - `just validate-local`; `git diff --name-only origin/main...HEAD` matches `design.md` §2; `git diff --stat origin/main -- lib/l10n lib/features/astro_engine` empty.

- [ ] **TP — PR, verification plan, STOP**
  - Commit `feat(sync): pocketbase-v040-upgrade — PocketBase v0.40.6 migrations, pin and runbook (TSK-pbupgrade-01)`; push `sprint/pocketbase-v040-upgrade` by explicit name; open the PR against `main`. PR body: V1–V4 outputs, both checksums, the validate-local summary. STOP.

- [ ] **TV — After merge: the owner runs R5 against Fly** (V5). `/verification-done` records "Pending owner confirmation"; the owner's merge and their own V5 note are the sign-off.

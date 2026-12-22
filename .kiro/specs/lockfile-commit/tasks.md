<!--
  Canonical path: ~/dev-home/personal/saranidhi/.kiro/specs/lockfile-commit/tasks.md
  Last verified: 2026-12-22 (main at c80118c).
-->
# Commit pubspec.lock and Enforce It — Tasks (`/spec-run` build plan)

## Execution header
- **Kickoff:** `/spec-run lockfile-commit`
- **Surface:** Executor (Antigravity) + local web build / PR preview for verification
- **Branch to create:** `sprint/lockfile-commit` (off up-to-date `main`)
- **EARS target (DoD):** `requirements.md` §3 R1..R3 and the STANDING RT / RC / RQ criteria; verify against §4b (V1..V3, VT, VQ)
- **Merge-first:** this Spec must be on `main` before kickoff (satisfied by `/plan-done`)

> Executes the tasks, self-validates against the EARS DoD, opens a PR into `main`, emits the
> Human Verification Plan (§4b), and **STOPs in verification**. **Never merges, never tags.**
> Scope is the file list in `design.md` §2. Flag anything else; do not fold it in.

- [ ] **T0 — Preflight (gate — STOP on any ❌)**
  - On `sprint/lockfile-commit` off up-to-date `main`, clean tree. `flutter --version` shows 3.47.5.
    `just env-doctor` green. Baseline `just validate-local` green (except the 4 CloudKit macOS failures).
    #328 and #329 are on `main` (`git log origin/main`).

- [ ] **T1 — Track and generate the lock (R1)**
  - Remove the `pubspec.lock` line from `.gitignore`. Delete any local `pubspec.lock`, run
    `flutter pub get`, then `git checkout -- ios/Flutter/`. Stage `pubspec.lock` and `.gitignore` only.
  - Check R1.4: `grep -nE "/Users/|source: (path|git)" pubspec.lock` prints nothing.
  - Check R1.3: run `flutter pub get` again, then `git diff --exit-code pubspec.lock`.

- [ ] **T2 — Enforce in CI and Vercel (R2)**
  - Change the three `flutter pub get` lines in `ci.yml`, `ci-full.yml` (2) and `vercel_build.sh` to
    `flutter pub get --enforce-lockfile`. Leave `scripts/setup-local.sh` untouched (R2.3).
  - Run V2 (negative check) in a scratch copy and record the output. Do not commit it.

- [ ] **T3 — Docs (R3)**
  - Edit `docs/process/dev-setup.md` (R3.1, R3.2) and the `AGENTS.md` invariants line.
    Mark Plan A done in `docs/process/toolchain-lockfile-plan.md` and the `TSK-lockfile-01` row in `BACKLOG.md`.

- [ ] **TG — Governance lockstep**
  - `CHANGELOG.md` `[Unreleased]` entry for `TSK-lockfile-01`. `SPRINT_TRACKER.md` row coherent
    (👀 In Review on the PR). `STATUS.md` untouched. Confirm zero changes under `lib/` (RT.1, RC.1).

- [ ] **TQ — Quality gates and no-regression (RQ)**
  - `just validate-local` green; coverage at least 19%; changed-file list matches `design.md` §2 (RQ.3):
    `git diff --name-only origin/main...HEAD`. CI green on all three jobs (RQ.2). Vercel preview builds (RQ.4).

- [ ] **TP — Commit, open PR, emit Human Verification Plan, STOP**
  - Commit `chore(deps): lockfile-commit — track pubspec.lock and enforce it (TSK-lockfile-01)`;
    push the branch `sprint/lockfile-commit` by explicit name; open the PR with base `main`.
    Emit §4b (V1..V3, VT, VQ). STOP in verification. **Never merge, never tag.** If CI reports a lock
    mismatch (design §5), STOP and report the diff.

- [ ] **TV — After human verification passes: `/verification-done`**
  - Human runs §4b. Fixes ride the SAME PR. On pass, `/verification-done` (records "Pending owner
    confirmation", never a human sign-off), then `/review-pr`; the owner merges.

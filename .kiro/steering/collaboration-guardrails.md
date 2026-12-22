---
inclusion: always
---

# Saranidhi — Collaboration & Workflow Guardrails

> Auto-loads into every session. This file holds the **process doctrine** — how we
> work, who has authority, and the non-negotiable gates. For **code/architecture**
> rules see [`saranidhi-spec.md`](./saranidhi-spec.md); for product, `.kiro/product.md`.
> The full narrative lives in [`AI_COLLABORATION_FRAMEWORK.md`](../../AI_COLLABORATION_FRAMEWORK.md)
> and [`docs/process/dev-workflow.md`](../../docs/process/dev-workflow.md) — this is the terse must-obey summary.
> **Vocabulary note (cetana-labs family, adopted 2026-10-03 — see
> [`docs/process/PROCESS_MIGRATION.md`](../../docs/process/PROCESS_MIGRATION.md)).**
> Roles are **Operator** (Kiro) · **Executor** (Antigravity) · **Human** (owner).
> Lifecycle commands are `/plan-start · /plan-done · /spec-run · /verification-done ·
> /review-pr · /release-*` (`/sprint-start`, `/sprint-done`, `/sprint-update` retired 2026-12-22).
> This is firm-wide so one process carries across every project.

## 1. Authority — the single most important rule

- **The Human owner is the SOLE merge & release authority.** The Operator NEVER
  merges to `main`/`prod`, NEVER runs `git merge`, NEVER pushes to `main`/`prod`, and
  NEVER creates tags or GitHub Releases. The Operator pushes branches and **opens PRs** only.
- **Two Human gates** per unit of work: (1) approve the **Spec merge** (`/plan-done`,
  merge-first), and (2) approve the final **squash-merge** (`/review-pr` → merge).
- Every write operation (plan, sprint, docs, release) goes through a **PR the owner
  merges** — no exceptions.

## 2. The three surfaces (roles & division of labor)

- **Operator** — brainstorm, plan, author **Kiro Specs** (`.kiro/specs/<id>/`), coordinate
  delegation, PR **review**, governance, release workflow, corpus/CONF work. Never merges;
  STOP-and-holds. (The Operator surface **cannot run `flutter test` / `flutter analyze`
  locally** — so it never author-and-ships correctness-critical Dart on CI alone; that is
  what the Executor is for.)
- **Executor** — `/spec-run <id>` → implement on the branch, run `flutter analyze`+`test`
  GREEN before the PR, open the PR, emit the Human Verification Plan, **STOP**; plus
  QA-Verify (smoke tests on the deployed build, records results, logs bugs; never edits
  source). Both are Executor sub-modes. Never merges/tags.
- **Human — the owner:** sets direction, both gates, sole merge + tag, doctrinal adjudicator.

### Tool → role mapping (the ONE place tools are named)
The doctrine is written in **roles** (Operator / Executor); which TOOL plays a role lives
only here, so re-ranking or swapping a tool is a one-line edit, not a hunt across the docs.

| Role | Primary | Secondary / on-demand |
| :--- | :--- | :--- |
| **Operator** (orchestrator/coordinator) | **Kiro Crew** | **Kiro Web** |
| **Executor** (build + verify) | **Antigravity IDE** | **Kiro IDE**; **Kiro Web** & **Google Jules** for explicitly-flagged special-case / autonomous runs |

- **Kiro Crew** is the orchestrator/coordinator — the primary Operator: it plans, authors Specs, delegates to Executors, reviews, and runs the lifecycle. It never merges/tags.
- **Antigravity IDE** is the primary Executor (local Flutter toolchain, green baseline, interactive visual QA).
- **Kiro Web** is normally the backup Operator; it acts as Executor **only** for an explicitly-flagged special-case / autonomous run — not for routine builds.
- **Google Jules** is an **on-demand Executor for special cases (scope TBD)** — reinstated 2026-10-03 (previously paused; the owner holds the lineage decision). Prefer the primaries; reach for a secondary deliberately, not by default.
- Rule of thumb: **experimenting with tools is not the goal** — the roles are stable, the tool ranks are a convenience. Default to Primary for each role.

## 3. Two handoff tiers: Spec tier and Brief tier (owner decision 2026-12-22)

Build work reaches the Executor in one of two ways. **When in doubt, use the Spec tier.**

| Tier | Use it for | Handoff | PRs per unit |
| :--- | :--- | :--- | :--- |
| **Spec tier** | Correctness-critical work: calculation/engine logic (birth-bird, swara/nostril clock, Oracle/Aruḍam scoring, Hora/Tattva), DB schema or migrations, Practice Sync and anything that crosses the network or security boundary, doctrinal changes that need a CONF citation, dependency or toolchain upgrades that regenerate code, and any change to a quality gate's threshold or semantics | Merged Kiro Spec, then `/spec-run <id>` | 2 (Spec PR + build PR) |
| **Brief tier** | Everything else that changes behaviour: UI and layout, l10n wiring, small fixes, CI and tooling that keep gate semantics, test-only additions | An Executor brief in chat (Formatted + Raw, format in `docs/process/brief-template.md` §2b), then one build PR | 1 |

Both tiers keep the same gates: local green before the PR (except the 4 CloudKit failures),
the Tamil (RT) gate for any user-facing string, scope as a hard boundary, Operator review of the
real diff in a clean worktree, verdict in chat, owner merge. The brief is not a loose prose
request: it carries numbered deliverables with runnable acceptance checks and a file allow-list.
A Brief-tier unit that turns out to touch Spec-tier ground stops and is re-routed to a Spec.

### 3a. Spec tier: Spec → /spec-run → /review-pr

For a Spec-tier change:
1. **Operator authors a precise Kiro Spec** (`requirements.md` EARS DoD — including the
   standing **Tamil bilingual** + **CONF provenance** criteria — `design.md`, `tasks.md`;
   exact files, logic, edge cases, tests, migration behavior) and **`/plan-done` merges
   it to `main`** (merge-first), so the dossier `docs/process/sprints/sprint-N-*/` records it.
2. **Executor runs `/spec-run <id>`**: implements + runs the local suite GREEN (except the
   known 4 CloudKit macOS failures) **before** opening the PR — CI-only is NOT sufficient
   (v1.2.1 lesson).
3. **Operator runs `/review-pr`** against the REAL DIFF (never the summary — summaries have
   been wrong before); recommends; **owner merges**.
- Low-risk pure-docs/l10n work may be done directly by the Operator (lead-paired, lighter contract).

### 3.1 Work-class routing — which path a change takes (adopted from cetana-labs AIDLC §4)
Ceremony scales to a change's **purpose**, not its file path. Every new ask runs this
test FIRST:

> **The test:** *could a wrong edit here ship a broken behaviour to a user, or to `main`'s
> automation/engine?* **If yes → sprint deliverable** (Spec tier or Brief tier per §3, both with
> local-green → PR → `/review-pr` → owner merge). **If it is words a human reads → governance/docs**
> (fast-path: `just validate-docs` + Tamil/CONF eyeball if user-facing strings → branch → PR →
> owner fast-merge; no EARS Spec, no verification REPORT). **When in doubt, treat it as a
> sprint deliverable.**

| Class | Example | Path |
| :--- | :--- | :--- |
| **Sprint deliverable, Spec tier** | engine/calc change, a DB migration, sync or security boundary, a gate threshold change, the golden-fixture gate | **Spec** (§3a) |
| **Sprint deliverable, Brief tier** | a new screen or route without engine change, UI polish, l10n wiring, a CI or tooling fix that keeps gate semantics | **Brief + one PR** (§3) |
| **Governance / docs** | STATUS/tracker/backlog edits, steering, skills, runbooks, Decision Journal, pure docs | **fast-path** — lead-paired, lighter contract |

**Three invariants never relax on either path:** the owner holds the merge gate · the
Operator never pushes `main`/`prod` · `just validate-docs` stays green. An *engineering*
change (alters system behaviour but isn't a user feature — a generator rewrite, a data
migration) is still a **sprint deliverable** when it touches the governance/engine spine.

> **State guards:** every lifecycle command is phase-aware — redundant/already-done ⇒
> skip + continue; missing prerequisite or gate ⇒ alert + HOLD. A wrong-order command may
> skip busywork but can **never** silently bypass a gate.

## 4. Non-negotiable pre-PR gates

- **Local green baseline** for correctness-critical code (see §3).
- **Tamil-mode gate:** every user-facing string is bilingual EN + **pure Tamil script**
  (no transliteration, no hardcoded English). Eyeball Tamil mode before the PR. This is
  the recurring miss (v1.8.1) — check partially-localized widgets especially.
- **Regression gate:** state explicitly what must stay UNCHANGED and pin it with tests,
  especially in extraction/refactor sprints (that's where behavior silently drifts).
- **Provenance:** every doctrinal rule/feature cites its corpus practice + resolved
  `CONF-nn` (Sara Kalai) / `CONF-PP-nn` (Panja Pakshi). The owner's lineage decision in
  the CONF tracker IS "source truth" when sources conflict.

## 5. Protocols (cetana-labs family vocabulary — the `{phase|domain}-{action}` convention)

**Lifecycle (per unit of work):** `/plan-start` · `/plan-done` (merges the Spec,
merge-first; Spec tier only) · `/spec-run <id>` or a brief (Executor) ·
`/verification-done` (Executor, Spec tier) · `/review-pr <PR>` (gate) · owner merge.
**Sprints retired (owner decision 2026-12-22): the release is the container.** The plan for the
next release is a table in `RESUME.md`; each unit is one row in `SPRINT_TRACKER.md`. `/sprint-start`
and `/sprint-done` are retired; completed sprints 0 to 47 stay as history.
**Close-out rides the build PR (owner decision 2026-12-22):** the build PR itself carries the
`CHANGELOG.md [Unreleased]` entry, the `SPRINT_TRACKER.md` row set to ✅ Done (this PR), the
`BACKLOG.md` row closed, and any user-guide, smoke-scenario, architecture or testing-plan edit the
change needs. There is no per-unit close-out PR; `/sprint-update` is retired and its remaining job
(`STATUS.md`, portfolio refresh) moves to `/release-update`.
**Batched tidy (owner decision 2026-12-22):** leftovers a build PR missed go into one docs-only
tidy PR per working session or every 2 to 3 merges (sooner if the next brief or review depends on
the fact); branch `docs/tidy-<first>-<last>`. Details: `docs/process/dev-workflow.md`.
**Release:** `/release-start` · `/release-finish` · `/release-update`.

> Old Saranidhi names (`/plan`, `/sprint-finish`, `/delegate`) and the earlier
> `/start-sprint`/`/finish-sprint`/`/project-update`/`/release-complete` are **deprecated**
> — do not use. Mapping lives in [`PROCESS_MIGRATION.md`](../../docs/process/PROCESS_MIGRATION.md) §4.

**Environment / ops DX (cetana family, realized as `just` recipes + mirror slash):**
`just setup-local` · `env-doctor` · `start-local` · `stop-local` · `validate-local` ·
`status-local` · `status-staging` · `validate-docs`; `/project-status` for the broadcast.

- **All lifecycle/release commands produce a PR the owner merges** (never a direct push to main).
- **Docs division of responsibility** (one job per doc, no duplication):
  root `SPRINT_TRACKER.md` + `CHANGELOG.md` = per-feature inventory; `BACKLOG.md` = ideas and
  open defects; `STATUS.md` = executive status (refreshed at `/release-update`); `RESUME.md` =
  where we are; `git log` = commits. `project-valuation-report.md` and `project-evaluation.md` are
  **retired and frozen** (owner decision 2026-12-22).

## 6. Release lifecycle (two-phase, owner-gated)

**Release freeze (owner decision 2026-12-22, from Nidhi Seermai):** from the moment `/release-start`
opens the release PR until the owner pushes the `vX.Y.Z-web` tag, **nothing merges to `main` except
fixes for that release on the release branch.** This covers every PR, docs-only included. Other PRs
may be opened and reviewed but wait; the Operator says so when it writes a brief or a review during
a freeze. `RESUME.md` states when a freeze is on.

`/release-start` (branch `release/vX.Y.Z`, **bump pubspec** first commit, author the
rich-release dossier folder `docs/testing/releases/vX.Y.Z/` with smoke-test + release-notes
+ docs-audit + qa-verify-prompt, **pre-fill the deterministic preview URL AND the PR # so
the owner handoff is a one-liner**) → owner runs the smoke on the **PR's Vercel preview**
(NOT staging — staging deploys from `main`) → `/release-finish` (open the **main→prod**
promotion PR; never skip it) → owner merges + tags `vX.Y.Z-**web**` (the `-web` suffix is
the convention; distinguishes the future `-mobile` track) → `/release-update` (CHANGELOG
date, smoke-index row, bump the `> Reviewed:` stamp on all durable docs, flip tracker to
✅ 🚀, refresh README current-state, `STATUS.md` and `RESUME.md`, regenerate the portfolio).

- **Docs-freshness gate:** each durable doc carries `> **Reviewed:** vX.Y.Z-web`. A stamp
  older than current prod is a red flag. Owner ticks `docs-audit-*.md` at release; stamps
  bump at `/release-update` (release-gated, NOT sprint-gated).
- **QA-Verify preview auth:** the preview is behind Vercel Deployment Protection — the
  QA-Verify prompt uses `VERCEL_AUTOMATION_BYPASS_SECRET` from local `.env` (gitignored)
  as `?x-vercel-protection-bypass=<secret>&x-vercel-set-bypass-cookie=true`.
- **Bug found in QA → fix on the SAME release branch → re-verify that scenario.** A
  minor, pre-existing, cosmetic bug may ship as an owner-accepted, backlogged known defect.

## 7. Deployment quota (Vercel Hobby 100/day)

- A **skipped `ignoreCommand` build still counts** as a deployment; the repo has **two**
  Vercel projects. The real lever is `vercel.json` **`git.deploymentEnabled`**, which
  denies `docs/**` + `plan/**` (never deploy → never count). **Keep that deny-list in
  sync with the branch-naming convention** below.

## 8. Branch naming (drives the deploy allow/deny + release flow)

- **Code branches (get a Vercel preview):** `sprint/*`, `release/*`, `fix/*`.
- **Docs/planning branches (NO deploy):** `docs/*`, `plan/*`.
- The branch selected at session start may not be `main`; when it isn't, commit/push to it
  and open the PR from it — do not create a new branch unless asked.

## 9. Delegation

- Coding delegation goes to the **Executor** (primary: Antigravity IDE — see the §2 tool→role
  mapping): Spec tier via `/spec-run <id>` against a merge-first Kiro Spec; Brief tier via an
  Executor brief in chat (Formatted + Raw, `docs/process/brief-template.md` §2b). Never a loose
  prose request without deliverables, acceptance checks and a file allow-list (§3).
- **Kiro Web** and **Google Jules** are **on-demand Executors for special-case / autonomous
  runs** (scope TBD) — reach for them deliberately, not by default; prefer the primary. Jules
  was previously paused for cause (hangs + Dart/Flutter SDK mismatch; no interactive visual QA),
  so weigh those limits when flagging a run for it. The owner holds the lineage decision.

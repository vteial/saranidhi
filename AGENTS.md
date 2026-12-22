# Repository Agent Guidelines — Saranidhi (PRJ-001)

> **Canonical path:** `~/dev-home/personal/saranidhi/AGENTS.md`
> **Who reads this:** agents that look for a root `AGENTS.md` / `GEMINI.md`
> (Antigravity, and other tools that honour the convention). Kiro agents also read
> `.kiro/steering/*`; the same rules live there.
> **Last verified:** 2026-12-22.
>
> This file is the entry point. Where it and a `.kiro/steering/` file disagree, the steering
> file wins. The firm-wide process spine is `~/my-works/notes/UNIFIED_DEV_PROCESS.md`; this repo
> records only its Product-gear calibration.
>
> - **Resume state (read first in a new chat):** [`RESUME.md`](RESUME.md)
> - Process, authority, roles → [`.kiro/steering/collaboration-guardrails.md`](.kiro/steering/collaboration-guardrails.md)
> - Executor contract (`/spec-run`) → [`.kiro/steering/executor-antigravity.md`](.kiro/steering/executor-antigravity.md)
> - Code and architecture rules → [`.kiro/steering/saranidhi-spec.md`](.kiro/steering/saranidhi-spec.md)
> - Test-authoring rules → [`.kiro/steering/test-authoring.md`](.kiro/steering/test-authoring.md)
> - Operator checklists (briefs, PR review) → [`docs/process/brief-template.md`](docs/process/brief-template.md)
> - Executor onboarding (any Executor tool) → [`docs/process/executor-onboarding.md`](docs/process/executor-onboarding.md)

---

## Roles

| Role | Primary | Secondary (on demand) |
| :-- | :-- | :-- |
| **Human owner** (Agni Eialarasu, `vteial`) | sets direction, both gates, sole merge and tag | none |
| **Operator** | Kiro Crew | Kiro Web |
| **Executor** | Antigravity IDE | Kiro IDE; Kiro Web and Google Jules for explicitly flagged special-case runs |

- The Operator authors the Spec, writes briefs, reviews the real diff and records decisions. It
  never merges, never pushes `main` or `prod`, never tags.
- The Executor implements one merged Spec per PR, inside the Spec's scope. It never re-scopes,
  never edits the Spec in a feature PR, never merges or tags.
- All state lives in git. No surface carries memory the repo lacks (see `RESUME.md`).
- `gh` must be signed in as `vteial` in every environment.
- **Gear:** Product (full Spec lifecycle), calibrated to Flutter and Dart.

## The non-negotiables

1. **The owner is the sole merge and release authority.** Never run `git merge`, never push to
   `main`/`prod`, never create tags or GitHub Releases. Push feature branches and open PRs only.
2. **Every non-trivial prompt is a spec (ICCV).** State Intent (one sentence of "done"),
   Context (by `@path`, never pasted walls of code), Constraints (what must not break) and
   Verification (the literal command). If an anchor is missing, state the assumption.
3. **Work is atomic.** One feature or sub-system per task. For schema, core-interface or
   breaking-API changes, produce a plan first and get it approved.
4. **Verify before declaring done.** "Done" means the named command passed, never visual
   plausibility. On this repo: `just validate-local` green except the 4 known CloudKit macOS
   failures, coverage at least 19%, integration gate green, and the standing criteria below.
5. **Scope is a hard boundary; flag, don't fold.** Touch only files in the Spec's scope. An
   unrelated pre-existing bug is flagged to the owner as a separate finding.

## Process

- **Lifecycle per unit:** `/plan-start`, `/plan-done` (merges the Spec to `main` first),
  `/spec-run <id>`, `/verification-done`, `/review-pr <PR>`, owner merge. Sprints are retired
  (owner decision 2026-12-22): the release is the container, planned in a table in `RESUME.md`;
  `/sprint-start`, `/sprint-done` and `/sprint-update` are retired. **Release:** `/release-start`, `/release-finish`, `/release-update`.
  Deprecated names (`/plan`, `/sprint-finish`, `/delegate`, `/start-sprint`, `/finish-sprint`,
  `/project-update`, `/release-complete`) map in `docs/process/PROCESS_MIGRATION.md` §4.
- **Two handoff tiers (owner decision 2026-12-22; `collaboration-guardrails.md` §3):**
  - **Spec tier** for correctness-critical work (engine and calculation logic, DB migrations, sync
    and security boundary, doctrine needing CONF, codegen-affecting upgrades, gate changes): merged
    Spec, `/spec-run <id>`, build PR.
  - **Brief tier** for other behaviour changes (UI, l10n wiring, small fixes, CI and tooling that
    keep gate semantics): an Executor brief in chat (Formatted + Raw, `docs/process/brief-template.md`
    §2b), one build PR.
  - **Docs fast-path** for words a human reads: `just validate-docs`, a PR, owner merge.
  - When in doubt, use the Spec tier. Every tier keeps local green, the Tamil gate, Operator review
    of the real diff and owner merge.
- **One unit of work = one branch = one PR.** Code branches `sprint/*`, `fix/*`, `release/*` get a
  Vercel preview. Docs branches `docs/*`, `plan/*` do not deploy. Open every PR against `main`.
  Never stack a PR on another PR's branch.
- **Git hygiene:** push by explicit branch name. Run `git commit` and `git push` in sequence, never
  in parallel, then confirm `git ls-remote origin refs/heads/<branch>` equals the local commit
  before opening the PR. Delete a branch only after `gh pr view <n>` reads `MERGED`.
- **Single-PR rule:** fixes found in verification ride the same PR.
- **PR comments carry a role prefix:** `**[EXECUTOR · tool]**`, `**[OPERATOR · tool]**` or
  `**[COORDINATOR · owner]**`. The convention is self-asserted and applies to every PR comment.
- **Human sign-off is the owner's alone.** `/verification-done` records the owner's *reported*
  results as "⏳ Pending owner confirmation". The Executor never writes a human sign-off. The gate
  is signed by the owner approving the PR, or, on an owner-authored PR (GitHub blocks
  self-approval), by an owner comment plus the owner's own squash-merge.
- **Reviews are given in chat.** The Operator runs `/review-pr` against the real diff in a clean
  worktree and gives `READY` or a numbered fix list. Executor briefs are given as a Formatted
  version plus a Raw copy block, and are not committed to the repo.
- **Close-out rides the build PR (owner decision 2026-12-22):** `CHANGELOG.md [Unreleased]`, the
  `SPRINT_TRACKER.md` row (✅ Done, this PR) and the `BACKLOG.md` row move in the build PR itself.
  No per-unit close-out PR; `/sprint-update` is retired. `STATUS.md` is refreshed at
  `/release-update`; `RESUME.md` whenever state changes. The valuation and evaluation reports are
  retired and frozen.
- **Release freeze (owner decision 2026-12-22):** from `/release-start` until the owner tags
  `vX.Y.Z-web`, nothing merges to `main` except fixes for that release; docs-only PRs wait too.
- **Batched tidy (owner decision 2026-12-22):** leftovers go into one docs-only tidy PR per working
  session or every 2 to 3 merges (sooner if the next brief or review needs the fact), branch
  `docs/tidy-<first>-<last>`. Historical records (completed sprint checkboxes, release audit stamps, past specs) keep
  their original command names.

## Standing Definition-of-Done criteria (every Spec)

- **RT (Tamil):** every new or changed user-facing string is English plus pure Tamil script via the
  `l10n` ARB flow. No transliteration, no hardcoded English. Eyeball Tamil mode before the PR.
- **RC (CONF):** doctrinal changes cite the corpus practice and the resolved `CONF-nn` /
  `CONF-PP-nn`. The owner's lineage ruling in the CONF tracker is source truth.
- **RQ (gates):** `just validate-local` green, coverage at least 19%, integration gate green, and
  "unchanged" behaviours pinned by a test.

## Stack calibration (the `just` verbs)

The six standard verbs are fixed by the firm-wide spine; these are the Flutter bodies.

| Verb | Body here |
| :-- | :-- |
| `just setup-local` | `flutter pub get` and `build_runner` codegen, then `env-doctor` |
| `just env-doctor` | `flutter doctor`, toolchain audit, dev-server port free |
| `just start-local` | Flutter web dev server (local-first, no backing services) |
| `just stop-local` | free the web port by exact listener PID |
| `just status-local` | is the dev server up |
| `just validate-local` | `flutter analyze --fatal-infos`, `flutter test --coverage` (at least 19%), `flutter build web` |

Extras: `just status-staging` (probe Vercel staging and prod), `just validate-docs` (scripted gate:
links, anchors, freshness stamps, deprecated command names; `--strict` for `/release-update`).

## Invariants

- Local-first and zero-backend: user data stays on-device or in the user's own cloud. Sync goes
  only to the user's own self-hosted PocketBase, opt-in, default OFF.
- Calculations are pure Dart with no network dependency.
- Never commit generated files (`*.g.dart`, `*.freezed.dart`), `.env`, secrets or user data. App exports and backups (`data/exports/*`, `saranidhi_backup_*.json`) are gitignored; this repo is public. Exception: `pubspec.lock` is tracked on purpose and generated by the pinned Flutter SDK (`3.47.5`); the lock and the pin move together.
- Never loosen a lint rule or lower a gate to go green. `very_good_analysis`, zero issues.
- The per-yama bird-state sequence tables stay byte-unchanged until CONF-PP-007 is ruled.
- The branch selected at session start may not be `main`; if so, commit and push to it.

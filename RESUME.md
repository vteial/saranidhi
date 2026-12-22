<!-- Canonical path: ~/dev-home/personal/saranidhi/RESUME.md -->

# Saranidhi — Resume / Decision State

> **Why this file exists.** KiroCrew memory is per machine and does not sync. This committed
> file is the source of truth for "where are we and what did we decide". To resume in a fresh
> chat: open this repo, `set_project` to it, and say "resume the Saranidhi project". Read this
> file first, then `STATUS.md`, then `SPRINT_TRACKER.md` (Sprint Overview) and `BACKLOG.md`.
>
> Pattern adopted 2026-12-22 from Nidhi Seermai's `RESUME.md`. Keep it short enough to read in
> one go (about 120 lines). Move old detail to `docs/process/resume-archive.md` rather than
> letting this file grow. **Last verified:** 2026-12-22.

## Where we are

- **Production and staging:** `v1.13.0-web` (Sprint 47, Practice Sync Phase 1). Tag `v1.13.0-web`
  exists. `pubspec.yaml` reads `1.13.0+1`. *(Per `STATUS.md`; live health not re-probed on
  2026-12-22. Run `just status-staging`.)*
- **`main`** is at PR #324 (docs). No open PRs. The last code merges were the v2.0 polish batch
  (#312 to #322, 2026-10-23 to 2026-10-27).
- **Next milestone: `v2.0.0`.** No release branch exists yet and `pubspec` is not bumped.
- **Paused, then resumed 2026-12-22.** The last commit before the gap is 2026-12-03. On
  2026-12-09 the owner excluded Saranidhi from the Parchment theme and private-deploy rollout
  (owner decision).

## What shipped since v1.13.0-web (all on `main`, none released)

| PR | What | Spec id |
| :-- | :-- | :-- |
| #294 | Practice Sync auto pull-merge-push on open and resume (opt-in, debounced) | `practice-sync-auto-on-open` |
| #280, #290 | Golden-fixture correctness gate (37 cases, 7 ground-truth literals) | `golden-fixture-gate`, `golden-fixture-gate-v2` |
| #304 | Bird-state scoring rescaled to the primary Tamil source | `pakshi-scoring-corpus-alignment` |
| #306 | Adhikara (x1.15) and Padu (x0.5) day-block modifiers activated | `adhikara-padu-activation` |
| #309 | Owl 7-day calibration report: day-blocks 14/14 against the primary source | (docs) |
| #312 | Sprint-26 widgets wired: WhatsNew gate, PresetSelector, StreakCelebration, pin star | `deferred-widgets-wiring` |
| #315 | Performance pass | `performance-pass` |
| #317 | l10n polish sweep | `l10n-polish-sweep` |
| #319 | User Guide refresh | `user-guide-refresh` |
| #322 | v2.0.0 smoke plan (`docs/testing/releases/v2.0.0/smoke-test.md`) | `smoke-plan-v2.0.0` |
| #323, #324 | Backlog, tracker and STATUS reconcile (docs) | n/a |

## Path to v2.0.0

1. **End-to-end feature-integration testing** (all layers together). Not started. Backlog row
   "Release Polish & v2.0" is still open.
2. **`/release-start`:** branch `release/v2.0.0`, bump pubspec, author the dossier in
   `docs/testing/releases/v2.0.0/` (smoke test exists; release notes, docs-audit and
   qa-verify prompt still to write). Pre-fill the preview URL and PR number.
3. **Owner runs the smoke plan** on the PR's Vercel preview (not staging).
4. **`/release-finish`:** open the `main` to `prod` promotion PR. The owner merges and tags
   `v2.0.0-web`.
5. **`/release-update`:** CHANGELOG date, smoke-index row, bump every `> Reviewed:` stamp,
   tracker to released.

Unshipped `[Unreleased]` CHANGELOG entries go into the v2.0.0 notes.

## Open decisions and risks

- **CONF-PP-007** (per-yama bird-state sequence lineage): open, non-blocking, firewalled from the
  shipped scoring and day-block layer. Needs a pre-Pulippani primary-source grid or an owner ruling
  to adopt Align27 / Drik as canonical. Per-yama sequence tables stay byte-unchanged until then.
- **Toolchain pinned to Flutter 3.47.5** (CI #328, Vercel #329) after floating `stable` (Dart 3.14.4) broke `pub get` on 2026-12-22. Do not `brew upgrade --cask flutter` yet. Next: commit `pubspec.lock`, then upgrade after v2.0.0. Plan: `docs/process/toolchain-lockfile-plan.md`.
- **`validate-docs` is a scripted gate** (`scripts/validate_docs.py` + `scripts/validate-docs.config.json`):
  checks relative links, anchors, freshness stamps and deprecated command names; wired into
  `just validate-docs`, `scripts/validate-local.sh` and `.github/workflows/docs-check.yml` (`TSK-docsgate-01`).
- **Sync backend:** PocketBase on Fly.io (`saranidhi-pb.fly.dev`) is live and its URL is baked into
  the web build. Post-boundary hardening (token-rotation UX, cert pinning, at-rest encryption) is
  accepted, deferred risk (Sprint-47 security review).
- Docs and file cleanup plan: `docs/process/docs-cleanup-plan.md` (proposed 2026-12-22, awaiting
  owner go-ahead per wave).

## How we work (short form)

Full rules: `AGENTS.md`, `.kiro/steering/`, and the firm-wide spine
`~/my-works/notes/UNIFIED_DEV_PROCESS.md`.

- **Roles:** Human owner (sole merge and tag), Operator (Kiro Crew: specs, reviews, governance),
  Executor (Antigravity IDE: `/spec-run`, local green, PR, STOP). Gear: **Product**.
- **Unit of work:** Spec merged to `main` first (`/plan-done`), then `/spec-run <id>`, then
  `/review-pr`, then the owner squash-merges.
- **Local gate:** `just validate-local` green except the 4 known CloudKit macOS failures; coverage
  at least 19%. Tamil (RT) and CONF (RC) standing criteria apply to every spec.
- **Branches:** code `sprint/*`, `fix/*`, `release/*` (get a Vercel preview); docs `docs/*`, `plan/*`
  (no deploy).
- **Reviews go in chat**, not as PR comments under the owner's account. Executor briefs are given
  as a Formatted version plus a Raw copy block. These are the owner's working rules for Kiro Crew
  (Nidhi Seermai and Arivagam Lab use the same).

## Where things live

| Need | File |
| :-- | :-- |
| Executive status (35-line broadcast) | `STATUS.md` |
| Sprint history and Definition of Done | `SPRINT_TRACKER.md` |
| Ideas, epics, open decisions | `BACKLOG.md` |
| Per-feature change log | `CHANGELOG.md` |
| Specs (contract) | `.kiro/specs/<id>/` |
| Why we decided X | `docs/governance/DECISION-JOURNAL.md` |
| Process, steering and brief checklists | `AGENTS.md`, `.kiro/steering/`, `docs/process/brief-template.md` |
| Release dossiers | `docs/testing/releases/vX.Y.Z/` |
| Doc index | `docs/README.md` |

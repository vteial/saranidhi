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
- **`main`** is at PR #338 (2026-12-22). The last feature code merges were the v2.0 polish batch
  (#312 to #322, 2026-10-27). On 2026-12-22 only process, docs and CI tooling changed (#325 to #339).
- **Next milestone: `v2.0.0`.** No release branch exists yet and `pubspec` is not bumped.
- **Paused, then resumed 2026-12-22.** The last commit before the gap is 2026-12-03. The owner lifted
  the build pause on 2026-12-22 (owner decision). The 2026-12-09 exclusion from the Parchment theme and
  private deploy was reversed the same day for MyHome MH-012 (owner decision).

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

## 2026-12-22 session (resume after the gap; no app behaviour changed)

| PR | What |
| :-- | :-- |
| #325 | `RESUME.md`, expanded `AGENTS.md`, Operator checklists (`docs/process/brief-template.md`), cleanup plan |
| #326 | Removed the tracked journal export from the public repo; `data/exports/*` gitignored (history kept, owner decision) |
| #327 | Wave 1: `.kiro/design.md`, `structure.md`, `product.md` refreshed from v1.6.0; release flow and stamps fixed |
| #328, #329 | Flutter pinned to 3.47.5 in CI and in `vercel_build.sh` (floating `stable` broke `pub get`) |
| #330, #331, #333, #334 | Toolchain plan; Spec `lockfile-commit`; `pubspec.lock` committed and `--enforce-lockfile` in CI and Vercel |
| #332 | Decision Journal Entry 003 |
| #335 | Wave 2: `AI_COLLABORATION_FRAMEWORK.md` slimmed; `CONTRIBUTING.md` aligned |
| #336, #337 | Spec `validate-docs-gate`; real `just validate-docs` plus a Docs Check CI job for docs PRs |
| #338 | QA-Verify prompt moved to Operator / Executor roles |
| #339 | Wave 3: `../saranidhi-bkp` moved to the macOS Trash (nothing unique); this RESUME refresh |

## v2.0.0 plan (the release is the container; one row per unit)

| Unit | Tier | Status |
| :-- | :-- | :-- |
| `TSK-theme-01` Parchment theme (MH-012 A): default palette from tokens, "Default" accent becomes Parchment, icon theme menu, drift gate, smoke-plan rows | Brief | ✅ |
| End-to-end feature-integration testing (all layers together) | to route (Spec if it adds integration tests that gate CI; Brief otherwise) | ⬜ not started |
| `/release-start` v2.0.0: pubspec bump, release dossier (notes, docs-audit, qa-verify prompt) | release | ⬜ |
| Owner smoke run on the release PR preview | owner | ⬜ |
| `/release-finish`, owner tag `v2.0.0-web`, `/release-update` | release | ⬜ |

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
- **Toolchain pinned to Flutter 3.47.5** (CI #328, Vercel #329) and `pubspec.lock` committed with
  `--enforce-lockfile` (#333). Do not `brew upgrade --cask flutter` yet. The dependency upgrade for
  current Dart (Plan B, Spec `toolchain-dart-3-14`, not written) waits until after v2.0.0. Plan:
  `docs/process/toolchain-lockfile-plan.md`.
- **Owner setting pending:** make "Docs Check" a required status check in the repository ruleset
  (suggested after two clean weeks).
- **Process re-validation** against Arivagam Lab and Nidhi Seermai (2026-12-22), decided one at a time:
  1. **Adopted:** two handoff tiers (Spec tier for correctness-critical work, Brief tier otherwise;
     `collaboration-guardrails.md` §3).
  2. **Adopted:** close-out rides the build PR; `/sprint-update` retired; `STATUS.md` at `/release-update`;
     valuation and evaluation reports retired and frozen.
  3. **Adopted:** batched tidy (one docs PR per session or every 2 to 3 merges).
  4. **Adopted:** sprints retired; the release is the container (plan table below).
  5. **Adopted:** release freeze for all PRs (docs included) from `/release-start` until the tag.
- **Release freeze:** off (no release PR open).
- **MyHome MH-012 (home-lab theme and private deploy), owner decisions 2026-12-22:**
  - Adopt both the Parchment theme and the private deploy (reverses the 2026-12-09 exclusion).
  - Theme (`TSK-theme-01`, Brief tier) ships **inside v2.0.0**. A saved "Default" accent becomes
    Parchment; saved Emerald, Gold and Purple stay. Parchment takes the existing "Default" label, so
    no new Tamil. Stone, Forest and Ink are not offered (each would need new Tamil).
  - Private deploy (`TSK-private-01`, Spec tier): `~/prod-home/saranidhi`, `local.saranidhi`, Caddy on
    127.0.0.1:9820, PocketBase on 9826, Tailscale Service `svc:saranidhi`. The private PocketBase
    **starts empty**; **nightly backup with an iCloud copy** and a staleness check; a **production
    guard hook** (absolute `--hooksDir`, confirmed by a FATAL run). No OAuth redirect is needed
    (email and password sign-in). Vercel and Fly stay unchanged. The owner runs every `tailscale`
    and `launchctl` command.
  - Repo hygiene (MH-012 C): GitHub settings are the owner's to change.
  - After the deploy: a note to the home-hub chat for Saranidhi's card (MH-012 D).
  - **PocketBase upgrade first (owner decision 2026-12-22):** the shared binary is v0.40.6 and Fly runs
    v0.22.21, whose migrations use the removed `Dao` API. Spec `pocketbase-v040-upgrade`
    (`TSK-pbupgrade-01`) upgrades Saranidhi to v0.40.6; `TSK-private-01` then uses the shared binary.
    The Fly upgrade is run by the owner from the hosting runbook.
- **`validate-docs` is a scripted gate** (`scripts/validate_docs.py` + `scripts/validate-docs.config.json`):
  checks relative links, anchors, freshness stamps and deprecated command names; wired into
  `just validate-docs`, `scripts/validate-local.sh` and `.github/workflows/docs-check.yml` (`TSK-docsgate-01`).
- **Sync backend:** PocketBase on Fly.io (`saranidhi-pb.fly.dev`) is live and its URL is baked into
  the web build. `pocketbase-v040-upgrade` (`TSK-pbupgrade-01`) code is merged/in PR (v0.40.6
  pinned with SHA-256, idempotent v0.40 migration, runbook §C4); **the live Fly upgrade itself is
  pending the owner running `docs/deployment/pocketbase-hosting.md` §C4** (V5). Post-boundary
  hardening (token-rotation UX, cert pinning, at-rest encryption) is accepted, deferred risk
  (Sprint-47 security review).
- Docs and file cleanup (`docs/process/docs-cleanup-plan.md`): Waves 0, 1, 2 and 4 done; Wave 3
  done for `../saranidhi-bkp`; `saranidhi-ide`, `saranidhi-e2e` and `saranidhi-book` are kept.

## How we work (short form)

Full rules: `AGENTS.md`, `.kiro/steering/`, and the firm-wide spine
`~/my-works/notes/UNIFIED_DEV_PROCESS.md`.

- **Roles:** Human owner (sole merge and tag), Operator (Kiro Crew: specs, reviews, governance),
  Executor (Antigravity IDE: `/spec-run`, local green, PR, STOP). Gear: **Product**.
- **Unit of work:** Spec tier: Spec merged to `main` first (`/plan-done`), then `/spec-run <id>`;
  Brief tier: brief in chat, one build PR. Then `/review-pr` (verdict in chat) and the owner squash-merges.
- **Local gate:** `just validate-local` green except the 4 known CloudKit macOS failures; coverage
  at least 19%; it now also runs the docs gate. Docs PRs: `just validate-docs` (CI: Docs Check). Tamil (RT) and CONF (RC) standing criteria apply to every spec.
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
| Process, steering and brief checklists | `AGENTS.md`, `.kiro/steering/`, `docs/process/brief-template.md`, `docs/process/dev-workflow.md` |
| Repo family and cross-repo handoff | `docs/process/repos-and-workspaces.md` |
| Release dossiers | `docs/testing/releases/vX.Y.Z/` |
| Doc index | `docs/README.md` |

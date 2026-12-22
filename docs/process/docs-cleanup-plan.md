<!-- Canonical path: ~/dev-home/personal/saranidhi/docs/process/docs-cleanup-plan.md -->

# Docs and Files Cleanup Plan

> **Status:** PROPOSED 2026-12-22. Nothing here is executed. Each wave is its own PR and starts only
> on the owner's go-ahead. **Last verified:** 2026-12-22 (against `main` at #324).
> Rule for all waves: completed sprint dossiers, release dossiers, past specs and audit stamps are
> frozen historical records and keep their original command names. Only forward-looking text is
> edited.

## Wave 0 — Privacy: tracked export (DONE 2026-12-22: file removed from the tree, `data/exports/*` gitignored, history kept by owner decision)

| Finding | Evidence | Why it matters |
| :-- | :-- | :-- |
| A real app export is tracked in a **public** repo | `data/exports/saranidhi_backup_2026-07-15-1034.json` (22 KB; 1 profile, 46 journal entries, 4 preferences; app v1.2.1). Added in commits `2a4ee14`, `70d047f`. `gh repo view` reports `PUBLIC`. | The steering says user data never touches developer infrastructure, and the app's guarantee is privacy by architecture. A journal export may hold birth data, location and notes. |

Options for the owner (the Operator does not rewrite history):
1. Read the file. If it is test data you accept as public, record that and add `data/exports/*.json` to `.gitignore`.
2. If it is personal: `git rm` it, add the ignore rule, and decide whether to purge history (`git filter-repo` plus a force push needs the owner's explicit go-ahead, and forks or clones keep old copies).
3. Either way, add a one-line rule to `AGENTS.md`: never commit exports.

## Wave 1 — Stale docs refresh (DONE 2026-12-22 on branch `docs/wave1-stale-docs-refresh`)

> Done: `.kiro/design.md`, `structure.md`, `product.md` refreshed against the code (schema v7, 15 modules, Practice Sync, integrated Aruḍam, Swara Clock, chronobiology, golden fixtures); `deployment.md` release flow aligned with guardrails §6 (`/release-finish`, smoke on the PR preview); `dev-setup.md`, `README.md`, `CONTRIBUTING.md` stamped; `SPRINT_TRACKER.md` current-state block replaced and its relative links repaired (they pointed at the pre-move location). The table below is the original plan.

| File | Problem | Action |
| :-- | :-- | :-- |
| `.kiro/design.md`, `.kiro/structure.md` | Stamped "as of v1.6.0" (last edited 2026-09-10); seven releases behind | Refresh from the code, or mark clearly as superseded by `docs/reference/architecture.md` |
| `.kiro/product.md` | No stamp; last edited 2026-09-10 | Refresh or point to `docs/product/product-scope.md` |
| `docs/deployment/deployment.md` (lines 119, 133, 143) | Uses the deprecated `/release-complete` in forward-looking steps | Change to `/release-finish`; add a `> Reviewed:` stamp |
| `docs/process/dev-workflow.md`, `dev-setup.md` | `dev-setup.md` has no stamp and was last edited 2026-09-07 | Re-verify against `just setup-local`; stamp |
| `README.md`, `CONTRIBUTING.md` | No freshness stamp; last edited 2026-10-03 | Re-read, stamp, link `RESUME.md` and `AGENTS.md` |
| `SPRINT_TRACKER.md` overview note (the "Next (to schedule via `/plan`)" block, written at v1.12) | Lists Practice Sync Phase 1 and the Accuracy calibration as upcoming; both have shipped | Replace with a pointer to `RESUME.md` |
| `docs/README.md` | Index lacks `RESUME.md` and the Operator checklists | Added in this PR (index rows only) |

Not touched: `SPRINT_TRACKER.md` lines containing `/sprint-finish` inside completed sprint
checklists, `PROCESS_MIGRATION.md`, `DECISION-JOURNAL.md`, `CHANGELOG.md`, `docs/process/sprints/**`,
`docs/testing/releases/**`.

## Wave 2 — Consolidate overlapping process docs (DONE 2026-12-22 on branch `docs/wave2-process-doc-consolidation`)

> Done: `AI_COLLABORATION_FRAMEWORK.md` slimmed from 471 to about 250 lines (obsolete persona seats, dedicated windows, Feature Brief template and the old feature lifecycle removed; Flows 1 and 2 left to `doctrine-flows.md`; repo family, release and CI-gate narrative, learnings and an updated doc map kept). The file stays at the root, so its 8 inbound links still resolve. `CONTRIBUTING.md` branch table, quick start and Kiro section aligned with the current conventions. `dev-workflow.md` gained the toolchain lesson. **Decision (default, no moves):** `ANTIGRAVITY_ONBOARDING.md` and `CONTRIBUTING.md` stay at the root, because the first is a unique environment checklist linked from steering and `AGENTS.md`, and the second is the public-repo convention. **Follow-up done 2026-12-22:** `docs/testing/qa-verify-agent-prompt.md` moved from the older seat model (Developer Agent = Kiro Web) to the Operator / Executor roles. The original plan follows.

Process text lives in several places: `AGENTS.md`, `.kiro/steering/collaboration-guardrails.md`,
`AI_COLLABORATION_FRAMEWORK.md`, `ANTIGRAVITY_ONBOARDING.md`, `docs/process/dev-workflow.md`,
`docs/process/doctrine-flows.md`, `docs/process/dx-commands.md`. Proposal:
- Keep `AGENTS.md` (entry), steering (rules), and `dev-workflow.md` (protocol detail).
- Reduce `AI_COLLABORATION_FRAMEWORK.md` to its unique narrative and lessons; link instead of restating the rules.
- Decide whether `ANTIGRAVITY_ONBOARDING.md` and `CONTRIBUTING.md` stay at the root or move to `docs/process/`. *(2026-12-22, owner decision: the onboarding doc moved to `docs/process/executor-onboarding.md`, tool-neutral; `CONTRIBUTING.md` stays at the root.)*
- Owner decision needed on the move: it changes inbound links and the AGENTS.md convention for the Executor.

## Wave 3 — Files and folders (owner decision per item)

| Item | Observation | Proposal |
| :-- | :-- | :-- |
| `.kiro/reports/golden-fixture-gate-investigation.md` | One-off Workflows report. Cited as the source by `golden-fixture-gate-v2/requirements.md` | Keep (it is a cited source). Add it to the specs README as provenance |
| `docs/research/accuracy-collection*/day-0N.md` | Collected calibration data, referenced by #309 | Keep. Mark as frozen data in `docs/research/README` |
| `../saranidhi-bkp` (24 MB) | Sibling folder outside this repo; a clone of this repo stopped at PR #165 (2026-09) | **DONE 2026-12-22: moved to the macOS Trash** (owner decision). Checked first: all 16 branches and the tag exist in the main clone except one commit (`be8d1054d`, media ignore patterns already on `main`); no stash; the tracked export inside is byte-identical to the blob in history; `worknotes` was a broken symlink. Empty the Trash to delete it for good. |
| `../saranidhi-ide` | A separate Kiro IDE working copy used by agent-harness Workflows | Keep. Document it in `RESUME.md` if the owner still uses it |
| `build/` (912 MB), `coverage/` | Ignored, regenerable | `flutter clean` when disk matters. No repo change |
| `.DS_Store` files | Ignored | None |

## Wave 4 — Needs its own Spec (DONE 2026-12-22 on branch `sprint/validate-docs-gate`)

- **Real `just validate-docs` script.** Implemented `scripts/validate_docs.py` +
  `scripts/validate-docs.config.json`, wired into `just validate-docs`, `scripts/validate-local.sh`
  and `.github/workflows/docs-check.yml`. Spec: `.kiro/specs/validate-docs-gate/`.

## Order of work

Wave 0 first (owner reads one file), then Wave 1, then Wave 2, with Wave 3 per item as the owner
decides. Wave 4 is planned through `/plan-start` when the owner wants it. v2.0.0 release work does
not depend on any wave except Wave 1's stamps, which `/release-update` bumps anyway.

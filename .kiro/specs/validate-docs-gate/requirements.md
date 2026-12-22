<!--
  Canonical path: ~/dev-home/personal/saranidhi/.kiro/specs/validate-docs-gate/requirements.md
  Saranidhi Kiro Spec — REQUIREMENTS (EARS acceptance criteria = Definition of Done).
  Authored by the Operator 2026-12-22; merged to main via /plan-done (merge-first) BEFORE /spec-run.
  Last verified: 2026-12-22 (main at 759c6d2).
-->
# Real validate-docs Gate — Requirements

| Property | Value |
| :--- | :--- |
| **Spec ID** | `validate-docs-gate` (= `.kiro/specs/validate-docs-gate/`) |
| **Feature** | Replace the `just validate-docs` placeholder with a scripted gate: broken links and anchors, durable-doc freshness stamps, deprecated command names. Run it on docs PRs in CI. |
| **Backlog** | `TSK-docsgate-01` (BACKLOG "Quality, CI & E2E"; Wave 4 of `docs/process/docs-cleanup-plan.md`) |
| **Status** | 🟡 Proposed (authored by Operator; executed by Antigravity / Executor) |
| **CONF** | `n/a` (non-doctrinal; no engine, l10n or UI change) |
| **Enables** | the "`just validate-docs` stays green" invariant (`collaboration-guardrails.md` §3.1) becomes executable; `/release-update` can prove stamps are bumped |
| **Executor** | Antigravity (`/spec-run validate-docs-gate`) |
| **Work class** | Sprint deliverable: tooling and CI pillar (`collaboration-guardrails.md` §3.1) |

---

## 1. Introduction
The process docs and the `/validate-docs` skill describe a docs gate, but `just validate-docs` only prints
two lines and lists files without a `Reviewed` stamp. Docs-only PRs also skip all CI (`paths-ignore` on
`docs/**`, `*.md`, `.kiro/**`), so nothing checks them before the owner merges. Link rot already exists:
a probe on `main` at 759c6d2 found 8 broken `BACKLOG.md` anchors pointing at renamed `SPRINT_TRACKER.md`
headings, and 10 durable docs with no freshness stamp. This Spec builds the gate, fixes that baseline,
and runs the gate on docs PRs.

## 0. Preconditions (preflight — verify BEFORE any change; enforced by tasks.md T0)
- **P1 — Surface:** Executor (Antigravity on the owner's Mac); `python3` available (stdlib only is used).
- **P2 — Toolchain:** `flutter 3.47.5`; `just env-doctor` green. #328, #329, #333 are on `main`.
- **P3 — Branch:** `sprint/validate-docs-gate` off up-to-date `main`; clean tree.
- **P4 — Merge-first:** this Spec is on `main` (satisfied by `/plan-done`).
- **P5 — Baseline green:** `just validate-local` green except the 4 known CloudKit macOS failures.

## 2. Current-state facts (of record — probed 2026-12-22 on `main` at 759c6d2)
- `justfile` `validate-docs` (line 79) only echoes text and lists docs lacking a `**Reviewed:**` stamp. `docs/process/dx-commands.md` line 40 and the `/validate-docs` skill describe the real gate.
- 304 tracked `*.md` files; 194 outside the frozen trees (`docs/process/sprints/**`, `docs/testing/releases/**`).
- Probe results (throwaway script, non-frozen files): 6 broken file links, all in `docs/process/templates/*.template.md` (placeholder links such as `./smoke-test.md`); 37 broken anchors, of which 29 are in `docs/research/sarakalai-workshop-knowledge.md` (it uses explicit `<a id="topic-N">` and `<a id="top">` HTML anchors, so these are false positives unless HTML ids are honoured) and 8 are real, in `BACKLOG.md` (links like `SPRINT_TRACKER.md#sprint-44--practice-sync--phase-0-...-planned` to headings now ending in "Shipped").
- 40 durable docs probed: 14 had no stamp in the first 25 lines, of which 4 are templates. Stamp values in use: `v1.13.0-web` (18), `2026-10-03` (4), `2026-12-22` (4). Latest prod tag: `v1.13.0-web`. One legacy tag without the suffix exists (`v1.10.0`); only `-web` tags count as prod releases.
- Docs-only changes do not run CI: `.github/workflows/ci.yml` and `ci-full.yml` both `paths-ignore` `docs/**`, `*.md`, `.kiro/**`.
- `scripts/` holds shell scripts only; the repo has no Python tooling today. `lefthook.yml` has Dart pre-commit hooks only.
- **Must stay UNCHANGED:** everything under `lib/`, `test/`, `web/`, `ios/`, `macos/`, `android/`; `pubspec.yaml` and `pubspec.lock`; `ci.yml` and `ci-full.yml` (the new check is a separate workflow); the frozen trees `docs/process/sprints/**` and `docs/testing/releases/**` (read by the gate, never edited); the Flutter pin.

## 3. Requirements (EARS acceptance criteria = Definition of Done)

### R1 — The script
- **R1.1** The system SHALL provide `scripts/validate_docs.py`, Python 3 standard library only (no `pip install`), runnable as `python3 scripts/validate_docs.py` from the repo root, working on Python 3.9 and later.
- **R1.2** The script SHALL read its configuration from `scripts/validate-docs.config.json` (frozen globs, exempt globs, the durable-doc list, the deprecated-name allowlist). No path list SHALL be hardcoded in the script.
- **R1.3** The script SHALL enumerate files with `git ls-files`, so untracked and ignored files are never checked.
- **R1.4** WHEN any check reports an error, THEN the script SHALL exit 1; WHEN there are only warnings, THEN it SHALL exit 0; `--strict` SHALL promote the stale-stamp warnings to errors (R4.3).
- **R1.5** The script SHALL print findings grouped by check, each as `path:line: message`, then a one-line summary (counts of files checked, errors, warnings). It SHALL make no network call and write no file.

### R2 — Link check
- **R2.1** The script SHALL verify that every relative Markdown link and image target in a non-frozen, non-exempt file resolves to an existing tracked file or directory. Links inside fenced code blocks and inline code SHALL be ignored. `http(s)`, `mailto:` and absolute-URL links SHALL be ignored.
- **R2.2** Template files (`docs/process/templates/**`) SHALL be exempt from the link check (their links are placeholders).
- **R2.3** Frozen trees SHALL be excluded from every check (audit integrity).

### R3 — Anchor check
- **R3.1** WHEN a link carries a `#fragment` and the target is a Markdown file, THEN the script SHALL verify the fragment matches a heading anchor in the target, computed with GitHub's rules (lowercase; remove characters other than letters, digits, spaces, hyphens and underscores; replace each space with a hyphen without collapsing; duplicates get `-1`, `-2` suffixes), OR an explicit HTML anchor (`<a id="x">` or `<a name="x">`) in the target. Headings inside code fences SHALL be ignored.
- **R3.2** The 29 research-corpus anchors that rely on `<a id=...>` SHALL pass; no allowlist entry SHALL be used for them.

### R4 — Freshness stamps
- **R4.1** Every file in the configured durable-doc list SHALL contain a stamp matching `> **Reviewed:** vX.Y.Z-web` or a `Last verified: YYYY-MM-DD` line; a durable doc with neither SHALL be an error. A `Last verified` date later than today SHALL be an error.
- **R4.2** The durable-doc list SHALL be the root ledgers and entry docs (`README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `RESUME.md`, `STATUS.md`, `SPRINT_TRACKER.md`, `BACKLOG.md`, `AI_COLLABORATION_FRAMEWORK.md`, `ANTIGRAVITY_ONBOARDING.md`) plus every file under `docs/` except `docs/research/**`, `docs/process/templates/**` and the frozen trees. The list lives in the config (R1.2).
- **R4.3** The script SHALL read the latest prod tag with `git tag` (the highest `vX.Y.Z-web` by semantic version). A `> **Reviewed:**` stamp older than that tag SHALL be a warning, and an error under `--strict`. A stamp newer than the latest tag SHALL be accepted (release branches bump before the tag exists).
- **R4.4** IF the repository has no `-web` tag (for example a shallow clone without tags), THEN the script SHALL print a warning that freshness could not be compared and SHALL NOT fail on that alone.

### R5 — Deprecated command names
- **R5.1** The script SHALL report an error for each use of a deprecated lifecycle name (`/start-sprint`, `/finish-sprint`, `/delegate`, `/sprint-finish`, `/project-update`, `/release-complete`) in a non-frozen file that is not on the configured allowlist.
- **R5.2** The allowlist SHALL contain only files where the old name is historical or a mapping note: `CHANGELOG.md`, `SPRINT_TRACKER.md`, `docs/process/PROCESS_MIGRATION.md`, `docs/governance/DECISION-JOURNAL.md`, `docs/process/docs-cleanup-plan.md`, `docs/process/dev-workflow.md` (mapping note), `.kiro/steering/*.md` (mapping notes) and `AGENTS.md` (mapping note). Each entry SHALL carry a reason in the config.

### R6 — Self-test
- **R6.1** `python3 scripts/validate_docs.py --selftest` SHALL build temporary fixture trees and assert: a broken link fails; a broken anchor fails; an HTML-id anchor passes; a link in a code fence is ignored; a template link is ignored; a frozen file with a broken link is ignored; a missing stamp on a durable doc fails; a stale stamp warns and fails under `--strict`; a newer-than-tag stamp passes; a deprecated name fails unless allowlisted; no tags yields the R4.4 warning only. It SHALL exit non-zero on any failed assertion.

### R7 — Wiring
- **R7.1** `just validate-docs *args` SHALL run `python3 scripts/validate_docs.py {{args}}`, so strict mode is `just validate-docs --strict`. No new recipe name is added (the verb vocabulary is fixed). The placeholder echo lines SHALL be removed.
- **R7.2** `scripts/validate-local.sh` SHALL run the self-test and the gate (non-strict) as a final step and fail `just validate-local` on a non-zero exit.
- **R7.3** A new workflow `.github/workflows/docs-check.yml` SHALL run the gate (non-strict, plus the self-test) on `pull_request` to `main` for changes to `**/*.md`, `docs/**`, `.kiro/**`, `scripts/validate_docs.py`, `scripts/validate-docs.config.json` and the workflow itself; it SHALL check out with tags fetched (R4.3) and SHALL NOT install Flutter.
- **R7.4** `ci.yml` and `ci-full.yml` SHALL NOT be modified.
- **R7.5** The `/release-update` protocol text in `docs/process/dev-workflow.md` SHALL state that `just validate-docs --strict` runs before the release docs PR is opened; `docs/process/dx-commands.md`, `.kiro/skills/validate-docs/SKILL.md` and `RESUME.md` SHALL describe the real behaviour (remove "stub" wording).

### R8 — Baseline is green on merge
- **R8.1** The PR SHALL leave `just validate-docs` at exit 0 on its own head with zero errors: the 8 `BACKLOG.md` anchors re-targeted to the current `SPRINT_TRACKER.md` headings (or the links reduced to the file path where no heading fits); a stamp added to each durable doc that lacks one (using `> **Reviewed:** v1.13.0-web` for reviewed docs, with content unchanged); no existing prose changed beyond those fixes.
- **R8.2** No file under the frozen trees SHALL change.

<!-- ───────────── STANDING CRITERIA ───────────── -->

### RT — Tamil bilingual gate
- **RT.1** `n/a`: no user-facing app string is added or changed. TG verifies zero changes under `lib/` and `lib/l10n/`.

### RC — CONF provenance
- **RC.1** `n/a`: no doctrinal change. The engine firewall applies: the diff SHALL contain zero files under `lib/features/astro_engine/`.

### RQ — Quality gates / no regression
- **RQ.1** `just validate-local` SHALL pass: `flutter analyze --fatal-infos` (zero issues), `flutter test` (green except the 4 known CloudKit macOS failures), `flutter build web`, and now the docs gate (R7.2).
- **RQ.2** Tier-2 coverage SHALL remain at least 19%; the PR's CI run (Fast, Full, Integration) and the new Docs Check job SHALL be green.
- **RQ.3** The changed-file list SHALL be limited to `design.md` §2 and SHALL contain no path under `lib/`, `test/`, `web/`, `ios/`, `macos/`, `android/`, nor `pubspec.yaml`, `pubspec.lock`, `ci.yml`, `ci-full.yml`.
- **RQ.4** The gate SHALL be proved able to fail: V2 (§4b) records a failing run on a deliberately broken scratch copy.

## 4. Out of scope (scope honesty)
- External URL checking (network), spell checking, prose or Tamil linting, stale-content detection.
- Auto-fixing or rewriting stamps (the lockstep skills do that at `/release-update`).
- A `Canonical path:` self-path check (the owner's convention is widely unmet; a later Spec may add it as a warning).
- A lefthook pre-commit hook for docs.
- Making Docs Check a required status check: that is a GitHub ruleset setting only the owner can change (see §4b V4).
- Editing the frozen trees, the research corpus content, or the sprint and release dossiers.

## 4b. Human Verification Plan (emitted by /spec-run; recorded by /verification-done)
- **V1 — Green baseline:** on the PR branch, `just validate-docs` prints a summary with 0 errors and exits 0; `python3 scripts/validate_docs.py --selftest` exits 0.
- **V2 — The gate can fail (do NOT commit):** in a scratch copy, (a) change one link in `README.md` to a missing file, (b) change one `BACKLOG.md` anchor, (c) delete the stamp from `docs/product/user-guide.md`, (d) add `/release-complete` to `docs/process/dx-commands.md`. `just validate-docs` SHALL exit 1 and name all four with `path:line`.
- **V3 — Strict mode:** in a scratch copy, set one durable doc's stamp to `v1.12.0-web`. `just validate-docs` warns and exits 0; `just validate-docs --strict` exits 1.
- **V4 — CI on a docs PR:** the PR itself touches `.md` files, so the Docs Check job runs on it; record its run URL. Then the owner decides whether to add "Docs Check" as a required check in the repository ruleset (owner action, not part of the PR).
- **VT — Tamil mode:** not applicable (no `lib/` file); confirm the diff has none.
- **VQ — gates:** `just validate-local` green except the 4 CloudKit failures, coverage at least 19%, CI green on all jobs including Docs Check.

## 4c. Evidence summary (verification-first — the 4 questions)
- **What am I accepting?** A scripted docs gate (R1 to R5) with a self-test (R6), wired into `just`, `validate-local` and a docs-only CI job (R7), with the existing baseline fixed (R8).
- **What could it affect?** `just validate-local` gains a step; docs PRs gain a CI job; `BACKLOG.md` links and several docs gain stamps. No runtime or engine behaviour changes.
- **Why should I believe it works?** V1, V2 and V3 outputs, the self-test run, the Docs Check run URL, each tagged with the commit it ran on.
- **What remains unresolved?** Whether the gate becomes a required check (owner setting). Whether the `Last verified` and `Reviewed` stamp styles should converge on one form (a later decision). The deprecated-name allowlist may need entries as docs evolve.

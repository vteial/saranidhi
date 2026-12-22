[← Back to Root](../../README.md)

# Saranidhi — Development Workflow

> **Reviewed:** v1.13.0-web · **Next review:** every release + when a protocol/gate/flow changes.

> **Vocabulary (cetana-labs family, adopted 2026-10-03).** Roles are **Operator** (Kiro) ·
> **Executor** (Antigravity) · **Human** (owner). Lifecycle commands:
> `/plan-start · /plan-done · /spec-run · /verification-done · /review-pr ·
> /release-start|finish|update` (`/sprint-start`, `/sprint-done`, `/sprint-update` retired
> 2026-12-22; the release is the container), with **merge-first** Specs
> (`.kiro/specs/<id>/`) and **phase-aware state guards**. Deprecated: `/plan`,
> `/sprint-finish`, `/delegate`. Full map + rationale:
> [`PROCESS_MIGRATION.md`](PROCESS_MIGRATION.md).

> **See also:** [`AGENTS.md`](../../AGENTS.md) and [`collaboration-guardrails.md`](../../.kiro/steering/collaboration-guardrails.md)
> — roles, handoff tiers and gates; [`repos-and-workspaces.md`](repos-and-workspaces.md) — the repo
> family; [`doctrine-flows.md`](doctrine-flows.md) — Flows 1 and 2. (`AI_COLLABORATION_FRAMEWORK.md`
> is frozen since 2026-12-22.) When a protocol or gate
> changes, update **both** docs in the same PR so they never drift.
>
> **Environment / ops DX** (`just setup-local · env-doctor · validate-local ·
> start-local · stop-local · status-local · status-staging · validate-docs`) lives
> in [`dx-commands.md`](dx-commands.md) — the Layer B half of the family vocabulary.
>
> **Executable skills:** each slash command is realized as a cetana-style skill at
> [`.kiro/skills/<name>/SKILL.md`](../../.kiro/skills/) (see its
> [`README`](../../.kiro/skills/README.md)); Kiro Specs live at
> [`.kiro/specs/<id>/`](../../.kiro/specs/) from the
> [`_template`](../../.kiro/specs/_template/) with the standing Tamil / CONF / gates
> EARS criteria baked in.

---

## Unit Development Flow (sprints retired 2026-12-22; the release is the container)

```
main ──────────────────────────────────────────────►
       \                          /
        ├── sprint/<spec-id> or fix/<topic> ┤  ← PR reviewed → merge
```

The plan for the next release is a table in `RESUME.md`. Each unit of work is one row there and one
row in `SPRINT_TRACKER.md`. The `sprint/` branch prefix stays because it drives the Vercel preview.

### Per Unit

1. **Branch:** `sprint/<spec-id>` (Spec tier) or `fix/<topic>` from `main` *(code branch — gets a Vercel preview)*
2. **Develop:** Implement the unit's deliverables
3. **Validate locally:**
   - `dart analyze` — zero issues
   - `flutter test` — all pass
   - `flutter build web` — compiles
4. **Push & PR:** One PR per unit targeting `main`
5. **Vercel Preview:** Verify UI visually on the preview URL (auto-generated for each PR)
6. **CI gates:** Analyze + Test + Coverage (≥19%) + Build Web + Integration Tests
7. **Review:** Owner verifies on Vercel preview + reviews PR on GitHub
8. **Merge:** Owner merges after visual QA + CI passes
9. **Vercel deploys:** `main` auto-deploys to [saranidhi.vercel.app](https://saranidhi.vercel.app/)
10. **Verify:** Owner confirms staging matches expectations

---

## Pre-PR Quality Gate (v1.3.0 Retrospective)

> Added after the v1.3.0 release required 3 hotfix PRs due to preventable issues.
> These checks MUST be performed before pushing any PR that adds/modifies UI widgets.

### 1. Tamil Mode Verification

**Why:** 6 of 11 hotfix issues in v1.3.0 were hardcoded English strings missed in Tamil mode.

**Rule:** Before pushing, Kiro must mentally verify (or user must visually confirm on preview):
- [ ] All `Text()` widgets in new/modified files use `l10n.*` keys (not literal strings)
- [ ] Run grep check: `grep -n "Text(" <new_file>.dart | grep -v "l10n\.\|style:\|const \|TextStyle\|emoji"` — any matches with English text > 3 chars = bug
- [ ] Duration/unit suffixes use l10n keys (e.g., `l10n.durationMinutes(n)` not `'${n}min'`)
- [ ] Paksha/state/window names use l10n keys (not hardcoded 'Ruling', 'Artha', 'Krishna')

### 2. Visual QA Before Sprint Finish

**Why:** Card styling, alignment, empty space issues only surface when a human looks at the app.

**Rule:** Before the owner merges a UI change:
- [ ] User checks Vercel preview on narrow screen (mobile viewport)
- [ ] User checks Vercel preview on wide screen (tablet/desktop)
- [ ] User opens any new bottom sheets/dialogs/modals
- [ ] User switches to Tamil and repeats all above
- [ ] New cards visually match the weight/style of existing cards

**Process:** Issues found → fixes go into the SAME PR branch (not a separate hotfix). Merge only after preview testing passes.

### 3. l10n Completeness Check

**Why:** New ARB keys were added to English but Tamil equivalents were incomplete or had wrong Unicode characters.

**Rule:** For every new key added to `app_en.arb`:
- [ ] Corresponding key exists in `app_ta.arb` with proper Tamil text
- [ ] No mixed-script characters (e.g., Kannada `ಮ` in Tamil text)
- [ ] Placeholders (`{count}`, `{name}`) match between EN and TA files

### 4. flutter analyze Clean

**Why:** Multiple CI failures from redundant arguments, unused imports, comment_references.

**Rule:** Before committing new widget files:
- [ ] No `width: 1` or `expand: false` or `initialChildSize: 0.5` (default values)
- [ ] Doc comments use backticks (`` `ClassName` ``) for cross-file references, not `[ClassName]`
- [ ] All imports are actually used; extension imports included (e.g., `pakshi_l10n.dart`)
- [ ] No `@override` on non-overridden methods

### 5. Known Flaky Tests

**Why:** Widget navigation test was un-skipped without fixing the root cause, causing CI failure.

**Rule:** A skipped test can only be un-skipped when:
- [ ] The **root cause** is resolved (not just the symptom)
- [ ] The test passes 3 consecutive CI runs on a feature branch
- [ ] If root cause is architectural → defer to dedicated test infrastructure sprint

---

## Sprint Protocols

> **Phase-aware state guards:** every command below inspects the current state —
> redundant/already-done ⇒ skip + continue; missing prerequisite or gate ⇒ alert + HOLD.
> A wrong-order command may skip busywork but can NEVER silently bypass a gate.

### `/plan-start` *(optional, implicit — any free-form topic is a plan-start)*

Opens a per-feature planning session within a sprint (brainstorm, scope, author a Spec).

1. Brainstorm with the owner (Operator — see the tool→role mapping in `collaboration-guardrails.md` §2).
2. Confirm scope + decisions; identify the corpus practice + resolved CONF each rule cites.

### `/plan-done` — authors + **merges** the Kiro Spec (merge-first)

1. Author the Kiro Spec at `.kiro/specs/<id>/`: `requirements.md` (EARS acceptance
   criteria = Definition of Done, **including the standing Tamil-bilingual + CONF-provenance
   criteria**), `design.md`, `tasks.md` (exact file/line changes, edge cases, migration
   behavior, a pre-flight = env + known-green baseline).
2. Seed the sprint dossier `docs/process/sprints/sprint-N-<slug>/` (impl-summary,
   test-summary, README index) from [`templates/`](templates/).
3. Open a **docs PR merging the Spec to `main`**. Owner merges → state `READY_TO_BUILD`.
   This is the first Human gate; it makes `/spec-run` a clean one-liner.

### `/sprint-start` — retired (2026-12-22)

The release is the container. Add the unit to the release plan table in `RESUME.md` instead.

### `/spec-run <id>` *(Executor — Antigravity, on the owner's Mac)*

The **implement** phase. One-liner: the owner supplies only the spec id.

1. Sync `main`, read the merged Spec, silent preflight, self-create the branch the Spec names.
2. Implement `tasks.md` in order; self-validate against the EARS DoD.
3. Run the local suite **GREEN before the PR** — `dart analyze --fatal-infos` +
   `flutter test` + `flutter build web` (green except the 4 known CloudKit macOS failures).
   CI-only is NOT sufficient (v1.2.1 lesson).
4. Fill `implementation-summary.md` + `test-summary.md` in the dossier; **open the PR**;
   emit the Human Verification Plan; **STOP**. Never merges, never tags.

### `/verification-done` *(Executor)*

After the owner (or QA-Verify) exercises the feature on the preview: record the
Verification Log in the dossier `REPORT`/test-summary → state `IN_REVIEW`. Fixes ride the
**same PR** (Single-PR rule), never a separate hotfix branch.

### `/review-pr <PR>` — the human gate

Operator surfaces the checklist; **owner decides**.

1. Fetch the **REAL DIFF** (never trust the summary).
2. Verify: required CI green (`ci.yml` **and** `ci-full.yml` — analyze + full tests +
   ≥19% coverage + Integration Tests (Web)); EARS DoD per-criterion; Tamil-mode eyeball;
   verification record present; any source-derived doctrinal value cross-verified against
   the corpus (read-only Antigravity check).
3. Recommend; **owner squash-merges** (Kiro never merges/tags). Changes requested ⇒ iterate on the same PR.

### Close-out (owner decision 2026-12-22: it rides the build PR)

The build PR itself carries the close-out, so there is no separate close-out PR per unit:
- `CHANGELOG.md` `[Unreleased]` entry;
- root `SPRINT_TRACKER.md` row set to ✅ Done (this PR);
- the `BACKLOG.md` row closed;
- any doc the change makes stale: `docs/product/user-guide.md`, the release smoke scenarios
  (`docs/testing/releases/vX.Y.Z/smoke-test.md`), `docs/reference/architecture.md`,
  `docs/testing/testing-plan.md`, `.kiro/steering/saranidhi-spec.md`.

The Operator checks these in `/review-pr`. Anything missed goes into the next batched docs PR.

### Batched tidy (owner decision 2026-12-22, from Arivagam Lab)

Leftovers a build PR did not carry (a tracker or backlog fix, a `RESUME.md` refresh, a Decision
Journal entry, a link fix) go into **one docs-only tidy PR**, not one PR per merge:
- Cut it after **2 to 3 merges** or at the **end of a working session**, whichever comes first.
- Cut it **sooner** when the next brief or review depends on a fact the merges changed.
- Branch `docs/tidy-<first>-<last>` (for example `docs/tidy-337-339`); `just validate-docs` green;
  the owner merges it like any PR. While a tidy PR is open, add further leftovers to it.
- Never delete a merged branch before reading its PR live as `MERGED`.

### `/sprint-done` — retired (2026-12-22)

There is no sprint container to close. Close-out rides the build PR; leftovers go into the batched tidy.

### `/sprint-update` — retired (2026-12-22)

Its per-unit jobs moved into the build PR (above). `STATUS.md` and the portfolio refresh moved to
`/release-update`. The valuation and evaluation reports it used to update are frozen.

---

### `/spec-run <id>` — Operator→Executor handoff (replaces the old `/delegate`)

**The confirmed stable division of labor** (first exercised in Sprint 37, PR #167; now
cetana-family vocabulary):

1. **The Operator authored + merged the Kiro Spec at `/plan-done`** — so by the
   time `/spec-run` runs, `.kiro/specs/<id>/` is already on `main` (merge-first). The
   dossier folder `docs/process/sprints/sprint-N-<slug>/` carries the human-readable
   impl/test summaries + README index. The Operator→Executor handoff is a **one-liner:
   the spec id** (because the Operator surface **cannot run `flutter test`/`analyze` locally**
   and must not ship correctness-critical code blind on CI alone).
2. **The Executor** (primary: Antigravity IDE on the owner's Mac — see the §2 mapping) implements it, runs local `flutter analyze` +
   `flutter test` **GREEN before opening the PR** (v1.2.1 lesson), fills in
   `implementation-summary.md` (what was built, deviations, source-derived values flagged
   for review) and `test-summary.md` (results vs the 4-CloudKit baseline), and **opens the PR**.
3. **Operator reviews the PR** (`/review-pr`) against the spec + doctrine + migration
   correctness — fetching the real diff, not the summary. Any source-derived value the spec
   flagged for owner review is **cross-verified via a read-only Antigravity source check**
   before merge (Sprint 37: the name-initial waning 5-cycle, verified exact against the
   workshop transcript + master's book).
4. **Owner merges** (sole merge authority; Kiro never merges/tags). Then the Operator runs
   `/sprint-update` and finalizes the dossier `README.md` (links spec → impl → test → PR → release).

> **Sprint dossier convention:** transactional per-sprint docs (impl summary, test summary,
> index) live in `docs/process/sprints/sprint-N-<slug>/`; the **Kiro Spec** (the contract)
> lives in `.kiro/specs/<id>/`. Durable/cumulative docs (root `SPRINT_TRACKER.md`,
> `BACKLOG.md`, this workflow) stay put. Sprint 37 is the worked example.

Rules: delegated work is on its own branch; only files in the spec's scope; **no
lint-loosening to force analyze-clean** (verify `analysis_options.yaml` isn't weakened);
macOS local baseline = "green except the 4 known CloudKit tests." A delegated agent must
complete the WHOLE handoff — **open the PR** (do not just push a branch and stop), fill the
dossier, record the real result, honor scope/no-fallback/secret rules — while never
merging/tagging (Sprint 46 lesson).

> **Sprint 37 retrospective (first run):** the process worked cleanly — one review-flagged
> item (the name-swap cycle) was caught by the spec as "derive-from-source → owner-review",
> verified via Antigravity against primary sources, and confirmed exact. Keep flagging
> source-derived tables in the spec for explicit verification.

**(Historical)** — the old `/delegate` is superseded by this `/spec-run` Executor model.
Google Jules is **no longer retired**: as of 2026-10-03 it is an **on-demand Executor for
special-case / autonomous runs** (see the tool→role mapping in `collaboration-guardrails.md` §2).

---

### `/hotfix`

Quick-fix protocol for defects found after merge.

1. Create branch from `main` (`fix/sprintN-<topic>`)
2. Implement fix
3. Validate: `flutter analyze --fatal-infos` + `flutter test`
4. Commit with `fix(sprintN): <description>`
5. Push, create PR, merge
6. In the same PR: a `CHANGELOG.md` "Fixed" entry and the `BACKLOG.md` defect row closed

---

### `/release`

Three-phase production promotion with smoke test quality gate.

#### Phase 1: `/release-start`

> **Release freeze (owner decision 2026-12-22, from Nidhi Seermai):** from the moment `/release-start`
> opens the release PR until the owner pushes the `vX.Y.Z-web` tag, **nothing merges to `main` except
> fixes for that release on the release branch.** This covers every PR, docs-only included. Other PRs
> may be opened and reviewed but wait; the Operator says so when it writes a brief or a review during
> a freeze. `RESUME.md` states when a freeze is on.

Prepares the smoke test execution.

1. Kiro creates branch `release/vX.Y.Z` from `main`
2. **Bumps `version:` in `pubspec.yaml` and `AppConstants.appVersion` in `lib/core/utils/app_constants.dart`** to match the release (e.g., `1.13.0+1` / `1.13.0`)
   - This ensures the About card (via `package_info_plus`) and the What's New startup gate show the correct version on the **PR's Vercel preview** (where the smoke test runs) AND in production
3. **Assembles the release dossier** at `docs/testing/releases/vX.Y.Z/` (one folder per rich release — mirrors the sprint-dossier convention). See the [**Release dossier convention**](#release-dossier-convention) below for layout. Populate:
   - `docs/testing/releases/vX.Y.Z/smoke-test.md` — plan + results template (relocated from the sprint dossier if the scenarios were authored there)
     - **Scope the smoke tier deliberately** — full matrix (feature/schema change) vs. targeted patch (a handful of changed-behavior scenarios + core regression + EN/TA) vs. CI-only + eyeball (trivial l10n/string hotfix, e.g. v1.8.1 / v1.11.1). ⚠️ **The smoke gate is ~2h of human time *per release* even for a light patch** (only ~30 min of that verifies what changed; the rest — pre-flight ~33 min, onboarding + owner-guard/bilingual regression, finalization — is fixed overhead). See the [**Release Effort Reference**](../testing/smoke-test-results.md#release-effort-reference--the-smoke-gate-is-mostly-fixed-cost-per-release) → this is why small polish items should be **batched**, and why a one-line fix is not a one-line release. Weigh this at `/plan` before spinning a separate patch cycle.
   - **`docs/testing/releases/vX.Y.Z/release-notes.md`** from [`templates/release-notes.template.md`](templates/release-notes.template.md) — the permanent record of the GitHub Release (tag / target / title / body). Finalized at `/release-update`; it is the exact text the owner pastes into the GitHub Release UI, so the release stays auditable and reproducible.
   - **`docs/testing/releases/vX.Y.Z/docs-audit.md`** from [`templates/docs-audit.template.md`](templates/docs-audit.template.md) — the owner-run docs-freshness gate (ticked during release verification).
   - *(optional)* `qa-verify-prompt.md` — the version-filled QA-Verify agent prompt, if a per-release copy is useful.
4. Creates PR targeting `main`
5. **Records the Vercel preview access details for QA-Verify.** The Vercel Deployment Protection SSO wall blocks headless agents (Antigravity QA-Verify) from reaching the PR preview. The permanent bypass is **Protection Bypass for Automation**: read `VERCEL_AUTOMATION_BYPASS_SECRET` from the local `.env` (gitignored — never commit it) and give QA-Verify the preview URL with the bypass query params appended:
   `<preview-url>?x-vercel-protection-bypass=<secret>&x-vercel-set-bypass-cookie=true`
   This lets the automated smoke run reach the release-branch preview without a human clicking through SSO.
   - **Fully pre-fill the QA-Verify prompt at `/release-start` — no manual steps left for the owner.** The preview URL is deterministic (standard Vercel format `saranidhi-git-<branch-slug>-eialarasus-projects.vercel.app`; `release/vX.Y.Z` → slug `release-vXYZ0`, dots dropped) and the **release PR number is known the moment the PR is opened** — so Kiro fills BOTH the URL **and** the PR number into `qa-verify-prompt.md` at `/release-start`. The owner's handoff to Antigravity is then a **one-liner pointing at the filled prompt file** — never "grab the URL" or "fill the PR #". (Established v1.9.0; the PR-# auto-fill added after v1.10.0.)
6. **User (or QA-Verify) executes the smoke test on the PR's Vercel _preview_ deployment** (the `vercel[bot]` comment on the PR) — **NOT** staging. Staging (`saranidhi-staging.vercel.app`) deploys from `main`, so the release branch's version bump + changes are not on staging until the PR is merged; the pre-merge gate must run on the preview, which is built from the release-branch head and correctly shows the new version. *(This matches the release-lifecycle in [`AI_COLLABORATION_FRAMEWORK.md`](../../AI_COLLABORATION_FRAMEWORK.md) §2.1 — "QA-Verify on release-branch preview".)*
7. User commits results (Pass/Fail + Notes) to the same branch
8. User reviews and merges PR → smoke test results + version bump now on `main` (staging then also reflects the new version as a post-merge confirmation)

#### Phase 2: `/release-finish`

Promotes to production after smoke test passes.

1. Kiro validates the smoke test PR is merged to `main`
2. Kiro creates PR from `main` → `prod` with release notes (mirroring `docs/testing/releases/vX.Y.Z/release-notes.md`):
   - **What's New** — features added since last release
   - **Fixes** — bugs resolved
   - **Known Issues** — anything still pending
   - **Sprint(s)** — which sprints are included
3. User reviews the release PR (final sanity check)
4. User merges → Vercel auto-deploys `prod` to `saranidhi.vercel.app`
5. User creates **GitHub Release** from UI:
   - Tag: `vX.Y.Z-web`
   - Target: `prod` branch
   - Release notes: same as PR body
   - Publish

#### Phase 3: `/release-update`

Post-release documentation closure (light touch-up).

1. Kiro creates branch from `main` (`docs/release-vX.Y.Z-update`)
2. Update:
   - `docs/testing/releases/vX.Y.Z/release-notes.md` — **finalize** the release-notes doc to match exactly what the owner published (tag / target / title / body), so it is the permanent, auditable record of the release
   - `docs/testing/smoke-test-results.md` — add the version row (✅ PASS, date, scenarios)
   - `CHANGELOG.md` — set release date (remove "Pending")
   - root `STATUS.md` — refresh the 35-line executive summary, then regenerate the portfolio (`python3 _my_works/portfolio/generate.py`, skipped if the symlink is absent)
   - `RESUME.md` — new prod version and the next milestone
   - `SPRINT_TRACKER.md` (root) — flip the sprint's overview row to ✅ 🚀 and refresh the "Current state" note to the new prod version
   - **`README.md` — refresh the "Current Status" block** (Production version, Sprints Delivered, Total PRs, Latest, Next). *(Mandatory — the README is the most stakeholder-visible doc; it drifted at v1.6.0→v1.7.0 because it wasn't on this checklist.)*
3. Run `just validate-docs --strict` (must exit 0 with zero errors or stale stamps)
4. Commit, push, create docs-only PR
5. **User reviews and merges**

**Rules:**
- Kiro NEVER pushes to `main` or `prod` directly
- Kiro NEVER creates tags — user does via GitHub Release UI
- If smoke test has failures → hotfix PR first → re-test → then `/release-finish`
- All smoke test results must show PASS before `/release-finish` is issued

**Versioning:**
- `vX.Y.Z-web` where:
  - **X** = major (breaking changes, new layers)
  - **Y** = minor (new sprint features)
  - **Z** = patch (hotfixes, minor tweaks)

#### Release dossier convention

> Each *rich* release gets its own folder `docs/testing/releases/vX.Y.Z/` — mirroring the
> sprint-dossier convention — so a release is auditable by opening one folder. Files (the
> version lives in the folder name, so filenames drop the `-vX.Y.Z` suffix):
>
> | File | Purpose | Created |
> | --- | --- | --- |
> | `smoke-test.md` | Scenario plan + executed results (✅/❌ + notes) | `/release-start` |
> | `release-notes.md` | The permanent, auditable GitHub Release text (tag/target/title/body) | `/release-start`, finalized `/release-update` |
> | `docs-audit.md` | Owner-run docs-freshness gate, ticked during verification | `/release-start` |
> | `qa-verify-prompt.md` *(optional)* | Version-filled QA-Verify agent prompt | `/release-start` |
>
> **Scope:** only *rich* releases (a full sprint of features with a real smoke matrix and
> release notes) get a folder — e.g. `v1.7.0/`, `v1.8.0/`. **Light hotfix releases** (cosmetic
> / l10n-only, gated by CI + eyeball rather than a full smoke matrix — e.g. v1.8.1) do **not**
> get a folder; they are recorded via the `CHANGELOG.md` entry + a row in
> [`smoke-test-results.md`](../testing/smoke-test-results.md). **Legacy releases** (v1.0.0–v1.6.0)
> stay as flat `smoke-test-vX.Y.Z.md` files in `docs/testing/releases/` — closed history is not
> retro-migrated. v1.7.0 / v1.8.0 are the worked examples of the folder layout.

#### Automated Smoke Suite (`saranidhi-e2e`)

Starting in Sprint 46, web E2E smoke scenarios (S1–S6: onboarding import, in-place refresh, export filename, onboarding happy-path, merge/owner-guard regression, bilingual intro/dialog) are automated via Playwright/TypeScript in the dedicated repository [`vteial/saranidhi-e2e`](https://github.com/vteial/saranidhi-e2e).

- **Execution:** Trigger on-demand via `.github/workflows/e2e.yml` (`workflow_dispatch`) against preview or staging deployments with `VERCEL_AUTOMATION_BYPASS_SECRET`, or locally via `pnpm test`.
- **Runtime:** Measured wall-clock runtime is ~1.4 minutes (compared to ~1h48m manual baseline).
- **Gate Scope:** Automated smoke covers scripted regression scenarios; human visual/UX/Tamil verification remains the final gate before production promotion.

---

## QA Sign-off Gate — CI green, not just the preview

> Moved here on 2026-12-22 from the frozen `AI_COLLABORATION_FRAMEWORK.md` §4 (text unchanged).

> **A green Vercel preview is NOT sign-off.** Before merging any release or
> promotion PR, confirm the required CI checks are green:
> - On a PR to `main`: **"Analyze, Fast Tests & Build"** (`ci.yml`) **and**
>   **"Full Test Suite + Coverage"** + **"Integration Tests (Web)"**
>   (`ci-full.yml`) — the full suite now runs on PRs into `main`, not only at
>   merge-to-main / prod promotion, so widget tests, the coverage gate, and
>   integration tests all gate pre-merge.
> - On `main → prod`: the same **"Full Test Suite + Coverage"** + **"Integration
>   Tests (Web)"** checks (heavier `ci-full.yml`).
>
> **"Integration Tests (Web)" is now a trustworthy REQUIRED gate.** Sprint 36
> (v1.6.0) removed the job's `continue-on-error` and added a bounded ChromeDriver
> readiness poll, so it no longer shows red for information — it blocks like every
> other required check. "CI green" therefore means *all **required** checks green*.
>
> *v1.5.0 proof: a literal `\n` syntax error and an 18%-vs-19% coverage shortfall
> both passed the Vercel preview but failed CI; stale integration tests only
> surfaced on the `main → prod` trigger. The preview alone would have shipped a
> broken build.*
>
> *v1.6.0 proof: `ci-full` only ran at merge-to-main, so PRs that were green on CI
> Fast (which omits widget tests + coverage) still reddened `main` after merge — a
> real About-card `RenderFlex` overflow and a real-DB widget-test crash surfaced
> only in the full suite. The fix was to run `ci-full` on PRs into `main` so the
> full gate is pre-merge, not post-merge.*

## Bug Found During QA-Verify — feedback loop

> Moved here on 2026-12-22 from the frozen `AI_COLLABORATION_FRAMEWORK.md` §5 (text unchanged).

When QA-Verify finds a bug during smoke testing:

1. **Log it** in `docs/testing/releases/vX.Y.Z/smoke-test.md` — scenario, expected vs. actual, and (if known) root cause.
2. **The Executor fixes it on the same branch (Single-PR rule)** (the sprint or release/PR branch) as a **new commit — never `git --amend` after a CI failure.**
3. **QA re-verifies the specific failed scenario** (targeted, not a full re-run) on the updated build.
4. Only then proceed.

*v1.5.0 proof: the `rootNavigator` nav-bar fix was applied on the release branch and re-verified via a targeted J/M scenario pass on commit `969bb4f`.*

---

## Rollback Strategies

### If Issues Found After Merge

| Severity | Strategy | How |
|----------|----------|-----|
| **Minor bug** | Fix Forward | New branch → fix → PR → merge (fastest) |
| **Broken build / app crash** | Revert PR | GitHub PR page → "Revert" button → merge revert PR |
| **Data issue / schema problem** | Revert + Hotfix | Revert first, then fix in separate branch |

### Revert PR (GitHub UI — One Click)

1. Go to the merged PR on GitHub
2. Scroll to bottom → click **"Revert"**
3. GitHub creates a new PR that undoes all changes
4. Merge the revert PR → `main` returns to pre-merge state
5. Vercel auto-deploys the reverted `main`

### Revert via CLI

```bash
git revert <merge-commit-sha> -m 1
git push origin main
```

### Rules

- **Never force-push `main`** — keep history clean and traceable
- **Never use `git reset --hard` on `main`** — use revert instead
- Reverts are safe: they create a new commit, preserving full history

---

## CI/CD Pipeline

### Two-Tier Test Strategy

| Tier | Trigger | Tests | Goal | Time |
|------|---------|-------|------|------|
| **Tier 1 (Fast)** | Every PR to `main` | Domain + providers (pure Dart) | Catch logic regressions fast | ~30s |
| **Tier 2 (Full)** | PR to `main` + merge to `main` | All tests + widget + integration + coverage | Full confidence before staging | ~90s |

**Tier 1 directories (ci.yml — PR builds):**
- `test/features/astro_engine/` — All Vedic calculators
- `test/features/breath_journal/` — Alignment, micro-advice
- `test/features/cloud_backup/` — Sync, mapper, metadata
- `test/features/streaks/` — Streak, trend, ribbon calculators
- `test/features/ai_wisdom/` — Wisdom engine, rules, fallback
- `test/features/notifications/` — Notification scheduler
- `test/features/onboarding/` — Onboarding state, nakshatra mapping
- `test/features/providers/` — Dashboard data, locale, theme, timer

**Tier 2 additions (ci-full.yml — PRs to main + merge to main):**
- `test/features/widgets/` — All widget render tests (BirthBirdCard, RahuKaalCard, etc.)
- `test/widget_test.dart` — Full app navigation test
- `integration_test/` — End-to-end user flows (headless Chrome)
- Coverage threshold enforcement (≥ 19%)

### On Every PR to `main` (ci.yml)

| Step | Command | Gate |
|------|---------|------|
| Analyze | `dart analyze --fatal-infos` | Must pass (zero issues) |
| Tier 1 Tests | `flutter test test/features/{domain dirs}` | Must pass (all green) |
| Build Web | `flutter build web` | Must compile |

### On PRs to `main` + Merge to `main` (ci-full.yml)

Runs on pull requests targeting `main` (pre-merge gate) as well as on merge to `main`.

| Step | Command | Gate |
|------|---------|------|
| Analyze | `dart analyze --fatal-infos` | Must pass (zero issues) |
| All Tests | `flutter test --coverage` | Must pass (all green) |
| Coverage Check | Parse `lcov.info` | Must be ≥ 19% |
| Build Web | `flutter build web` | Must compile |
| Integration Tests | `flutter drive` (headless Chrome) | Must pass |

### On Merge to `main`

- Vercel auto-deploys to [saranidhi.vercel.app](https://saranidhi.vercel.app/)

### On Merge to `prod` (Future — Sprint 10)

- Cloudflare Pages production deployment
- App Store / Play Store builds (manual trigger)

---

## Deployment Architecture

| Environment | Branch | Platform | URL | Auto-Deploy | Data |
|-------------|--------|----------|-----|-------------|------|
| Production | `prod` | Vercel | [saranidhi.vercel.app](https://saranidhi.vercel.app) | On `/release` PR merge | Existing |
| Staging | `main` | Vercel (2nd project) | [saranidhi-staging.vercel.app](https://saranidhi-staging.vercel.app) | On merge to main (**preview branch-tracking OFF**) | Existing |
| Preview | **code** branches (`sprint/*`, `release/*`, `fix/*`) | Vercel (prod project) | Auto-generated per PR | On PR open/update; **`docs/*` + `plan/*` excluded** | Fresh |
| Production iOS | `main` | App Store | — | Manual |
| Production Android | `main` | Play Store | — | Manual |

> **Deployment budget (Vercel Hobby 100/day).** A skipped `ignoreCommand` build **still
> counts** as a deployment, and the repo is connected to **two** Vercel projects — so
> docs-heavy release days can trip the cap. Mitigation (see
> [`deployment.md` → Deployment Budget](../deployment/deployment.md#deployment-budget--quota-strategy)):
> `vercel.json`'s `git.deploymentEnabled` denies `docs/**` + `plan/**` on the prod project,
> and the staging project's preview **Branch Tracking is OFF** (deploys only `main`). Net:
> docs/plan pushes = 0 deployments; code-branch pushes = 1. **Keep the deny-list in sync with
> the branch-naming convention below.**

**Branch-naming convention (drives the deploy allowlist):**
- **Code branches** (get a preview): `sprint/*`, `release/*`, `fix/*`.
- **Docs/planning branches** (no deploy): `docs/*`, `plan/*`.

### Known Limitations (Current)

- **Coverage gate:** Set to 19% (lowered from 25% to 20% in Sprint 14 — UI-heavy sprint — then raised 18→19 in Sprint 36). Domain layer is ~95% covered; UI/presentation layer brings blended average to ~24%. Will increase as widget test coverage improves.
- **UI verification:** Always verify on Vercel preview before merging UI changes. Never merge UI blind.
- **Settings navigation:** Settings is a pushed route (gear icon in top-right), not a bottom nav tab. Bottom nav has 4 tabs: Home, Journal, Oracle, Analytics.

---

## Branch Naming

| Type | Pattern | Example | Vercel preview |
|------|---------|---------|----------------|
| Sprint feature | `sprint/sprintX-topic` | `sprint/sprint2-astro-engine` | ✅ yes |
| Bug fix | `fix/sprintX-topic` | `fix/sprint2-sunrise-edge-case` | ✅ yes |
| Release | `release/vX.Y.Z` | `release/v1.13.0` | ✅ yes |
| Maintenance | `chore/sprintX-topic` | `chore/sprint1-update-deps` | ❌ no |
| Docs / planning | `docs/*`, `plan/*` | `docs/sprintN-update` | ❌ no (deny-list) |

> **Code branches** (`sprint/*`, `release/*`, `fix/*`) get a Vercel preview; **`docs/*` +
> `plan/*`** are on the `vercel.json` deny-list (zero deploy quota). This matches
> `collaboration-guardrails.md` §8 and the Deployment Architecture table above. *(Historical
> note: pre-migration docs used `feature/sprintX`, which is NOT on the Vercel allowlist and
> would not have produced a preview — corrected to `sprint/*` in the cetana-family migration.)*

---

## Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(scope): <short description>

[optional body]
```

| Type | Use For |
|------|---------|
| `feat` | New feature or capability |
| `fix` | Bug fix |
| `chore` | Maintenance, config, dependencies |
| `refactor` | Code restructuring (no behavior change) |
| `test` | Adding or updating tests |
| `docs` | Documentation only |
| `ci` | CI/CD configuration changes |

---

## Quality Gates (Must Pass Before Merge)

| Gate | Criteria | Enforcement |
|------|----------|-------------|
| Code Analysis | `dart analyze` — zero warnings/errors | CI Fast (blocking) |
| Tier 1 Tests | Domain + provider tests — all pass | CI Fast (blocking) |
| Build | `flutter build web` compiles | CI Fast (blocking) |
| Tier 2 Tests | Widget + integration tests — all pass | CI Full (PR to main + on merge) |
| Coverage | ≥ 19% line coverage | CI Full (PR to main + on merge) |
| Documentation | Sprint tracker updated | PR review |
| Review | PR reviewed by owner | GitHub branch protection |

---

## Verification Checklist (After Merge)

- [ ] CI passed on `main` branch
- [ ] Vercel deployment succeeded at saranidhi.vercel.app
- [ ] App navigates correctly (Home, Journal, Analytics — Settings via gear icon)
- [ ] No console errors in browser DevTools (source map 404s are acceptable)
- [ ] New features render as expected
- [ ] Sprint tracker updated with ✅

---

## Lessons Learned / Gotchas

### How learnings are kept (moved from the frozen framework §8 on 2026-12-22)

The reason this collaboration *matures* rather than repeating mistakes is a
persistent memory of decisions and lessons, kept outside of chat history.

**What to capture:**
- **Decisions & rationale** (e.g., "birth bird is permanent, derived from birth Paksha").
- **Protocol/process changes** (e.g., "version bump is the first commit of `/release-start`").
- **Gotchas & failure lessons** (e.g., "green Vercel preview ≠ green CI"; "drift `addColumn` needs an existence check").
- **Deferred items & reasons** (so they resurface in `/plan-start`).

**How (Saranidhi-specific mechanism):**
- **Cross-project preferences / decisions / gotchas** → **Kiro learnings** (durable, recalled every session).
- **Repository-specific conventions/rules** → `.kiro/steering/` in the repo, or the relevant `docs/` file.

**When:** at the moment a decision is confirmed or a lesson is learned — not batched later. The agent that surfaces it writes it; the Human confirms non-obvious ones.

### Lessons

> Captured from production incidents and CI failures. Refer to these before making similar changes.

### DB Migrations (v1.2.1 hotfix — PR #81)

**Problem:** `Drift.m.addColumn()` throws "duplicate column name" if the column was already in the table definition before the schema version was bumped.

**Rule:** Always wrap `addColumn()` in try-catch, OR use `PRAGMA table_info()` to check column existence before ALTER TABLE. Never add a column to the schema definition without simultaneously bumping the schema version in the same PR.

### CI Scope Expansion (PRs #81–#93)

**Problem:** Adding `pull_request: [prod]` to `ci-full.yml` exposed 3 pre-existing test failures (widget test, integration test) that were never caught.

**Rule:** Before expanding CI triggers, run the full test suite via `workflow_dispatch` and confirm green. Fix failures FIRST, then add new triggers.

### Flutter Widget Tests + Stream Providers

**Problem:** `pumpAndSettle()` times out (10s default) when providers are overridden with `Stream.value(...)` because streams keep the Flutter scheduler permanently active.

**Rule:** Use `pump()` + `pump(Duration(seconds: 1))` for navigation steps in tests that use stream-based provider overrides. Only use `pumpAndSettle()` for the initial app load. Skip navigation tests if the stream issue can't be resolved (deferred to Sprint 29).

### Integration Tests Must Match UI

**Problem:** IntroScreen was added in Sprint 23 but integration_test/app_test.dart still expected OnboardingScreen text.

**Rule:** Every sprint that changes onboarding, navigation flow, or screen titles MUST update `integration_test/app_test.dart` and `test/widget_test.dart` in the same PR.

### Release Protocol — Never Skip main→prod

**Problem:** During v1.2.1 release, the `main→prod` PR was incorrectly skipped because `prod` branch wasn't visible in a shallow clone.

**Rule:** The `prod` branch ALWAYS exists. Vercel production deploys from `prod`, staging from `main`. The `/release-finish` protocol MUST create a PR from `main` → `prod`. Never assume it doesn't exist.

### Release Protocol — Always Bump pubspec.yaml Version (v1.3.0 — PR #111)

**Problem:** v1.3.0 was deployed to production but the About card showed `v1.2.1 (1)` because `pubspec.yaml` version was never bumped during the release cycle.

**Rule:** The `/release-start` protocol MUST bump `version:` in `pubspec.yaml` as the **first step** on the release branch (before smoke test). This ensures the version is correct in staging preview testing AND production. Never ship a release where `pubspec.yaml` doesn't match the release tag.

### DB Migration Existence-Check Helper (Sprint 36)

**Problem:** Each `onUpgrade` step hand-rolled its own existence check (a raw `PRAGMA table_info()` loop for columns, a `sqlite_master` query for tables) before running `addColumn`/`createTable`. The checks drifted apart in style, were easy to omit, and an omitted guard re-introduces the v1.2.1 "duplicate column name" failure class whenever a migration re-runs on a DB that already has the object.

**Rule:** Use the shared helpers in `lib/database/migration_helpers.dart` - `tableExists(db, name)` (backed by `sqlite_master`) and `columnExists(db, table, column)` (backed by `PRAGMA table_info`), where `db` is the `GeneratedDatabase` (pass `this` from inside `onUpgrade`) - for every existence check in `onUpgrade`. The `from < 3` (is_pinned column), `from < 4` (prasanam_history table), and `from < 5` (somatic_intervention_logs table) steps in `app_database.dart` are refactored onto them; new migrations MUST guard through the same helpers rather than adding ad-hoc `PRAGMA`/`sqlite_master` code. The helpers are unit-tested against an in-memory Drift DB (`test/database/migration_helpers_test.dart`), so the guard behavior itself is covered.

### CI Fast ≠ CI Full — Run the Full Suite Pre-Merge (v1.6.0)

**Problem:** `ci-full.yml` only ran at merge-to-main, so PRs green on CI Fast (which omits widget tests + coverage) still reddened `main` after merge — a real About-card `RenderFlex` overflow and a real-DB widget-test crash surfaced only in the full suite.

**Rule:** `ci-full` now also runs on PRs into `main`, so the full gate (widget tests + coverage + integration tests) runs pre-merge. The pre-merge gate must run the same suite that runs at merge, or green PRs can still break `main`.

### Integration Test Fix + Re-gate (Sprint 36)

**Problem:** The web integration job (`ci-full.yml`) started ChromeDriver on `:4444` with a bare `sleep 2` before running `flutter drive`, and the intermittent `ConnectionClosedException` on onboarding launch was a ChromeDriver startup/readiness race, not a real app failure. The job carried `continue-on-error: true`, so `Integration Tests (Web)` was not actually gating. Test assertions had also drifted from the current UI (asserting async card content such as `"Last 7 Days"` / `"3 days"` that only appears after a provider resolves).

**Rules:**
- Replace the bare `sleep` with a bounded ChromeDriver readiness poll: `curl` `localhost:4444/status` in a short loop (up to ~30s) and only proceed once it reports ready. This removes the startup race behind `ConnectionClosedException`.
- Keep integration/widget assertions in sync with the current UI, and assert on **stable app-shell elements** that are always present (`"Saranidhi"`, `"Today"`, `"Explore"`) rather than async card content that depends on a provider having resolved.
- **NEVER** use `pumpAndSettle()` with stream-based provider overrides - it times out because the stream keeps the scheduler active. Use `pump()` + `pump(Duration(seconds: 1))` for navigation steps (see the widget-test gotcha above).
- `continue-on-error` was removed from the integration-test job, so `Integration Tests (Web)` is a real, trustworthy gate again. Do not re-add it to paper over a flake; fix the underlying readiness/assertion issue instead.

### Alignment Tests Must Derive Expected Flow From NostrilPattern (Sprint 36)

**Problem:** Three `alignment_checker_test.dart` tests hardcoded a Solar/Lunar `expectedFlow` for a fixed date (April 2, 2025) and were date-dependent flaky. `AlignmentChecker.check` computes `expectedFlow` via `NostrilPattern.expectedFlowForYama(yama)` with NO date argument, so `NostrilPattern` falls back to `DateTime.now()`. The test's `time` argument only selects sunrise/sunset and which yama the clock lands in; it does not drive `expectedFlow`. The hardcoded expectations only held when the CI run date's tithi started Solar, so the suite failed on runs whose current tithi started Lunar. Choosing a different fixed date does not help because the fixed date has zero effect on `expectedFlow`.

**Rule:** Alignment tests MUST derive their expected flow from `NostrilPattern.expectedFlowForYama(...)` called the same way production does (no date argument), then assert the relationship (aligned when actual matches, mis-aligned when actual is the opposite, and Yama 2 always the opposite of Yama 1). Never hardcode `BreathFlow.solar`/`BreathFlow.lunar` as the expected value for a fixed calendar date.

---

[← Back to Root](../../README.md)


### Floating Toolchain Breaks CI and the Release Build (2026-12-22)

CI (`flutter-action` with `channel: stable`) and `scripts/vercel_build.sh` (`git clone -b stable`) resolved dependencies fresh against a floating Flutter, with `pubspec.lock` gitignored. Stable moved to Dart 3.14.4 and `flutter pub get` failed. Docs-only merges skip CI, so the break stayed hidden for two months until a non-docs PR ran. **Rule:** pin the Flutter version in all three places (3.47.5), commit `pubspec.lock`, and run `flutter pub get --enforce-lockfile` in CI and Vercel. Bump the pin and the lock together. Plan: [`toolchain-lockfile-plan.md`](toolchain-lockfile-plan.md).

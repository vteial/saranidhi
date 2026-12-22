<!-- Canonical path: ~/dev-home/personal/saranidhi/docs/governance/DECISION-JOURNAL.md · Last verified: 2026-10-03 (v1.13.0-web) -->
> **Reviewed:** v1.13.0-web

# Decision Journal — Saranidhi (`PRJ-001`)

> **Purpose.** This journal records *how* key decisions were reached — the problem, the
> options weighed, the trade-offs, and the rationale — not just what shipped. `CHANGELOG.md`
> records *what*; the Kiro Specs record the *formal contract*; this journal records the
> ***thinking***. Entries are curated (signal, not transcript) — written to be read later by
> a future maintainer (and the owner's personal cetana portfolio).
>
> **Method.** Human-directed, AI-assisted: the **Human owner** sets direction, weighs options,
> and gates every merge; the **Operator** executes, validates, and surfaces trade-offs. The
> human makes the calls. **Append-only** — never edit or delete prior entries.
>
> **Provenance.** Pattern vendored from the cetana-labs family (`docs/governance/DECISION-JOURNAL.md`)
> and rbac-platform (`docs/design/DECISION_JOURNAL.md`); saranidhi owns this copy. Written
> (prompted, never auto-run) at `/plan-done` via the `brainstorm-save` skill.

---

## Entry 001 — Dev-process adoption: converge Saranidhi onto the cetana-labs family

**Date:** 2026-10-03 · **Contributor(s):** Eialarasu (`vteial`, human-directed), AI-assisted (Operator) · **Mode:** Operator (Kiro Crew) · **Outcome:** PRs #269–#276 (migration baseline → role/vocab → `just` DX → Kiro Spec scaffold + skills → Executor onboarding + STATUS.md → role↔tool mapping → framework retirement → doc signpost)

> _Decisions D1–D7 below were made by the owner (human-directed); the Operator executed/validated._

The session that moved saranidhi from its own dialect of the firm process onto the shared
**cetana-labs family methodology**, so the owner carries one process across every personal
project and spends attention on product, not on re-learning process per repo.

### D1 — Adopt the cetana-labs family vocabulary + roles wholesale (not just principles)
- **Trigger:** Jumping between projects cost context re-learning the dev process each time.
- **Options:** (A) keep saranidhi's command names, adopt only principles; (B) full parity — vocabulary + Spec-driven model.
- **Decision & rationale:** **(B).** Identical commands *and* locations across repos are the muscle-memory payoff; cetana already paid the design cost of translating nexus-pulse's discipline into a Kiro-native, Spec-driven form. _(Contributor: Eialarasu)_
- **Outcome:** PRs #269–#272 — `PROCESS_MIGRATION.md`, lifecycle vocab, `.kiro/specs/` + `.kiro/skills/`.

### D2 — `just` as the firm toolchain standard (over cetana's `make`)
- **Trigger:** cetana uses `make` only because adapted from older nexus-pulse; rbac-platform (newest) uses `just`, and `~/my-works/PERSONAL_MACHINE_GUIDE.md` standardizes Homebrew `just 1.58.0`.
- **Decision & rationale:** **`just`** — aligns with the machine doctrine; converge, don't inherit the legacy. _(Contributor: Eialarasu)_
- **Outcome:** PR #271 — `justfile` + `scripts/` + mirror skills.

### D3 — Portfolio ID `PRJ-001`; root `STATUS.md` as the dashboard integration contract
- **Trigger:** A personal cetana-labs instance will render all projects' state.
- **Decision & rationale:** saranidhi = **PRJ-001** (first personal project); root `STATUS.md` in cetana's exact 35-line schema so the portfolio scraper parses it. _(Contributor: Eialarasu)_
- **Outcome:** PR #273 — root `STATUS.md`, tracker `git mv` to root `SPRINT_TRACKER.md`/`BACKLOG.md`.

### D4 — Roles are stable; tools live in ONE mapping table
- **Trigger:** The initial two-role encoding pinned tools into role names and had retired Jules.
- **Decision & rationale:** Write doctrine in **roles** (Operator/Executor/Human); a single tool→role table (Operator primary = **Kiro Crew**; Executor primary = **Antigravity IDE**; Kiro Web + Jules on-demand) so re-ranking a tool is a one-line edit. Jules **reinstated** as on-demand. _(Contributor: Eialarasu)_
- **Outcome:** PR #274 — `collaboration-guardrails.md` §2.

### D5 — Saranidhi is self-contained (vendor-in, don't link)
- **Trigger:** Risk of making cetana-labs a runtime dependency.
- **Decision & rationale:** Adapt the best firm/outside ideas but **vendor them in and own the copy**; cite the source as provenance only; never depend on an external repo at runtime. `validate-docs` fails on external pointers so this is a gate, not an intention. _(Contributor: Eialarasu)_
- **Outcome:** PR #275 — guardrails §0, framework retired to a stub, `scripts/validate-docs.sh`.

### D6 — Verification-first; golden-fixture gate is the real next step
- **Trigger:** The ReqProof "Software Verification Engineer" article (2026-09) — when agents write code+tests, review intent/evidence, not lines; rules must be executable and un-explain-away-able.
- **Decision & rationale:** saranidhi's calc-correctness has no executable truth gate (coverage % only). A **golden-fixture reconcile** (frozen known-correct outputs, fail-closed) converts the prose DoD into a path-independent executable check. Verification evidence adopts the article's **4 questions**. _(Contributor: Eialarasu)_
- **Outcome:** PR #277 (this governance PR — 4-question evidence in the Spec template); the golden-fixture **Kiro Spec** follows (merge-first).

### D7 — Vendor the Decision Journal in
- **Trigger:** cetana + rbac both keep a Decision Journal; saranidhi had none — the "why" behind decisions was evaporating into chat.
- **Decision & rationale:** Add `docs/governance/DECISION-JOURNAL.md` (append-only, curated, attributed) + a `brainstorm-save` skill prompted at `/plan-done`. This Entry 001 is its own first entry. _(Contributor: Eialarasu)_
- **Outcome:** This file + `.kiro/skills/brainstorm-save/`.

> **Session meta.** Division of labor: owner set every direction + will gate every merge; Operator (Kiro Crew) authored all PRs and never merged. Course-correction: the "archive historical docs" ask was reconsidered to signposting after finding releases/sprints are live-linked (PR #276). Honest note: two safety-policy blocks (an `rm -rf`, a brace-fused `git push`) were hit and routed around correctly, not bypassed.

---

## Entry 002 — Personal portfolio dashboard: where it lives, how it refreshes, how it's served

**Date:** 2026-10-03 · **Contributor(s):** Eialarasu (human-directed) · **Mode:** Operator (Kiro Crew) · **Outcome:** PR #282 (Saranidhi wiring); `~/my-works/portfolio` + `~/my-works/caddy` (personal tooling, not git-tracked yet)

### D1 — The portfolio generator lives in `~/my-works`, not inside any project repo
- **Trigger:** A cross-project dashboard needs to read every project's `STATUS.md`. Putting the generator inside Saranidhi would force Saranidhi to know sibling-repo paths — a self-containment violation (Entry 001 D5).
- **Options:** (a) generator inside Saranidhi reading sibling paths; (b) each repo refreshes only its own card; (c) generator in the shared `~/my-works` common area, triggered from each repo via a gitignored `_my_works` symlink so the call is a *relative in-repo path*.
- **Decision & rationale:** (c). The cross-repo concern lives in the one place that is legitimately cross-repo; each project stays self-contained — it only publishes its own `STATUS.md` contract and triggers "refresh" via `_my_works/portfolio/generate.py` (relative), while the generator (not the project) knows where the siblings are. Carries over unchanged when the personal cetana instance becomes the real home. _(Contributor: Eialarasu)_
- **Outcome:** `~/my-works/portfolio/{generate.py,projects.json}`; `_my_works` symlink gitignored in Saranidhi (PR #282).

### D2 — Dashboard refresh is event-driven (a `/sprint-done` step), not a timed cron
- **Trigger:** First instinct was a daily cron to refresh the dashboard. But `STATUS.md` only changes at discrete lifecycle events.
- **Decision & rationale:** The thing that mutates `STATUS.md` (`/sprint-done`, later `/release-update`) refreshes the view **in the same step**, so it can't go stale. A low-frequency cron is only a backstop for out-of-band manual edits, not the primary mechanism. _(Contributor: Eialarasu — matches the saved lesson on event-driven vs. timed view refresh.)_
- **Outcome:** PR #282 — `/sprint-done` step 4.5 (non-fatal if the symlink is absent).

### D3 — Serve locally with Caddy via a tiny registry-driven service manager
- **Trigger:** `python -m http.server` works but gives no path to protect/manage the site later.
- **Options:** keep the zero-dep python server; adopt Caddy with a per-site config; a small multi-service manager over Caddy.
- **Decision & rationale:** A 4-script manager (`start`/`stop`/`add`/`remove`) over Caddy driven by a `services.json` registry. Caddy's `basic_auth`, local HTTPS (`tls internal`), and `reverse_proxy` make "protect/manage later" one-directive upgrades (the future cetana backend reverse-proxies through the same registry). Bind pinned to `127.0.0.1`; `python` server kept as the zero-dep fallback. _(Contributor: Eialarasu)_
- **Outcome:** `~/my-works/caddy/` (manager + README).

### D4 — Local-first now; defer the iMac-hosted remote instance (Tailscale, never public exposure)
- **Trigger:** Idea to self-host the cetana runtime on the iMac for the rare "need it when away" case.
- **Decision & rationale:** Sequence, don't parallelize. The localhost site covers ~95% of use (owner is at the machine); a 24/7 remote-reachable service for a *rare* need is effort ahead of evidence. When built: **Tailscale** (private mesh, nothing exposed to the public internet) — never port-forwarding/public DNS; plus always-on (launchd) + bind cautions. Captured as a deferred note, not built. _(Contributor: Eialarasu — matches the saved lesson on Tailscale over public exposure for personal/local-first setups.)_
- **Outcome:** `~/my-works/caddy/cetana-self-hosting-notes.md` (deferred plan).

> **Session meta.** Division of labor: owner set every direction and gated every merge; Operator (Kiro Crew) built the `~/my-works` tooling and the Saranidhi wiring PR, never merged. Course-correction: the initial "daily refresh cron" was reconsidered to an event-driven lifecycle step before building (D2). Discovery: rbac-platform's `STATUS.md` (PRJ-002) landed mid-session, so the dashboard renders both projects. Scope discipline: a pre-existing untracked `ios/Podfile` with no gitignore rule was flagged, not silently committed or ignored (left for an owner decision).

---

## Entry 003 — Resuming after a gap: standardize on the siblings, then fix the CI the gap hid

**Date:** 2026-12-22 · **Contributor(s):** Eialarasu (`vteial`, human-directed), AI-assisted (Operator) · **Mode:** Operator (Kiro Crew) · **Outcome:** PRs #325 (RESUME, AGENTS, checklists, cleanup plan), #326 (export removal), #327 (Wave 1 stale docs), #328 and #329 (Flutter pin in CI and Vercel), #330 (toolchain plan), #331 (Spec `lockfile-commit`)

> The owner returned after a 19-day gap with no context. Reasons for owner choices are recorded only where the owner stated them; otherwise the entry says "owner decision".

### D1 — Standardize Saranidhi against Nidhi Seermai and Arivagam Lab, starting with a committed `RESUME.md`
- **Trigger:** The owner lost the project context. A comparison showed Saranidhi is the reference for the process spine but lacked the context-recovery pieces the two newer repos added: a root resume file, a fuller `AGENTS.md`, Operator checklists.
- **Options:** `RESUME.md` only; the full set (resume, `AGENTS.md`, checklists, `STATUS.md` touch-up); the full set plus process-doc consolidation; the full set plus a real `validate-docs` Spec.
- **Decision & rationale:** The full set as scoped, plus a written plan to clean outdated docs and files. Owner decision; the plan was staged in waves so each wave is a separate PR. _(Contributor: Eialarasu)_
- **Outcome:** PR #325; `docs/process/docs-cleanup-plan.md`.

### D2 — Remove the tracked journal export from the public repo but keep git history
- **Trigger:** The cleanup survey found `data/exports/saranidhi_backup_2026-07-15-1034.json` (1 profile, 46 journal entries) tracked in a public repo.
- **Options:** keep it as accepted test data; remove it and keep history; remove it and purge history (force push).
- **Decision & rationale:** Remove the file and keep history. Owner decision; no reason was stated and none is inferred. Old copies remain in history and in any clones. _(Contributor: Eialarasu)_
- **Outcome:** PR #326 (file removed, `data/exports/*` gitignored, rule added to `AGENTS.md`).

### D3 — Pin Flutter 3.47.5 in CI and in the Vercel build
- **Trigger:** #326's CI failed on `flutter pub get`. Cause: `flutter-action` with `channel: stable` floats; stable now ships Dart 3.14.4; `pubspec.lock` is gitignored so every run resolves fresh. The last green CI on `main` was 2026-10-27; docs-only merges skip CI, so the break was latent.
- **Options:** pin the version; commit the lock only; upgrade the dependencies to Dart 3.14 now.
- **Decision & rationale:** Pin first (smallest change that restores green and protects the v2.0.0 release path). The Operator proposed, the owner merged. While checking, the Operator found `scripts/vercel_build.sh` floated too (`git clone -b stable`), which would have failed the release build, and fixed it in a second PR. _(Contributor: Operator proposed; Eialarasu merged)_
- **Outcome:** PR #328 (CI), PR #329 (Vercel). CI green on both.

### D4 — Commit `pubspec.lock` first; upgrade dependencies for Dart 3.14 only after v2.0.0
- **Trigger:** The pin hides the dependency conflict but does not remove it, and floating resolution caused the outage.
- **Options:** commit the lock now and upgrade later; upgrade now; do neither and rely on the pin.
- **Decision & rationale:** Lock now (small, no behaviour change, makes the later upgrade a reviewable diff), upgrade after v2.0.0 so a dependency change does not disturb code generation next to the release. The Operator proposed and wrote the plan; the owner merged #330 and told the Operator to proceed. Until the upgrade lands, do not upgrade the Homebrew Flutter on build machines. _(Contributor: Operator proposed; Eialarasu approved by merging and proceeding)_
- **Outcome:** `docs/process/toolchain-lockfile-plan.md` (#330); Spec `lockfile-commit` (#331); the upgrade Spec `toolchain-dart-3-14` is not yet written.

> **Session meta.** Division of labor: the owner directed every step and merged every PR; the Operator wrote the docs and the two CI and deploy pins and never merged. Honest misses and corrections: the Operator first reported `STATUS.md` as stale, but #323 had already reconciled it, so only its date was updated. The first re-run of #326's CI reused the old merge commit and failed again; the fix was to update the PR branch from `main`. The CI and Vercel pins are deploy-path changes that the routing rule sends through a Spec; they went as small `fix/*` PRs with their own CI as proof, and the PR bodies said the owner could require a Spec instead. The Vercel preview for #329 could not be confirmed through the API. A host policy block on one large shell command was handled by writing the Spec files with the file tool.

---

## Entry 004 — Process re-validation against Arivagam Lab and Nidhi Seermai

**Date:** 2026-12-22 · **Contributor(s):** Eialarasu (`vteial`, human-directed), AI-assisted (Operator) · **Mode:** Operator (Kiro Crew) · **Outcome:** PR #340 (all five decisions); `~/my-works/notes/UNIFIED_DEV_PROCESS.md` updated to match

> Trigger for the whole session: the owner asked to re-validate Saranidhi's mature process against the two sibling repos "to optimize for faster productivity". The Operator measured what one unit of work cost on 2026-12-22: 3 to 4 PRs (lockfile: #330 plan, #331 Spec, #333 build, #334 Spec fix; docs gate: #336, #337, plus a tidy), against 1 PR per item in Nidhi Seermai and 2 plus a batched tidy in Arivagam Lab. It also found the firm-wide spine (`UNIFIED_DEV_PROCESS.md` §2.2, "merged Spec, never a prose brief") no longer matched what the two faster repos did. The owner took the decisions one at a time.

### D1 — Two handoff tiers
- **Options:** keep a merged Spec for every unit; two tiers.
- **Decision & rationale:** Two tiers. **Spec tier** (merged Spec, `/spec-run`) for engine and calculation logic, DB migrations, sync and security boundaries, doctrine needing CONF, codegen-affecting upgrades and gate changes. **Brief tier** (Executor brief in chat, Formatted + Raw, numbered deliverables with runnable checks and a file allow-list, one build PR) for everything else. When in doubt, Spec tier. Owner decision. _(Contributor: Eialarasu)_
- **Outcome:** `collaboration-guardrails.md` §3, `executor.md` (then `executor-antigravity.md`) Brief-tier contract, `brief-template.md` §2b; spine invariant 2 rewritten.

### D2 — Close-out rides the build PR; valuation and evaluation retired
- **Options:** adopt; keep separate close-out steps; adopt but keep `STATUS.md` per unit.
- **Decision & rationale:** Adopt. The build PR carries CHANGELOG, tracker (✅ Done, this PR) and backlog rows plus any user-guide, smoke, architecture or testing-plan edit. `/sprint-update` retired; `STATUS.md` and the portfolio refresh move to `/release-update`. The owner also chose to retire the valuation and evaluation reports; the Operator agreed, noting both were months stale (last edited 2026-10-03 and 2026-09-22) although marked mandatory per sprint, that nothing read them, and that their content lives in the tracker, CHANGELOG and git. They were frozen, not deleted. _(Contributor: Eialarasu; Operator concurred)_
- **Outcome:** PR #340; defects now go to `BACKLOG.md` rows plus CHANGELOG "Fixed" entries.

### D3 — Batched tidy
- **Options:** batched; one tidy after every merge; no tidy PRs.
- **Decision & rationale:** Batched, the Arivagam Lab rule: one docs-only tidy PR per working session or every 2 to 3 merges, sooner when the next brief or review depends on the fact. Owner decision. _(Contributor: Eialarasu)_
- **Outcome:** `dev-workflow.md` "Batched tidy"; branch `docs/tidy-<first>-<last>`.

### D4 — Sprints retired; the release is the container
- **Trigger:** sprint numbering had already stopped after Sprint 47; the 11 later units were `—` rows.
- **Options:** retire sprints; keep sprint containers.
- **Decision & rationale:** Retire. The plan for the next release is a table in `RESUME.md` (the Nidhi Seermai pattern); each unit is one tracker row. `/sprint-start` and `/sprint-done` retired; Sprints 0 to 47 stay as history; the `sprint/` branch prefix stays for the Vercel preview. Owner decision. _(Contributor: Eialarasu)_
- **Outcome:** v2.0.0 plan table in `RESUME.md`; skills kept with redirects.

### D5 — Release freeze for all PRs
- **Options:** freeze all PRs; freeze but let docs PRs merge; no freeze.
- **Decision & rationale:** Freeze all PRs, docs-only included, from `/release-start` until the owner tags `vX.Y.Z-web`; only fixes for that release merge. Owner decision. _(Contributor: Eialarasu)_
- **Outcome:** guardrails §6, `dev-workflow.md` `/release-start`; `RESUME.md` shows the freeze status.

> **Session meta.** Division of labor: the owner made every call; the Operator measured, proposed, edited the docs and the spine, and never merged. All five decisions were batched into one PR (#340) instead of one PR each, applying D3 to the change itself. The figures in the trigger are from one day's units, not a formal measurement. Arivagam Lab does not yet have a release freeze; that repo's own chat would adopt D5 if the owner wants it.

---

## Entry 005 — MyHome MH-012: adopt the home-lab theme and the private deploy

**Date:** 2026-12-22 · **Contributor(s):** Eialarasu (`vteial`, human-directed), AI-assisted (Operator) · **Mode:** Operator (Kiro Crew) · **Outcome:** `TSK-theme-01` (Brief tier, v2.0.0) and `TSK-private-01` (Spec tier) on the backlog; this PR records the decisions

> **Trigger:** the MyHome (Lab) chat sent MH-012, asking Saranidhi to adopt the Parchment theme and the iMac private deploy used by MyHome, Nidhi Seermai and the Almanac. The Operator checked the code first: the theme was built with `ColorScheme.fromSeed` from four accents, the drift checker failed on every Parchment value, sync signs in with email and password, and the PocketBase setup had migrations but no hooks. Decisions were taken one at a time; no reason is recorded where the owner gave none.

### D1 — Reverse the 2026-12-09 exclusion
- **Options:** adopt both; theme only; deploy only; keep the exclusion.
- **Decision:** adopt both the Parchment theme and the private deploy. Owner decision. _(Contributor: Eialarasu)_

### D2 — Lift the build pause
- **Options:** lift for all build work; lift for MH-012 only; keep the pause and write specs only.
- **Decision:** lift the pause for build work. Owner decision. _(Contributor: Eialarasu)_

### D3 — Saved accents after the change
- **Options:** keep users' chosen accents; reset everyone to Parchment once.
- **Decision:** keep chosen accents; only a saved "Default" becomes Parchment. New installs and System mode open in Parchment. The mapping happens when the setting is read, so re-imported old exports map too. Owner decision. _(Contributor: Eialarasu)_
- **Constraint noted by the Operator:** Parchment reuses the existing "Default" label, so no new Tamil is needed; Stone, Forest and Ink would each need a new Tamil label and are not offered.

### D4 — Theme timing
- **Options:** inside v2.0.0; after v2.0.0.
- **Decision:** ship the theme inside v2.0.0, with its own smoke-plan rows. Owner decision. _(Contributor: Eialarasu)_

### D5 — Data in the private PocketBase
- **Options:** start empty; copy from Fly once; seed a test account only.
- **Decision:** start empty; devices sync into it from their local data. Owner decision. _(Contributor: Eialarasu)_

### D6 — Backups
- **Options:** nightly backup with an iCloud copy; manual backup recipe only.
- **Decision:** nightly backup with an iCloud copy and a staleness check. Owner decision. _(Contributor: Eialarasu)_

### D7 — Production guard hook
- **Options:** add a guard hook; skip it.
- **Decision:** add a production guard hook, launched with an absolute `--hooksDir` and confirmed by a failing run. Owner decision. _(Contributor: Eialarasu)_

> **Session meta.** Not possible as asked, and recorded instead: extra palettes (new Tamil), automatic carry-over of practice data to the private site (browser storage is per site address; export/import or sync move it), an OAuth redirect URI (not used). The GitHub settings (MH-012 C) are the owner's to change.

### D8 — PocketBase version for the private instance (added 2026-12-22, after Entry 005 was written)
- **Trigger:** the Operator found that `~/prod-home/_shared/bin/pocketbase` is v0.40.6 while Fly runs v0.22.21, and Saranidhi's migrations use the v0.22 `Dao` API that v0.23 removed. The app's Dart SDK (0.25.3) already targets v0.23+.
- **Options:** pin v0.22.21 for Saranidhi only; upgrade Saranidhi to v0.40 first; separate v0.40 migrations for the private instance only.
- **Decision:** upgrade Saranidhi to v0.40 first, as its own Spec-tier unit before the private deploy. Owner decision. _(Contributor: Eialarasu)_
- **Outcome:** Spec `pocketbase-v040-upgrade` (`TSK-pbupgrade-01`).

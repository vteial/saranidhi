# AI Team Collaboration Framework — Saranidhi

> **FROZEN 2026-12-22 (owner decision): no longer updated; kept as history.** Its unique parts moved:
> repo family → [`docs/process/repos-and-workspaces.md`](docs/process/repos-and-workspaces.md); QA sign-off gate,
> QA bug loop and the learnings layer → [`docs/process/dev-workflow.md`](docs/process/dev-workflow.md); Flows 1 and 2 →
> [`docs/process/doctrine-flows.md`](docs/process/doctrine-flows.md). Rules and roles: [`AGENTS.md`](AGENTS.md) and `.kiro/steering/`.

> **Reviewed:** v1.13.0-web · **Next review:** none (frozen 2026-12-22).

> **Authority and vocabulary.** The process is written in **roles**: **Operator** (plan / Spec /
> review / govern; never merges) · **Executor** (`/spec-run` build and QA-Verify; opens a PR, then
> STOPs) · **Human** = the owner (two gates, sole merge and tag). Which TOOL plays each role is
> defined in ONE place: the tool-to-role table in
> [`collaboration-guardrails.md`](.kiro/steering/collaboration-guardrails.md) §2. The rules are in
> [`AGENTS.md`](AGENTS.md) and `.kiro/steering/`; the protocol steps are in
> [`docs/process/dev-workflow.md`](docs/process/dev-workflow.md). Current project state is in
> [`RESUME.md`](RESUME.md). This file keeps only what lives nowhere else: the flow map, the repo
> family, the release and CI-gate narrative, and the learnings layer.
>
> **What was removed on 2026-12-22 and where it went.** The four-persona seat model (BA,
> Architect, QA-Design, Developer = Kiro Web), the dedicated-windows table, the Feature Brief
> template and the older feature-lifecycle sequence described a pre-Spec process. They are
> superseded by merge-first Kiro Specs (`.kiro/specs/_template/`) and `/spec-run`. Flows 1 and 2
> (Knowledge Capture, CONF Resolution) live in
> [`docs/process/doctrine-flows.md`](docs/process/doctrine-flows.md). The removed text is in git
> history at commit `b333f01`.

---

## 1. The Four Flows (overview)

Everything this project does maps to **four repeatable flows**. Each ends at the same gate: **the
Human is the sole merge and release authority.**

| # | Flow | Trigger | Executor does | Operator does | Human does | Artifact / record |
| :- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Knowledge Capture** | New source material (workshop video, book, notes) | Captures to a corpus doc on a `docs/*-capture` branch, strictly scoped | Designs the capture prompt, verifies scope, opens the PR | Merges | Corpus doc under `docs/research/` |
| **2** | **CONF Resolution** | An open confirmation or cross-source conflict | Optionally verifies a proposal against sources | Presents each CONF (Tier 1 first); scribes the owner's decision | **Adjudicates** and merges | Resolved CONF entry in the corpus |
| **3** | **Feature / Engine Sprint** | Backlog item scheduled | `/spec-run <id>`: implements, local gate green, opens the PR, STOPs | Spec tier: authors and merges the Spec first (`/plan-done`); Brief tier: writes the brief; `/review-pr` | Merges; later tags | Kiro Spec `.kiro/specs/<id>/` plus the sprint dossier `docs/process/sprints/sprint-N-*/` |
| **4** | **Release** | Sprints on `main` ready to promote | Smoke test on the PR preview (QA-Verify) | `/release-start`, `/release-finish`, `/release-update` | Merges release and prod PRs; **creates the tag** | Release dossier `docs/testing/releases/vX.Y.Z/` |

> Flow 1 feeds Flow 2; Flows 1 and 2 produce the CONF-resolved corpus that Flow 3 derives features
> from, with provenance (each rule cites the corpus practice and the resolved CONF); Flow 3
> accumulates sprints that Flow 4 ships. Flows 1 and 2 are specific to Saranidhi as a source-corpus
> product; Flows 3 and 4 are universal.

```mermaid
flowchart LR
    F1["1 · Knowledge Capture\n(source → corpus)"] --> F2["2 · CONF Resolution\n(resolve conflicts)"]
    F2 --> F3["3 · Feature / Engine Sprint\n(Spec → /spec-run → review)"]
    F3 --> F4["4 · Release\n(smoke → promote → tag)"]
    F1 -. "provenance" .-> F3
```

---

## 2. Repos & Workspaces (multi-repo orchestration)

Saranidhi is a **family of repos**, not one. Each is a separate GitHub repo with its own CI, and
each gets its **own single-root IDE window** — the mapping is **window = repo = role**. Do **not**
open one multi-root window over all of them: that re-couples what the separate repos deliberately
decouple (isolated CI, independent blast radius, unambiguous "which repo does this PR land in?").

| Repo | Purpose | Workspace window / role | Ships to prod? |
| :--- | :--- | :--- | :--- |
| **`vteial/saranidhi`** | The Flutter app + all planning/process docs (the spine) | Dev + planning/docs/release (Antigravity as Executor for impl; Kiro Crew as Operator for Specs, review, release) | Yes (Vercel) |
| **`vteial/saranidhi-e2e`** | Playwright/TS web-E2E harness — tests the **deployed preview URL**, not source | Its own window; QA-**Automation** authoring (Antigravity, or IntelliJ + Antigravity agent). Private repo is fine — the preview is reached via the bypass secret regardless of visibility | No (internal QA tooling) |
| **`vteial/saranidhi-book`** *(future)* | The "Saranidhi" narrative book, compiled last from the corpus + user guide | Its own window when the track starts | No (publication track) |

> **QA-Verify is NOT a repo.** It tests a **deployed URL** (the release PR's Vercel preview), so it
> is a browser + the bypass secret — not a workspace. The distinction: the E2E suite is **authored**
> in the `saranidhi-e2e` window (writes code) but **run** as environment work (writes only results).
> Don't conflate the two.

**How one repo refers to another — reference by URL/docs, never by code coupling.** No git
submodules, no monorepo (the `tool/qa/` in-repo option was considered and rejected — keeping E2E
off the Flutter PR path is the whole point). `saranidhi` refers to `saranidhi-e2e` only in **docs**
(the Sprint 46 spec; the `dev-workflow.md` /release-start pointer). `saranidhi-e2e`'s README points
back and names the preview-URL pattern. Each stays independently cloneable + CI-able.

**Cross-repo handoff — the prompt-path problem + the two-part convention (owner-confirmed).**
When the Antigravity window is rooted in `saranidhi-e2e` but the sprint **spec lives in `saranidhi`**,
a relative path like `docs/process/sprints/.../spec.md` resolves to *nothing* (the agent is
sandboxed to its workspace root). Resolve it with **both** of the following:

1. **PRIMARY — cross-repo local symlink (gitignored) for navigation.** From inside the sibling repo,
   create a **gitignored** symlink to the spine repo so `saranidhi/**` paths resolve and both repos
   are browsable from one window:
   ```bash
   # in saranidhi-e2e/.gitignore  — ADD /saranidhi FIRST
   /saranidhi
   # then, from inside saranidhi-e2e/
   ln -s ../saranidhi saranidhi
   git status   # MUST NOT list "saranidhi" — confirm it is ignored
   ```
   **Guardrails (mandatory):** the symlink MUST be gitignored (a committed symlink becomes a broken
   absolute path on other machines/CI); it is **local-only** (CI clones a single repo and won't have
   it); scope tooling so it never walks the link (Playwright `testDir: './tests'`, tsconfig
   `exclude` the symlink) — otherwise the indexer/globbers descend into the whole Flutter app; and
   treat it **read-only by convention** (the e2e agent's *writes* belong in the e2e repo, never into
   `saranidhi/**` through the link).
2. **FALLBACK — full GitHub repo path/URL in the prompt (portability).** Because the symlink is
   machine-local, a prompt that depends on it isn't portable (CI / another machine / a teammate
   won't have it). So the **handoff prompt itself stays self-contained**: reference the spec by its
   **full GitHub URL** —
   `https://github.com/vteial/saranidhi/blob/main/docs/process/sprints/<sprint>/spec.md` (the
   `saranidhi` repo is reachable) — or **inline the spec content** directly in the prompt. The
   symlink is the owner's navigation convenience; the URL/inline is what makes the handoff work
   anywhere.

> **Rule of thumb:** symlink for **your** cross-repo *navigation*; URL-or-inline for the *agent
> prompt*. Never let a handoff secretly depend on a local symlink.

**Per-repo hygiene:** each repo keeps its **own** `.kiro/steering` (Flutter conventions in
`saranidhi`; Playwright "tests deployed URLs, never source" in `saranidhi-e2e`) — steering is not
shared across repos. Each QA window reads the Vercel preview URL + `VERCEL_AUTOMATION_BYPASS_SECRET`
from its **own gitignored `.env`** (same secret, separate copies, never committed). Name windows by
role ("Saranidhi — Dev", "Saranidhi — E2E") so a Dart prompt never lands in the Playwright window.

---

## 3. Release Lifecycle

> This is the overview of **Flow 4 (Release)**. Step detail is in `docs/process/dev-workflow.md` (`/release-start`, `/release-finish`, `/release-update`).

Beyond a single feature, releases follow a strict two-phase flow (protocol
commands live in `docs/process/dev-workflow.md`):

```mermaid
flowchart TD
    A["Sprint(s) merged to main = staging"] --> B["/release-start\nOperator: release/vX.Y.Z branch"]
    B --> B1["FIRST commit bumps pubspec.yaml version\n+ releases/vX.Y.Z/ dossier + CHANGELOG"]
    B1 --> C["Owner smoke test on the release PR's Vercel preview\n(correct version shown)"]
    C --> D["Human merges release PR -> main"]
    D --> E["/release-finish\nOperator: PR main -> prod (release notes)"]
    E --> F["Human merges prod PR -> Vercel deploys production"]
    F --> G["Human creates GitHub Release + tag vX.Y.Z-web"]
    G --> H["/release-update\nOperator: smoke-test index, CHANGELOG date, PR count"]
```

- **Deploy targets:** `main` → staging (saranidhi-staging.vercel.app); `prod` → production (saranidhi.vercel.app).
- **Version bump is the FIRST commit of `/release-start`** so the About card shows the correct version during the preview smoke test.
- CRITICAL gates (e.g., DB migration on fresh install *and* upgrade; core feature flows) must pass before promotion.

## 4. The QA Sign-off Gate — CI green, not just the preview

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

---

## 5. Bug Found During QA-Verify — feedback loop

When QA-Verify finds a bug during smoke testing:

1. **Log it** in `docs/testing/releases/vX.Y.Z/smoke-test.md` — scenario, expected vs. actual, and (if known) root cause.
2. **The Executor fixes it on the same branch (Single-PR rule)** (the sprint or release/PR branch) as a **new commit — never `git --amend` after a CI failure.**
3. **QA re-verifies the specific failed scenario** (targeted, not a full re-run) on the updated build.
4. Only then proceed.

*v1.5.0 proof: the `rootNavigator` nav-bar fix was applied on the release branch and re-verified via a targeted J/M scenario pass on commit `969bb4f`.*

---

## 6. Merge and Tag Authority — absolute rule

The Operator and the Executor push branches, open PRs and validate CI, but **never merge to
`main` or `prod` and never create tags.** The Human is the sole merge and release authority. This
applies to every protocol (`/plan-done`, `/spec-run`, `/review-pr`,
`/release-start`, `/release-finish`, `/release-update`). Full rule: `collaboration-guardrails.md` §1.

---

## 7. Best Practices for Human Orchestration

1. **The Human is the sole merge and release authority.** Agents branch, open PRs and validate CI; only the owner merges to `main` or `prod` and creates tags.
2. **CI green, not just the preview.** Confirm the named required CI checks (`ci.yml` and `ci-full.yml` both run and gate on PRs into `main`) before any merge (§4).
3. **Fix-on-same-branch loop.** A QA bug is fixed on the same PR branch as a new commit (never `--amend` after a CI failure), then the failed scenario is re-verified (§5).
4. **Capture learnings at the moment of decision.** Record decisions, gotchas and deferrals as durable learnings (§8).
5. **CI Fast is not CI Full.** The pre-merge gate must run the same suite that runs at merge, or green PRs can still break `main`.
6. **Pin the toolchain.** CI and Vercel use Flutter 3.47.5 and a committed `pubspec.lock` with `--enforce-lockfile`; a floating `stable` broke `pub get` on 2026-12-22. Plan: `docs/process/toolchain-lockfile-plan.md`.
7. **A delegated agent must complete the WHOLE handoff contract.** When the Executor is handed a Spec or prompt, "done" means every stated deliverable is satisfied: open the PR (do not just push a branch), fill the dossier summaries, record the real result, honour the scope and secret rules, and hand back cleanly, while still never merging or tagging. *(Worked example, Sprint 46 e2e: Antigravity built and tested the harness correctly and pushed a `docs/sprint-46-finish` branch, but never opened its PR or flipped the tracker, so the close-out looked "not done".)*
8. **Human sign-off is the owner's alone.** `/verification-done` records "Pending owner confirmation"; the gate is signed by the owner approving the PR (or commenting and squash-merging an owner-authored PR).

---

## 8. Learnings / Memory Layer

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

---

## 9. Documentation Map & Freshness

This framework describes the **collaboration model**. It links to the operational docs and does not duplicate them:

| Doc | Owns |
| :--- | :--- |
| `RESUME.md` | Where we are, path to the next release, open decisions; read first in a new chat |
| `AGENTS.md`, `.kiro/steering/` | Rules, roles, standing DoD criteria (the authority) |
| `AI_COLLABORATION_FRAMEWORK.md` (this doc) | Flow map, repo family, release and CI-gate narrative, learnings layer |
| `docs/process/dev-workflow.md` | Protocol commands, branching, CI details, lessons and gotchas |
| `docs/process/doctrine-flows.md` | Flows 1 and 2 (Knowledge Capture, CONF Resolution) |
| `docs/process/brief-template.md` | Operator checklists: Spec pre-flight, handoff, PR review |
| `docs/process/dx-commands.md` | The `just` verbs |
| `ANTIGRAVITY_ONBOARDING.md` | Executor environment and checklist |
| `docs/README.md` | Documentation index (all docs by context) |
| `SPRINT_TRACKER.md`, `BACKLOG.md`, `CHANGELOG.md`, `STATUS.md` (root) | Sprints and DoD; candidate work; released history; executive status |
| `docs/process/sprints/sprint-N-*/` | Flow 3 sprint dossiers (frozen) |
| `docs/process/templates/` | Dossier and docs-audit templates |
| `docs/research/` | Flow 1 corpus (practices, CONF tracker), the doctrinal source of truth |
| `docs/testing/releases/` | Flow 4 release dossiers (`vX.Y.Z/`); legacy v1.0.0 to v1.6.0 stay flat |
| `docs/testing/smoke-test-results.md` | Smoke-test results index |
| `docs/governance/DECISION-JOURNAL.md` | Why decisions were made |

> **Freshness rule (retired 2026-12-22):** this doc is frozen; update `docs/process/dev-workflow.md` only.


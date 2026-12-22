<!-- Canonical path: ~/dev-home/personal/saranidhi/docs/process/repos-and-workspaces.md -->
[← Back to Docs](../README.md)

# Saranidhi — Repos & Workspaces (multi-repo orchestration)

> **Reviewed:** v1.13.0-web · Moved here on 2026-12-22 from the frozen `AI_COLLABORATION_FRAMEWORK.md` §2 (text unchanged).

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

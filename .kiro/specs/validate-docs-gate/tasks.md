<!--
  Canonical path: ~/dev-home/personal/saranidhi/.kiro/specs/validate-docs-gate/tasks.md
  Last verified: 2026-12-22 (main at 759c6d2).
-->
# Real validate-docs Gate — Tasks (`/spec-run` build plan)

## Execution header
- **Kickoff:** `/spec-run validate-docs-gate`
- **Surface:** Executor (Antigravity) + local run; the PR's own Docs Check run for CI verification
- **Branch to create:** `sprint/validate-docs-gate` (off up-to-date `main`)
- **EARS target (DoD):** `requirements.md` §3 R1..R8 and the STANDING RT / RC / RQ criteria; verify against §4b (V1..V4, VT, VQ)
- **Merge-first:** this Spec must be on `main` before kickoff (satisfied by `/plan-done`)

> Executes the tasks, self-validates against the EARS DoD, opens a PR into `main`, emits the
> Human Verification Plan (§4b), and **STOPs in verification**. **Never merges, never tags.**
> Scope is the file list in `design.md` §2. Flag anything else; do not fold it in.

- [ ] **T0 — Preflight (gate — STOP on any ❌)**
  - On `sprint/validate-docs-gate` off up-to-date `main`, clean tree. `python3 --version` works.
    `just env-doctor` green. Baseline `just validate-local` green (except the 4 CloudKit macOS failures).
    #328, #329, #333 are on `main`. Run `git tag --sort=-v:refname | head -3` and confirm `v1.13.0-web`.

- [ ] **T1 — Script core and config (R1, R2, R3)**
  - Write `scripts/validate-docs.config.json` and `scripts/validate_docs.py` (links, anchors, GitHub slugger,
    HTML ids, fences, frozen and exempt globs, `git ls-files`). Run it on `main`'s docs and compare with the
    probe numbers in requirements §2 (expect about 8 real anchor errors in `BACKLOG.md`, template links exempt,
    research `<a id>` anchors passing). STOP and report any other class of finding.

- [ ] **T2 — Stamps and deprecated names (R4, R5)**
  - Add the stamp check with the prod-tag comparison and `--strict`, and the deprecated-name check with the
    allowlist (a reason on every entry). Confirm R4.4 behaviour with `git tag` hidden (the self-test covers it).

- [ ] **T3 — Self-test (R6)**
  - Implement `--selftest` with temporary fixture trees covering every case in R6.1, including slug cases
    taken from real headings (`Sprint 38: Integrated Aruḍam — Slice 1 (v1.8.0) — ✅ 🚀 Shipped v1.8.0-web (PR #181)`).
    Python 3.9 compatible. `python3 scripts/validate_docs.py --selftest` exits 0.

- [ ] **T4 — Wiring (R7)**
  - `justfile` recipe `validate-docs *args`; `scripts/validate-local.sh` final step; new
    `.github/workflows/docs-check.yml` (tags fetched, no Flutter). Do not touch `ci.yml` or `ci-full.yml` (R7.4).

- [ ] **T5 — Fix the baseline (R8)**
  - Re-target the broken `BACKLOG.md` anchors to the current headings; add stamps only to durable docs the gate
    reports as missing one. No other prose edit. `git diff --stat -- docs/process/sprints docs/testing/releases` is empty.
    `just validate-docs` exits 0 with zero errors.

- [ ] **T6 — Docs (R7.5)**
  - Update `dev-workflow.md` (`/release-update` runs `just validate-docs --strict`), `dx-commands.md`, the
    `validate-docs` skill, `RESUME.md` (remove "stub"), the cleanup plan (Wave 4 done) and `AGENTS.md`.

- [ ] **TG — Governance lockstep**
  - `CHANGELOG.md` `[Unreleased]` entry for `TSK-docsgate-01`. `SPRINT_TRACKER.md` row coherent (👀 In Review).
    `BACKLOG.md` row marked done with the PR number. `STATUS.md` touched only for its stamp if the gate demands it.
    Confirm zero changes under `lib/` (RT.1, RC.1).

- [ ] **TQ — Quality gates and no-regression (RQ)**
  - `just validate-local` green (now including the docs step); coverage at least 19%; changed-file list matches
    `design.md` §2 (RQ.3): `git diff --name-only origin/main...HEAD`. Run V2 and V3 in a scratch copy and record the
    failing output (RQ.4). CI green on every job including Docs Check.

- [ ] **TP — Commit, open PR, emit Human Verification Plan, STOP**
  - Commit `feat(docs): validate-docs-gate — scripted docs gate and docs-only CI job (TSK-docsgate-01)`;
    push the branch `sprint/validate-docs-gate` by explicit name; open the PR with base `main`.
    Emit §4b (V1..V4, VT, VQ). STOP in verification. **Never merge, never tag.** If a docs check disagrees with
    GitHub's rendering of an anchor, STOP and report the heading and link.

- [ ] **TV — After human verification passes: `/verification-done`**
  - Human runs §4b (V4: the owner decides on the required-check setting). Fixes ride the SAME PR. On pass,
    `/verification-done` (records "Pending owner confirmation", never a human sign-off), then `/review-pr`; the owner merges.

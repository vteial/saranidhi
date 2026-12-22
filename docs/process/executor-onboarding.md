<!--
  Canonical path: ~/dev-home/personal/saranidhi/docs/process/executor-onboarding.md
  Renamed 2026-12-22 from the root ANTIGRAVITY_ONBOARDING.md: the doc is written for the Executor role, not one tool.
  Last verified: 2026-12-22 (v1.13.0-web; two handoff tiers, Flutter pin, committed lock, docs gate).
-->
# Onboarding the Executor — Saranidhi (PRJ-001)

> Written for the **Executor role**, whichever tool plays it. The tool-to-role table lives only in
> [`collaboration-guardrails.md`](../../.kiro/steering/collaboration-guardrails.md) §2 (primary today: Antigravity IDE).

The reproducible setup that makes an Executor able to run Spec-tier (`/spec-run`) and Brief-tier work on this repo. Follow it
on a fresh machine or after a rebuild. The behavioral contract lives in
[`.kiro/steering/executor-antigravity.md`](../../.kiro/steering/executor-antigravity.md); this doc
is the **environment + checklist**.

## Why the Executor exists
The **Operator** (primary: Kiro Crew; see the tool-to-role table in `collaboration-guardrails.md` §2)
authors Specs and briefs and reviews PRs; the Executor is where the build-and-test loop runs
(`flutter analyze`, `flutter test`, `flutter build web`). The **Executor** runs those gates
on the owner's Mac — that is the entire reason for the split. The **Human owner** is the sole
merge/release authority; the Executor never merges or tags.

## 1. Toolchain (Homebrew-managed — `~/my-works/PERSONAL_MACHINE_GUIDE.md`)
| Tool | Version | Install |
| :--- | :--- | :--- |
| Flutter | **3.47.5, pinned** (cask; CI, Vercel and `pubspec.lock` are bound to it) | `brew install --cask flutter`; do not `brew upgrade` it until the post-v2.0.0 upgrade |
| Dart SDK | bundled with Flutter | — |
| Chrome | latest | web build target |
| `just` | 1.58.0 | `brew install just` |
| pnpm | 10.27.0 | `brew install pnpm` (Node ≥ 22) |
| `uv` | latest | `brew install uv` (only if a Python script is touched) |

- **Git identity:** saranidhi is under `~/dev-home/personal/`, so the `includeIf` block auto-routes
  the **personal** identity (`vteial`). Confirm with `git -C ~/dev-home/personal/saranidhi config user.email`.

## 2. Clone + bootstrap
```bash
git clone git@github.com-personal:vteial/saranidhi.git ~/dev-home/personal/saranidhi
cd ~/dev-home/personal/saranidhi
just setup-local      # flutter pub get + build_runner codegen + l10n
```

## 3. Verify the environment, then the baseline
```bash
just env-doctor       # flutter doctor, Dart, Chrome, pnpm/node, just
just validate-local   # analyze --fatal-infos + test (--coverage ≥19%) + build web
```
- **Expected baseline:** GREEN **except the 4 known CloudKit macOS failures**, including Gate 5 (the docs gate). Any other red = stop and fix before any work.
- `pubspec.lock` is committed. If you change dependencies, run `flutter pub get` and commit the lock; CI and Vercel use `--enforce-lockfile`.

## 4. QA-Verify env (preview behind Vercel Deployment Protection)
- Create a gitignored `.env` with `VERCEL_AUTOMATION_BYPASS_SECRET=<secret>` (owner provides it).
- Reach a PR preview past the SSO wall:
  `<preview-url>?x-vercel-protection-bypass=<secret>&x-vercel-set-bypass-cookie=true`.

## 5. First run: Spec tier or Brief tier
Work arrives in one of two forms (`collaboration-guardrails.md` §3):
```bash
# Spec tier: the Operator has authored + MERGED the Spec to main (merge-first), so:
/spec-run <spec-id>
```
The Executor then: syncs `main`, cuts `sprint/<id>`, executes `tasks.md`, self-validates the EARS
DoD (incl. **RT Tamil / RC CONF / RQ gates**), opens the PR via `gh pr create`, emits the Human
Verification Plan, and **STOPs**. It never merges.

**Brief tier:** the owner pastes an Executor brief (Raw block). Follow the Brief-tier contract in
`executor-antigravity.md`: branch named in the brief, only the FILES allow-list, every acceptance
check's output pasted in the PR body, then STOP.

In both tiers the close-out rides your PR: `CHANGELOG.md [Unreleased]`, the `SPRINT_TRACKER.md`
row (✅ Done, this PR) and the `BACKLOG.md` row. During a release freeze only fixes for that release merge.

## Checklist (tick on a fresh machine)
- [ ] Homebrew toolchain installed (table §1); `just env-doctor` all green
- [ ] Repo cloned under `~/dev-home/personal/` (personal git identity auto-routed)
- [ ] `just setup-local` run (deps + codegen + l10n)
- [ ] `just validate-local` green except the 4 CloudKit macOS failures
- [ ] `.env` with `VERCEL_AUTOMATION_BYPASS_SECRET` present (gitignored) for QA-Verify
- [ ] Read [`.kiro/steering/executor-antigravity.md`](../../.kiro/steering/executor-antigravity.md) — the `/spec-run` and Brief-tier contracts + hard rules

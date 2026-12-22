<!-- Canonical path: ~/dev-home/personal/saranidhi/docs/process/brief-template.md -->

# Operator Checklists — Spec Authoring, Handoff and PR Review

> **Last verified:** 2026-12-22. Adapted from Nidhi Seermai's `docs/process/brief-template.md`.
> Saranidhi hands work to the Executor as a **merged Kiro Spec** run with `/spec-run <id>`, never
> as a loose prose brief (`collaboration-guardrails.md` §3 and §9). This file holds the
> Operator's checklists around that handoff. It adds no new rules.

## 1. Before authoring a Spec (pre-flight)

- [ ] **Probe the live system first.** Confirm the thing is not already shipped: read `git log`,
      grep the code, check `STATUS.md` against reality. A STATUS or backlog claim can be stale.
- [ ] **Route the change** with the work-class test (`AGENTS.md`, Process). Docs and words: fast
      path, no Spec. Behaviour: Spec.
- [ ] Name the **Out of Scope** list. It is a hard boundary for the Executor.
- [ ] List what must stay **UNCHANGED** and how a test pins it (regression-first task T1 when a
      refactor or wiring change touches existing behaviour).
- [ ] The three standing criteria are present: **RT** (Tamil), **RC** (CONF provenance), **RQ**
      (gates). Mark RC `n/a` explicitly when no doctrinal calculation changes.
- [ ] Every Definition-of-Done item names a literal command or test that proves it. "Never
      invent" and "must not change" rules need a testable check.
- [ ] If a rule asks for a transformation, check the rule can actually produce the target output.
- [ ] Grep the test suite for assertions on any file or key the Spec changes, and add those tests
      to the Spec's file list.
- [ ] Engine firewall: state the check that no engine file is in the diff when none should be.

## 2. The handoff

1. `/plan-done` opens the docs PR that merges the Spec to `main`. The owner merges it.
2. Confirm with `git log origin/main` that the Spec is on `main`.
3. The owner gives the Executor one line: `/spec-run <spec-id>`.
4. Do not stack PRs. The Executor cuts `sprint/<spec-id>` from up-to-date `main`.

## 3. PR review (`/review-pr`)

Run in a clean detached worktree under `$KIROCREW_SCRATCH`, not in the owner's checkout. Remove the
worktree only after the checks finish, in a separate call.

- [ ] Read the **real diff**, not the PR summary. Check the PR title and state first, and that the
      number the owner gave is the PR they meant.
- [ ] Scope: only the Spec's files changed. Out-of-scope edits are flagged, not folded in.
- [ ] Walk the EARS Definition-of-Done criterion by criterion, including RT, RC and RQ.
- [ ] Re-run `flutter analyze --fatal-infos` and the relevant tests yourself. Expect green except
      the 4 known CloudKit macOS failures. Do not accept "all green" from the report.
- [ ] A helper added to an existing file: grep for duplicate top-level names. Run the file's other
      callers and tests, not only the new tests.
- [ ] "Unchanged" behaviours: each is pinned by a test. Mutate the code to see the test fail.
- [ ] Tamil mode eyeballed; no hardcoded English; pure Tamil script.
- [ ] Governance lockstep: `CHANGELOG.md [Unreleased]` entry and tracker status moved.
- [ ] The Verification Log in `REPORT.md` is "⏳ Pending owner confirmation" until the owner signs.
      Treat any Executor-written human sign-off as unconfirmed.
- [ ] After a fix round, read the remote branch head (`git ls-remote`) and confirm it differs from
      the commit you already reviewed before re-reviewing.
- [ ] Verdict goes in chat: `READY` or a numbered fix list. The owner merges.
- [ ] After the owner reports a merge, confirm on `origin/main` before deploying or deleting
      the branch. Re-read the PR state live before deleting.

## 4. Common mistakes

| Mistake | Fix |
| :-- | :-- |
| Spec for something already shipped | Probe the live system first (§1). |
| Cutting a branch from `main` while a prerequisite PR is still open | Stop and wait for the merge. |
| Report says "done" with no command output | Ask for the literal command and its result. |
| `git commit` and `git push` issued in parallel | Run in sequence, then check `git ls-remote`. |
| Chaining a push, a heredoc body and a branch delete in one command | Split into separate calls. |
| Executor writes the human sign-off | Rewrite as "pending"; the owner signs via PR approval. |
| Review run in the owner's checkout | Use a scratch worktree and return the checkout to `main`. |

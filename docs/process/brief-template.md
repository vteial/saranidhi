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

## 2. The handoff (Spec tier)

1. `/plan-done` opens the docs PR that merges the Spec to `main`. The owner merges it.
2. Confirm with `git log origin/main` that the Spec is on `main`.
3. The owner gives the Executor one line: `/spec-run <spec-id>`.
4. Do not stack PRs. The Executor cuts `sprint/<spec-id>` from up-to-date `main`.

## 2b. Brief-tier format (owner decision 2026-12-22)

For Brief-tier units (`collaboration-guardrails.md` §3) the Operator writes the brief in chat, never
in the repo. Give it twice in the same reply: a **Formatted** version to read and a **Raw** version in
one copyable code block. Adapted from Nidhi Seermai's `docs/process/brief-template.md`.

Sections, in order:
1. **Header:** item id (`TSK-...` or backlog row), title, Executor surface, base (fresh `origin/main`;
   the Executor reports the sha it branched from), branch name.
2. **Goal**, with the root cause for a defect, and what must NOT change.
3. **DELIVERABLES**, numbered. Each has *Do* and *Acceptance*; an acceptance is a command and its
   expected output, a grep, or a test name. "Never invent" style rules get a testable check.
4. **FILES THE PR MAY TOUCH:** an allow-list. Always allow `CHANGELOG.md` and `SPRINT_TRACKER.md`.
5. **DO NOT:** the traps for this item (neighbouring work, tempting refactors, engine files).
6. **RULES:** local green before the PR; RT (EN + pure Tamil via ARB, Tamil mode eyeballed) for any
   user-facing string; push by explicit branch name; commit then push in sequence; never merge or tag.
7. **VERIFY BY EYE** (UI items): screens, widths (375, 768, 1280 px), EN and TA, light and dark.
8. **PR BODY REQUIREMENTS:** the full report in the PR body (base sha, deliverable-by-deliverable
   acceptance outputs, `just validate-local` summary, screenshots for UI), then STOP.

Size rule: one item, one branch, one PR. More than about six deliverables or two areas means split it,
or move it to the Spec tier.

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

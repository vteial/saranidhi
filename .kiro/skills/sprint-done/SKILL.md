---
name: sprint-done
description: >-
  RETIRED 2026-12-22 for Saranidhi (PRJ-001): sprints are retired and the release is the
  container. Use only to explain the retirement when the user runs /sprint-done.
---

# Skill: /sprint-done — RETIRED (2026-12-22)

Owner decision 2026-12-22 (process re-validation, decision 4): **sprints are retired; the release
is the container.** The plan for the next release is the table in `RESUME.md`; each unit of work
is one row in `SPRINT_TRACKER.md` and closes inside its own build PR. Completed sprints 0 to 47 stay
as history.

If invoked: say it is retired. Per-unit close-out rides the build PR; leftovers go into the batched tidy.

The text below is the pre-retirement procedure, kept for reference only.

---


# Skill: Sprint Closeout (`/sprint-done`)

> **Changed 2026-12-22 (owner decision):** per-unit close-out now rides the build PR and
> `STATUS.md` (step 4) and the portfolio refresh (step 4.5) move to `/release-update`. Use this
> skill only to close the sprint container (steps 1–3, 5).

## Objective
Close a sprint whose work has been **verified and merged**: archive completed items, update the
historical CHANGELOG, synchronize `STATUS.md`, and open the closeout as a docs PR the **owner
merges**. Runs on the **Operator** (Kiro Web). The counterpart to `/sprint-start`.

## Trigger Patterns
- `/sprint-done` · `/sprint-done <SPRINT-NN>` · "close out the current sprint", "wrap up the sprint"

## Steps
### 0. State guard (phase-aware)
- **Any sprint item still in review (open, unmerged PR) ⇒ ALERT + HOLD:** "PR #NN for `<task>` is still open — closing now would record undelivered work. Merge via `/review-pr` first, or confirm a carry-forward."
- **Items `✅ Done` with merged PRs ⇒ proceed.**
- **No active sprint / already closed (redundant) ⇒ skip + continue.**
- Never mark a sprint delivered for work that isn't merged to `main`.

### 1. Inspect root `SPRINT_TRACKER.md`
- Read the Current Sprint; identify `✅ Done` items and any carry-forwards (🔨/🔍/👀/📋).

### 2. Archive the sprint
- Move the finished sprint into the **Delivered Sprints Archive**. Seed the next sprint block (increment id, next window). Carry forward incomplete items.
- **Leave historical checkboxes with their original command names** — don't rewrite past audit history.

### 3. Update `CHANGELOG.md`
- Move `[Unreleased]` items under the sprint's entry; reset `[Unreleased]` with empty categories. (A version bump + tag is a `/release-*` step, not here.)

### 4. Synchronize `STATUS.md` (PRJ-001)
- Update root `STATUS.md`: `Last Updated` = today; `Latest Deliveries & Business Wins` = the closed sprint's achievements; `Current Focus & Next Milestone` = the newly planned goal. Keep the cetana 35-line schema.

### 4.5 Refresh the portfolio dashboard (event-driven)
- STATUS.md just changed, so regenerate the owner's personal portfolio dashboard **in the same step** — the mutation and the view-refresh stay together so the dashboard can't go stale.
- Run via the gitignored `_my_works` symlink so the call is an **in-repo relative path** (Saranidhi stays self-contained — it only triggers "refresh"; the generator, in `~/my-works`, is the one that knows the sibling repos' paths):
  ```bash
  python3 _my_works/portfolio/generate.py   # reads projects.json -> rewrites site/portfolio/index.html
  ```
- **Non-fatal:** if `_my_works` is absent (the symlink is a per-machine personal convenience, never committed) skip with a one-line note — the closeout must not fail because a personal dashboard isn't set up on this machine.
- This is the authoritative refresh; a low-frequency backstop cron only catches out-of-band manual STATUS edits.

### 5. Validate & open the closeout PR
```bash
just validate-docs
git checkout -b docs/closeout-<SPRINT-NN>
git add SPRINT_TRACKER.md CHANGELOG.md STATUS.md
git commit -m "docs(governance): closeout <SPRINT-NN>"
git push -u origin docs/closeout-<SPRINT-NN>
gh pr create --base main --head docs/closeout-<SPRINT-NN> --title "docs(governance): closeout <SPRINT-NN>" --body "<summary>"
```
- `docs/*` branch → **no Vercel deploy**. The **owner merges**.

## Rules
- **Operator / Kiro Web only** — closeout is docs; Operator never merges or tags.
- **Never mark undelivered work as done** — an open PR for a sprint item ⇒ HOLD.
- Keep `SPRINT_TRACKER.md` + `CHANGELOG.md` + `STATUS.md` in lockstep.
- STATUS.md edits here feed the owner's personal cetana portfolio dashboard (PRJ-001 row).
- **Portfolio refresh is event-driven, not timed** (step 4.5): STATUS.md changing is exactly what re-renders the dashboard, via the gitignored `_my_works` symlink (relative in-repo path → self-containment preserved). Non-fatal when the symlink is absent.
- **State-guard:** redundant ⇒ skip+continue; unmerged-item gate ⇒ alert+HOLD.

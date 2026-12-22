---
name: sprint-update
description: >-
  RETIRED 2026-12-22 for Saranidhi (PRJ-001). Close-out now rides the build PR and STATUS.md moves
  to /release-update. Use only to explain the retirement when the user runs /sprint-update.
---

# Skill: Sprint Update — RETIRED (2026-12-22)

**Do not run this as a separate step.** Owner decision 2026-12-22 (process re-validation, decision 2):
- Per-unit doc updates ride the **build PR** (CHANGELOG, tracker ✅ Done, backlog row, user guide,
  smoke scenarios, architecture, testing plan). See `docs/process/dev-workflow.md` "Close-out".
- `STATUS.md` and the portfolio refresh run at **`/release-update`**.
- `project-valuation-report.md` and `project-evaluation.md` are **frozen**.

State guard: if invoked, say it is retired, check the last merged build PR carried its close-out, and
put anything missing into the next batched docs PR.

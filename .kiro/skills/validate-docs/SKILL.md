---
name: validate-docs
description: >-
  Audits Saranidhi (PRJ-001) docs — broken links/anchors + per-section freshness stamps
  (`Last verified` / `> Reviewed:`). Mirrors `just validate-docs`. Use when the user runs
  /validate-docs or before a docs PR, the build PR's close-out, or a release docs PR.
---

# Skill: Validate Docs (`/validate-docs`)

## Objective
Catch broken links/anchors and stale freshness stamps across the docs tree before a docs PR.
Mirrors `just validate-docs`.

## Trigger Patterns
- `/validate-docs` · "audit the docs", "check doc links", "docs freshness"

## Steps
```bash
just validate-docs          # non-strict (stale stamps warn)
just validate-docs --strict # release-update mode (stale stamps error)
python3 scripts/validate_docs.py --selftest
```
Checks tracked Markdown files outside the frozen trees (`scripts/validate_docs.py` +
`scripts/validate-docs.config.json`): broken intra-repo links and anchors (GitHub heading slugs and
HTML `<a id/name>` anchors), durable-doc freshness stamps (`> **Reviewed:** vX.Y.Z-web` or
`Last verified: YYYY-MM-DD`) compared against the latest `-web` prod tag, and deprecated lifecycle
command names outside the allowlist.

## Rules
- The pre-flight gate before docs PRs, build PRs that carry close-out edits, and the release docs PRs.
- Read-only audit — reports; it does not rewrite stamps (that's the lockstep skills' job).
- Honor the owner's doc convention: every durable doc carries its canonical `~/...` self-path + per-section verified dates.

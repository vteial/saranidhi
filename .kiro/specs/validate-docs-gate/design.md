<!--
  Canonical path: ~/dev-home/personal/saranidhi/.kiro/specs/validate-docs-gate/design.md
  Last verified: 2026-12-22 (main at 759c6d2).
-->
# Real validate-docs Gate — Design

| Property | Value |
| :--- | :--- |
| **Spec ID** | `validate-docs-gate` |
| **CONF** | `n/a` |
| **Surface** | Executor (Antigravity) — build and local verify |

---

## 1. Approach
One small, dependency-free Python script, driven by a JSON config, run three ways: by hand
(`just validate-docs`), inside `just validate-local`, and in a separate docs-only workflow. Python
stdlib only keeps CI cheap (no Flutter setup, no `pip install`) and matches the owner's other repos,
which already use Python scripts for tooling (Nidhi Seermai, Arivagam Lab). A Dart script was
considered; it would need the Flutter SDK in the docs job and is slower to start. Decision: Python.

## 2. Files in scope (the complete list)
| File | Change |
| :--- | :--- |
| `scripts/validate_docs.py` | New. The gate, with `--strict` and `--selftest`. |
| `scripts/validate-docs.config.json` | New. Frozen globs, exempt globs, durable list rules, deprecated-name allowlist with reasons. |
| `justfile` | `validate-docs *args` runs the script; remove the placeholder echo lines; update the header comment. |
| `scripts/validate-local.sh` | Final step: self-test plus gate (non-strict). |
| `.github/workflows/docs-check.yml` | New. Docs-only PR job. |
| `BACKLOG.md` | Re-target the 8 broken `SPRINT_TRACKER.md` anchors (R8.1); mark the `TSK-docsgate-01` row done with the PR number. |
| Durable docs missing a stamp | Add a stamp line only: `docs/deployment/icloud-sync-testing.md`, `mobile-release-guide.md`, `offline-verification.md`, `pocketbase-hosting.md`, `store-listing.md`, `docs/reference/third-party-comparison.md`, `docs/testing/qa-verify-agent-prompt.md`, `docs/testing/smoke-test-results.md`, `RESUME.md`, `STATUS.md` (the exact set is whatever the first gate run reports; templates are exempt). |
| `docs/process/dev-workflow.md`, `docs/process/dx-commands.md`, `.kiro/skills/validate-docs/SKILL.md`, `RESUME.md`, `docs/process/docs-cleanup-plan.md`, `docs/process/toolchain-lockfile-plan.md` (only if it names the stub) | Describe the real gate (R7.5); mark Wave 4 done. |
| `AGENTS.md` | One line under Stack calibration: `just validate-docs` is a real gate. |
| `CHANGELOG.md`, `SPRINT_TRACKER.md` | Governance lockstep (TG). |

Nothing else. In particular `ci.yml`, `ci-full.yml`, `pubspec.*`, everything under `lib/`, `test/` and the frozen trees stay unchanged.

## 3. Config shape (`scripts/validate-docs.config.json`)
```json
{
  "frozen": ["docs/process/sprints/**", "docs/testing/releases/**"],
  "link_exempt": ["docs/process/templates/**"],
  "stamp_exempt": ["docs/research/**", "docs/process/templates/**"],
  "durable_root": ["README.md", "CONTRIBUTING.md", "AGENTS.md", "RESUME.md", "STATUS.md",
                   "SPRINT_TRACKER.md", "BACKLOG.md", "AI_COLLABORATION_FRAMEWORK.md",
                   "ANTIGRAVITY_ONBOARDING.md"],
  "durable_globs": ["docs/**/*.md"],
  "prod_tag_regex": "^v(\\d+)\\.(\\d+)\\.(\\d+)-web$",
  "deprecated_names": ["/start-sprint", "/finish-sprint", "/delegate", "/sprint-finish",
                       "/project-update", "/release-complete"],
  "deprecated_allow": [
    {"path": "CHANGELOG.md", "reason": "history"},
    {"path": "SPRINT_TRACKER.md", "reason": "completed sprint checklists keep original names"}
  ]
}
```
The list above is illustrative; the Executor completes `deprecated_allow` from R5.2 with a reason on
every entry. Glob matching uses `fnmatch` on POSIX-style repo paths (`**` treated as any path).

## 4. Algorithm
1. `files = git ls-files '*.md'`; drop `frozen`; build `anchors[file]` once per file: parse headings
   outside fences, slug with the GitHub rule (R3.1), add `-1`, `-2` for duplicates, and add every
   `id="..."` or `name="..."` found in `<a ...>` tags.
2. **Links:** for each non-exempt file, strip fenced blocks and inline code, then match links with the regex
   `\]\(([^)\s]+)\)` (HTML `<img src>` tags are out of scope). Skip `http`, `mailto:`; resolve the rest relative
   to the file (a leading `/` is relative to the repo root). Missing path is an error with the line number.
3. **Anchors:** for a link to a tracked `.md` with `#frag`, require `frag.lower()` in `anchors[target]`.
4. **Stamps:** for each durable file (root list plus globs, minus `stamp_exempt` and frozen), search
   the whole file for the two stamp forms (R4.1). Compare `Reviewed` to the latest prod tag (R4.3).
5. **Deprecated names:** substring search per line, skipping fenced blocks only for files that are not
   allowlisted (allowlisted files are skipped entirely).
6. Print grouped findings (R1.5); exit per R1.4.

## 5. Docs Check workflow (`docs-check.yml`)
`on: pull_request` to `main`, `paths:` as in R7.3. One job on `ubuntu-latest`: `actions/checkout`
with tags fetched (`fetch-depth: 0` is acceptable for this small repo), `python3 scripts/validate_docs.py --selftest`,
then `python3 scripts/validate_docs.py`. No Flutter, no cache. Deployment-quota note: Actions minutes
only; no Vercel deployment is created (docs branches are denied by `vercel.json`).

## 6. Risks
- **Slug mismatch with GitHub** (Unicode letters such as `ḍ`, emoji, em dashes): the self-test pins
  known cases from the current tracker headings. A false positive here would block docs PRs, so on any
  doubt the Executor STOPs and reports the heading and link rather than adding an allowlist.
- **Stamp policy friction:** a docs PR touching a durable doc is not forced to bump its stamp (only
  staleness against the prod tag warns), so ordinary docs PRs stay cheap. Strict mode is for `/release-update`.
- **Tag window:** between the owner tagging a release and `/release-update` merging, warnings appear; this is the intended red flag.
- **Python version drift:** Python 3.9 compatibility is required; avoid `match` statements and `X | Y` type syntax.

## 7. Open questions
- **OQ-1** Converge `Last verified: DATE` and `> **Reviewed:** vX.Y.Z-web` into one stamp form? Lean: no; both exist for different reasons (per-section date vs per-release review). A later Spec if the owner wants it.
- **OQ-2** Should Docs Check become a required status check? Lean: yes after two clean weeks; owner action in the repository ruleset.

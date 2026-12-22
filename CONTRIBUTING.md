# Contributing to Saranidhi

> **Reviewed:** v1.13.0-web · Last verified 2026-12-22. Process and authority rules: [`AGENTS.md`](AGENTS.md). Current state: [`RESUME.md`](RESUME.md).

Thank you for your interest in contributing to Saranidhi!

---

## Development Setup

See [docs/process/dev-setup.md](docs/process/dev-setup.md) for full environment setup instructions (macOS).

**Quick start:**
```bash
git clone https://github.com/vteial/saranidhi.git
cd saranidhi
just setup-local      # flutter pub get + build_runner codegen, then env-doctor
just start-local      # Flutter web dev server
just validate-local   # analyze --fatal-infos + test (coverage 19%) + build web
```
Flutter is pinned to **3.47.5** and `pubspec.lock` is committed; see `docs/process/dev-setup.md`.
Without `just`, the underlying commands are in `scripts/` and the `justfile`.

---

## Branch Strategy

| Type | Pattern | Example |
|------|---------|---------|
| Spec build (gets a Vercel preview) | `sprint/<spec-id>` | `sprint/lockfile-commit` |
| Bug fix or CI fix (preview) | `fix/<topic>` | `fix/ci-pin-flutter` |
| Release (preview) | `release/vX.Y.Z` | `release/v2.0.0` |
| Documentation (no deploy) | `docs/<topic>` | `docs/wave1-stale-docs-refresh` |
| Planning (no deploy) | `plan/<topic>` | `plan/v2-scope` |

**Rules:**
- Always branch from `main`
- Never push directly to `main` or `prod`
- One PR per unit of work; fixes found in review go on the same PR
- Open every PR against `main`; do not stack PRs on each other's branches
- The owner is the sole merge and tag authority; contributors and agents open PRs only

---

## Code Standards

- **Linting:** `very_good_analysis` — zero issues on `flutter analyze --fatal-infos`
- **Formatting:** `dart format .` (enforced by lefthook pre-commit)
- **Imports:** dart → third-party → blank line → own-package (`package:saranidhi/`)
- **No `dynamic`** except where framework-mandated
- **Feature structure:** `lib/features/<name>/domain/`, `data/`, `presentation/`, `providers/`

---

## Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(scope): <short description>
```

| Type | Use For |
|------|---------|
| `feat` | New feature |
| `fix` | Bug fix |
| `chore` | Maintenance, config |
| `refactor` | Code restructuring |
| `test` | Adding/updating tests |
| `docs` | Documentation only |
| `ci` | CI/CD changes |

---

## Pull Request Process

1. Ensure `flutter analyze --fatal-infos` passes (zero issues)
2. Ensure `flutter test` passes (all green)
3. Ensure `flutter build web` compiles
4. Update `SPRINT_TRACKER.md` if completing a sprint task
5. PR description should include: what changed, how to verify, any blockers
6. Wait for CI to pass + Vercel preview to deploy
7. Verify visually on Vercel preview URL before requesting merge

---

## Testing

- **Domain logic:** Unit tests required for all calculators and pure functions
- **Widget tests:** Encouraged for new presentation widgets
- **Integration tests:** For critical user flows (onboarding, breath entry)
- **Coverage threshold:** ≥ 20% (enforced by CI)

Run tests:
```bash
flutter test                          # All tests
flutter test test/features/astro_engine/  # Specific directory
flutter test --coverage               # With coverage report
```

---

## Architecture

See [`.kiro/design.md`](.kiro/design.md) for full architecture documentation.

Key principles:
- **Local-first, zero-backend** — no user data on developer servers
- **Pure Dart domain layer** — all Vedic calculations offline, testable
- **Feature-first structure** — each feature is self-contained
- **Responsive** — two-column ≥600px, single-column on mobile

---

## Kiro AI Integration

This project uses [Kiro](https://kiro.dev) for AI-assisted development:

- **`AGENTS.md`** — Entry point: roles, process, standing Definition-of-Done criteria
- **`RESUME.md`** — Where the project stands; read first when returning after a break
- **`.kiro/steering/`** — Auto-loaded rules (`collaboration-guardrails.md`, `executor-antigravity.md`, `saranidhi-spec.md`, `test-authoring.md`)
- **`.kiro/specs/<id>/`** — Kiro Specs: the contract for each unit of work
- **`.kiro/product.md`** — Product requirements
- **`.kiro/design.md`** — Technical design
- **`.kiro/structure.md`** — File structure map

---

## Questions?

Open an issue or reach out to the maintainer (@vteial).

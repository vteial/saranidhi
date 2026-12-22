<!-- Canonical path: ~/dev-home/personal/saranidhi/docs/process/toolchain-lockfile-plan.md -->

# Toolchain Pin, Lockfile and Dart 3.14 Upgrade — Plan

> **Status:** PROPOSED 2026-12-22. Nothing below the "Done" list is built. Both items are
> sprint deliverables (CI and deploy pillar): each needs a Spec via `/plan-start`, then
> `/spec-run`. **Last verified:** 2026-12-22 against `main` after #328.

## What happened

CI and the Vercel build both installed Flutter from the floating `stable` channel. Stable moved to
Dart 3.14.4 and `flutter pub get` began failing (freezed 3.x, riverpod_generator 4.x and analyzer
ranges no longer overlap). `pubspec.lock` is gitignored, so every CI and Vercel run resolves
dependencies fresh. The last green CI on `main` was 2026-10-27; docs-only merges skipped CI, so
the break stayed hidden until #326 touched a non-ignored path.

**Done:** #328 pinned Flutter 3.47.5 (Dart 3.13.4) in `ci.yml` and `ci-full.yml`. PR #329 pins it in
`scripts/vercel_build.sh`. Until #329 merges, any Vercel build of a code branch can fail the same
way. Production still serves the last good build.

**Standing rule until the upgrade lands:** do not run `brew upgrade --cask flutter` on a machine
you build Saranidhi on. Local, CI and Vercel must all use 3.47.5.

## Plan A — Commit `pubspec.lock` (**DONE** — `lockfile-commit` / `TSK-lockfile-01`)

Why: `publish_to: 'none'` makes this an application. Reproducible builds are the norm for apps, and
this outage was a floating resolve. The lock only matches the SDK that produced it, so the lock and
the Flutter pin move together.

Steps (Spec id suggestion: `lockfile-commit`):
1. Remove `pubspec.lock` from `.gitignore`.
2. On a clean checkout with Flutter 3.47.5, run `flutter pub get`; commit the generated lock only
   (not the `ios/Flutter/*.xcconfig` noise `pub get` can touch).
3. CI and Vercel use `flutter pub get --enforce-lockfile` so a drift between `pubspec.yaml` and the
   lock fails the build instead of silently re-resolving. Verify the flag with the pinned SDK first.
4. `scripts/vercel_ignore_build.sh` already lists `pubspec.lock`, so lock changes trigger a build.
5. Document in `docs/process/dev-setup.md`: change dependencies, run `flutter pub get`, commit the lock.

Definition of done: a clean-worktree `flutter pub get` leaves `git diff --exit-code pubspec.lock`
clean; `just validate-local` green except the 4 known CloudKit failures; CI green; the Vercel
preview builds.

Cost and risk: lock diffs appear in dependency PRs; they are reviewable noise. No behaviour change.

## Plan B — Upgrade the dependency set for the current Dart (after v2.0.0)

Timing: **after v2.0.0 ships.** The pin holds indefinitely, and a dependency upgrade mid-release puts
engine-adjacent code generation at risk for no user gain. Exception: if the owner's toolchain must
move sooner (for example a new Mac, or an Xcode requirement), do it then.

Known from the CI failure (not yet tested locally): the resolver pointed at `freezed 4.x`
(suggestion `flutter pub add dev:freezed:^4.0.3`) and at `riverpod_generator >=4.0.9`, which needs
analyzer 13 to 15. `drift_dev ^2.34.0` and the `sqlparser 0.44.5` override must also resolve in the
same analyzer range. Other majors that may block on a newer SDK are unverified: `share_plus ^10`,
`file_picker ^8`, `flutter_local_notifications ^18`, `go_router ^17`.

Steps (Spec id suggestion: `toolchain-dart-3-14`):
1. **Spike, time-boxed, throwaway branch.** Clone a separate Flutter SDK into `$KIROCREW_SCRATCH`
   (never touch the Homebrew install). `flutter pub upgrade --major-versions` and record the
   resolved set. Output: a table of package, old, new, breaking-change notes. Decide go or no-go.
2. **Regression-first:** the golden-fixture gate (`test/golden/`, 37 cases and 7 independent
   literals) must pass byte-unchanged. Generated code (freezed, riverpod, drift) is gitignored, so
   regeneration with new generators must not change behaviour. Confirm with the full suite.
3. Update `pubspec.yaml` constraints, regenerate the lock (Plan A makes this reviewable), fix
   generator-driven source changes only where the compiler requires them.
4. Raise the SDK constraint in `pubspec.yaml`, set `flutter-version` in all three CI steps and in
   `vercel_build.sh` to the new version, and update `docs/process/dev-setup.md`.
5. Verify: `just validate-local` (analyze `--fatal-infos`, tests with coverage at least 19%, web
   build), integration gate, a Vercel preview build, and the owner's smoke on the preview.

Out of scope: feature work, schema changes, engine files. The diff in `lib/features/astro_engine/`
must be empty (engine firewall).

Rollback: revert the PR; the 3.47.5 pin and lock return together.

## Order

1. Merge #329 (Vercel pin) after its preview builds.
2. Plan A, then v2.0.0 work (E2E integration testing, `/release-start`).
3. Plan B spike after v2.0.0 is tagged.

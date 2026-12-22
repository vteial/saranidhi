---
inclusion: auto
---

# Saranidhi — Steering Rules & Guardrails

> This file auto-loads into every Kiro session. It contains ONLY rules,
> constraints, and conventions that must be followed at all times.
> For architecture details, see `.kiro/design.md`.
> For product requirements, see `.kiro/product.md`.
> For file structure, see `.kiro/structure.md`.

---

## 1. Strict Exclusions (NEVER do these)

- No server-side database (no Supabase, no Firebase Firestore, no custom backend)
- No third-party analytics that leak user data
- No social features or user-to-user interaction
- No developer-owned cloud storage of user data
- No usage of `dynamic` type except where framework-mandated
- No `IntrinsicHeight` widget (causes layout issues)
- No `git push --force` to main/prod branches
- No modifications to files outside assigned scope (e.g. an Executor flagged for a test-only run touches only `test/`)

## 2. Architecture Constraints

- **Local-first, zero-backend** — all data on-device or user's own cloud
- **Privacy guarantee** — user data never touches developer infrastructure
- **Offline-capable** — all Vedic calculations are pure Dart, zero network dependency
- **Cloud backup** — ONLY to user's OWN iCloud/Google Drive account

## 3. Code Conventions

- **Linting:** `very_good_analysis` — zero issues on `flutter analyze --fatal-infos`
- **Import ordering:** dart → third-party packages → blank line → own-package (`package:saranidhi/`)
- **State management:** Riverpod 3 (`NotifierProvider`, `FutureProvider`) — no `StateProvider` (deprecated)
- **Models:** Freezed + json_serializable for entities
- **Local variables:** Use `var` (not `final`) only when value changes; prefer `final`
- **Responsive layout:** Two-column on medium+ devices (>=600px), single-column on narrow
- **Feature structure:** `lib/features/<name>/domain/`, `data/`, `presentation/`, `providers/`
- **Generated files:** `*.g.dart`, `*.freezed.dart` excluded from git (CI runs `build_runner`)
- **Localization:** `lib/l10n/generated/` committed; `flutter: generate: true` in pubspec

## 4. CI Quality Gates

- `flutter analyze --fatal-infos` — zero issues (errors, warnings, AND infos)
- **Tier 1 (`ci.yml`, PRs):** `flutter analyze` + domain/provider `flutter test` + `flutter build web`
- **Tier 2 (`ci-full.yml`, merge/main→prod):** `flutter test --coverage` — ALL tests pass + **≥ 19% coverage** (`THRESHOLD=19`; re-raised 18→19 in Sprint 36 Task 36.5 after Sprint 35 somatic tests landed)
- **Integration Tests (Web)** (`ci-full.yml`): `flutter drive` via ChromeDriver — **blocking gate again** as of Sprint 36 Task 36.1 (was `continue-on-error` for v1.5.0). Broader UI/E2E coverage is owed to the dedicated Playwright repo (`vteial/saranidhi-e2e`).
- Never expand CI scope (new triggers) without first validating existing tests pass (v1.2.1 lesson).

## 5. Sprint Protocols

> **Current protocol names** (`{phase|domain}-{action}`; the process doctrine lives in
> [`collaboration-guardrails.md`](./collaboration-guardrails.md)):
> `/plan-start` · `/plan-done` · `/sprint-start` · `/spec-run` · `/verification-done` ·
> `/review-pr` · `/sprint-done` · `/sprint-update` · `/release-start` ·
> `/release-finish` · `/release-update`. The old names (`/plan`, `/sprint-finish`,
> `/delegate`, `/start-sprint`, `/finish-sprint`, `/project-update`, `/release-complete`)
> are **deprecated**. Full mapping: [`docs/process/PROCESS_MIGRATION.md`](../../docs/process/PROCESS_MIGRATION.md) §4.

- `/plan-done` — authors the Kiro Spec (`.kiro/specs/<id>/`) and **merges it to `main`**
  (merge-first) so `/spec-run` is a clean one-liner; for correctness-critical sprints the
  the Operator authors the EARS-DoD spec, the Executor implements it (tool→role mapping in `collaboration-guardrails.md` §2).
- `/sprint-start` — open the sprint container; branch from main, flip tracker to "In Progress".
- `/spec-run <id>` (Executor) — implement on `feat/`, run local suite GREEN, open PR,
  emit Human Verification Plan, **STOP**. Never merges.
- `/review-pr <PR>` — the human gate: CI + EARS DoD per-criterion + verification record.
  **Kiro never merges — owner merges.**
- **Close-out rides the build PR** (owner decision 2026-12-22): CHANGELOG, tracker (✅ Done, this
  PR), backlog row and any user-guide / smoke / architecture / testing-plan edit go in the build PR.
- `/sprint-done` — close the sprint container only (no per-unit close-out PR).
- `/sprint-update` — **retired**; `STATUS.md` and the portfolio refresh move to `/release-update`.
- Valuation and evaluation reports are **retired and frozen**; no hours bookkeeping.

## 6. Deployment

| Environment | Branch | URL |
|-------------|--------|-----|
| Production | `prod` | saranidhi.vercel.app |
| Staging | `main` | saranidhi-staging.vercel.app |
| Preview | **code** branches (`sprint/*`, `release/*`, `fix/*`) | Auto-generated Vercel URL |

- **Deployment quota (Vercel Hobby 100/day):** a skipped `ignoreCommand` build still
  counts as a deployment; two Vercel projects double each push. `vercel.json`
  `git.deploymentEnabled` denies `docs/**` + `plan/**` (never deploy). Keep the deny-list
  in sync with the branch-naming convention. Full rationale in
  [`collaboration-guardrails.md`](./collaboration-guardrails.md) §7–8.

## 7. Platform Notes

- **iOS/macOS:** CloudKit sync via MethodChannel (native Swift plugins)
- **Web:** Drift uses WebAssembly SQLite (`sqlite3.wasm` + `drift_worker.js`)
- **Notifications:** `flutter_local_notifications` — iOS/macOS/Android only, web is no-op
- **File sharing:** `share_plus` — cross-platform share sheet for data export
- **File picking:** `file_picker` — JSON file selection for data import
- **iCloud entitlements:** Already committed; requires Apple Developer account to activate
- **Nakshatra calculation:** Pure Dart Jean Meeus ELP 2000/82 (Moon longitude) + Lahiri Ayanamsa — zero network dependency
- **OnboardingGuard:** Wraps OnboardingScreen in `Navigator` widget for web picker dialog support (MaterialApp.builder renders above GoRouter)
- **Onboarding flow:** 4 steps — Welcome → Find Your Bird (dual-path: know nakshatra / calculate from DOB) → Your Location → Data Storage
- **Preset cities:** Indian only (Chennai, Mumbai, Delhi, Bangalore, Hyderabad, Kolkata)
- **Pre-onboarding intro:** IntroScreen shown via OnboardingGuard before 4-step onboarding. Uses `introSeenProvider` (NotifierProvider) + Navigator ValueKeys for proper widget replacement.
- **About/User Guide:** About card uses `package_info_plus` for version, `url_launcher` for email/website/privacy links. Privacy Policy served as locale-aware static HTML (`privacy-en.html` / `privacy-ta.html`) via `Uri.base.origin`.
- **Reusable UX widgets (`lib/core/widgets/`):** `EmptyStateWidget` (empty states), `ShimmerLoading` (loading skeleton), `ErrorBoundary`/`ErrorFallback` (error handling). Use these instead of `CircularProgressIndicator` for loading or blank screens for errors.
- **Analytics reactivity:** All analytics `FutureProvider`s watch `journalEntriesProvider.future` to auto-refresh. Never add a new analytics provider without this dependency.
- **Timezone derivation:** Never hardcode `utcOffset`. Use `TimezoneUtils.offsetForLocation(lat, lng)` which handles Indian bounding box (IST) and longitude-based approximation for other locations.
- **Profile location:** Use `profileLocationProvider` (FutureProvider) for cached access to profile lat/lng. Invalidate both `profileLocationProvider` and `dashboardDataProvider` after any profile location/birth star change.
- **Safari compatibility:** Never use `canvasKitVariant: "chromium"` in `flutter_bootstrap.js`. Never add COOP/COEP headers — Drift WASM works without them using fallback worker mode.
- **Keyboard shortcuts (web):** Use `CallbackShortcuts` + `Focus(autofocus: true)`, NOT `KeyboardListener` with inline `FocusNode`.
- **Haptic feedback:** Use `HapticFeedback.lightImpact()` / `.mediumImpact()` from `flutter/services.dart` — automatically no-op on web.
- **Night schedule:** Always compute and display night yamas (Y6–Y10) regardless of current time. Active marker only highlights during actual nighttime.
- **What's New screen:** Version tracked via SharedPreferences key `whats_new_last_seen_version`. Update `_currentWhatsNewVersion` constant in `whats_new_screen.dart` each release. Uses `shouldShowWhatsNewProvider` for conditional display.
- **Streak celebrations:** `isStreakMilestone(streak)` checks milestones [7, 30, 100, 365]. Trigger `showStreakCelebration(context, milestone)` when streak reaches a new milestone.
- **Breath presets:** `breathPresets` list in `breath_presets.dart`. Add new presets by appending `BreathPreset(...)` entries. PresetSelector widget auto-renders all presets from this list.
- **Pin/star entries:** `isPinned` column on `SaraKalaiJournal` table. Requires DB migration for existing installs (add column with default false).
- **ActionWindow enum:** `fromBirdState(PakshiState)` mapping — Ruling/Walking→Artha, Eating→Kriya, Sleeping/Dying→Yoga. Sushumna aligned ONLY in Yoga window.
- **Trilingual nakshatra lists:** Always use `NakshatraL10n.trilingualDisplay()` for nakshatra selection (shows "English / தமிழ்"). Never show single-language-only in selection lists.
- **Onboarding language toggle:** IntroScreen + OnboardingScreen must always have EN/TA SegmentedButton accessible for users to switch before completing setup.
- **Hora/Tattva in dashboard:** Compute `activeHora` + `activeTattva` in `dashboardDataProvider` (only when viewing today). Use `_computeHora()` and `_computeTattva()` helpers.
- **Prasanam Oracle:** Dedicated 4th bottom nav tab (`/prasanam`). Uses `OracleCompositeEngine.evaluate()` from Sprint 31. History saved to `PrasanamHistory` Drift table (schema v4). Save is user-initiated (not auto-save). Oracle history co-located on Prasanam screen (not Explore tab).
- **Bottom navigation:** 4 tabs — Home | Journal | Oracle | Analytics. Settings via top-right gear icon (pushed route).
- **Prasanam sacred UX (future):** Post-v1.4 planned — cooldown period, pre-query breath ritual, daily limit, deity invocation prompt, session quality scoring. Current implementation is informational friction only (intention animation + window status banner).

---

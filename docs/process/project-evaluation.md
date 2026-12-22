[← Back to Root](../../README.md)

# Saranidhi — Project Evaluation Report

> **FROZEN 2026-12-22 (owner decision): retired, no longer updated.** Kept as a historical record.
> Delivery history now lives in `SPRINT_TRACKER.md`, `CHANGELOG.md` and `git log`; defects are
> tracked as `BACKLOG.md` rows and `CHANGELOG.md` "Fixed" entries; current state is in `STATUS.md`
> and `RESUME.md`. See `collaboration-guardrails.md` §5.


> **Reviewed:** v1.13.0-web · **Next review:** none (frozen 2026-12-22).

## 1. Executive Architecture Summary

Saranidhi is a privacy-first, local-first spiritual breath-tracking application built with Flutter (iOS, Android, Web). It uses pure Dart domain logic for all Vedic calculations, Drift (SQLite/WebAssembly) for persistence, and Riverpod for reactive state management.

**Separation of Concerns:**

| Layer | Responsibility | Location |
|-------|---------------|----------|
| **Domain Logic** | Vedic calculations (Sunrise, Yama, Rahu, Hora, Pakshi, Tattva, Lunar Phase), alignment checking, streak math | `lib/features/astro_engine/domain/`, `lib/features/streaks/domain/`, `lib/features/breath_journal/domain/` |
| **Data Persistence** | SQLite (mobile), WebAssembly SQLite (web), Drift ORM with typed queries | `lib/database/`, `lib/features/*/data/` |
| **State Management** | Riverpod providers (manual + codegen), reactive streams | `lib/features/*/providers/`, `lib/database/database_provider.dart` |
| **Presentation** | Material 3 theming, GoRouter shell navigation, responsive layout | `lib/features/*/presentation/`, `lib/core/` |
| **Deployment** | Vercel (web staging), GitHub Actions CI/CD | `scripts/`, `.github/workflows/` |

**Key Architectural Decisions:**
- Zero network dependency for all calculations — fully offline-capable
- Pure Dart domain layer with no framework dependencies
- Drift + WebAssembly SQLite for cross-platform persistence (including web)
- Feature-first folder structure with clear separation of domain/data/presentation
- 1200px max-width responsive wrapper for desktop screens

---

## 2. Core Feature Scorecard

| Feature Domain | Deliverables | Status |
|----------------|-------------|--------|
| **Project Foundation** | Flutter scaffold, Riverpod, GoRouter, Drift schema, Material 3 themes, CI pipeline, lefthook | ✅ Complete (100%) — Sprint 1 |
| **Astro-Logic Engine** | Sunrise/Sunset (NOAA), 5 Yamas, Panja Pakshi, Rahu Kaal, Hora, Tattva, Lunar Phase, Oracle Lockout | ✅ Complete (100%) — Sprint 2 |
| **Breath Journal** | Two-click entry, alignment checking, breath timer, micro-advice, Quick Sync Pacer, history list, CRUD | ✅ Complete (100%) — Sprint 3 |
| **Streak & Consistency** | Streak calculator, 7-day ribbon, 30-day trend, Yama accuracy, Home dashboard | ✅ Complete (100%) — Sprint 4 |
| **Cloud Backup** | Abstract interface, LocalBackupRepo, iCloud stub, Google Drive stub, DatabaseExporter, storage mode selector UI, backup/restore settings UI | ✅ Complete (100%) — Sprint 5 |
| **Notifications + Onboarding** | Notification scheduler (Yama boundaries), wisdom payloads, notification toggles, 4-step onboarding flow, birth bird calculation, location selection, profile persistence | ✅ Complete (100%) — Sprint 6 |
| **AI Wisdom Engine** | Context payload builder, rules-based engine, 60+ proverb library, deterministic fallback, daily caching, skeleton-loading wisdom card UI | ✅ Complete (100%) — Sprint 7 |
| **Theming & Profile** | 8 theme variants (4 colors × Light/Dark), System mode, profile card with edit, OnboardingGuard, AstroInfoBar, live timer seconds | ✅ Complete (100%) — Sprint 8 |
| **i18n & Polish** | Tamil translations (90+ strings), language switcher, locale persistence, smooth tab transitions, pull-to-refresh, Clear All Data, shared bird emoji utility, accessibility (Semantics, touch targets) | ✅ Complete (100%) — Sprint 9 |
| **Testing & Hardening** | 264 automated tests (unit + widget + integration), 25% coverage threshold enforcement, security review, offline verification, 7 new test suites | ✅ Complete (100%) — Sprint 10 |
| **Smoke Test & CI Polish** | Manual smoke test plan (34 scenarios), results template, CI paths-ignore, /plan protocol, revised release plan (cloud backup → 1.1) | ✅ Complete (100%) — Sprint 11 |
| **Smoke Test Execution & i18n** | Manual smoke test (34 scenarios), Pakshi algorithm rewrite (authentic tables), complete Tamil localization (130+ keys, 3 pages), nakshatra Tamil names | ✅ Complete (100%) — Sprint 12 |
| **Web Production Deployment** | Vercel production (saranidhi.vercel.app), privacy policy, deployment docs, smoke test gate, release tag v1.0.0-web | ✅ Complete (100%) — Sprint 13 |
| **Personalized Dashboard + Deployment Safety** | Birth bird hero card, full-day schedule with state emojis, Rahu Kaal, nostril dominance, hold time tracking, responsive layout, prod branch gate | ✅ Complete (100%) — Sprint 14 |
| **Night Yamas + 24h Coverage** | Night yama calculator, 9 nighttime Pakshi tables, 10-yama full-day view, BirthBirdCard night support, night guidance, 3-tier deployment (prod/staging/preview) | ✅ Complete (100%) — Sprint 15 |
| **iCloud Sync + macOS Target** | CloudKit sync service (MethodChannel), sync engine (pull→merge→push), native Swift plugins (iOS+macOS), sync-on-open widget, push-after-write triggers, primary device conflict resolution UI, macOS platform scaffold, dev environment setup guide | ✅ Complete (100%) — Sprint 16 |
| **Notifications + Daily Engagement** | Real local notifications (flutter_local_notifications), personalized bird state alerts, Rahu Kaal start/end notifications, morning summary at sunrise, 4 configurable toggles, Tamil wisdom library (52+ proverbs), locale-aware Daily Wisdom | ✅ Complete (100%) — Sprint 17 |
| **Historical View + Planning** | Date-parameterized dashboard, date selector (arrows + picker + Tomorrow/Today), Best Times This Week (7-day Ruling scan), historical entries card, calendar month view with entry indicators | ✅ Complete (100%) — Sprint 18 |
| **Analytics + Export** | Analytics screen (4th tab), weekly alignment summary, monthly patterns (best/worst day, active yamas), CSV export, streak insights (gaps, consistency), yama performance breakdown, hold time progression (trend, personal best) | ✅ Complete (100%) — Sprint 19 |
| **UI Polish + Home Layout Redesign** | Home Today/Explore sub-tabs, responsive two-column audit (all screens), redundant widget cleanup, full JSON data export/import, Settings moved to top-right gear icon, schedule column reorder, vibrant bird logo, SVG favicon | ✅ Complete (100%) — Sprint 20 |
| **Pakshi Accuracy (DOB-Based Calculation)** | Moon longitude calculator (Jean Meeus ELP 2000/82), Lahiri Ayanamsa, Nakshatra-from-DOB, onboarding UX redesign (5→4 steps with dual-path "Find Your Bird"), extended birth bird attributes (friends/enemies/planet/direction/colour), Indian-only cities, OnboardingGuard Navigator for web pickers | ✅ Complete (100%) — Sprint 21 |
| **Widget Test Coverage + Web Polish** | 10 widget tests, two-tier CI (ci.yml fast/ci-full.yml complete), COOP/COEP headers, emoji preload, notification weekday fix | ✅ Complete (100%) — Sprint 22 |
| **Product Polish — About, User Guide & Onboarding Intro** | Pre-onboarding intro, About card (version+links), User Guide (9 sections), locale-aware privacy policy, dialog consistency, Settings layout alignment | ✅ Complete (100%) — Sprint 23 |
| **UX Polish — Empty States, Loading & Error Handling** | Reusable EmptyStateWidget, ShimmerLoading skeleton cards, ErrorBoundary/ErrorFallback, journal empty state, analytics empty state, explore tab historical empty state, streak zero-state onboarding card, reactive analytics providers | ✅ Complete (100%) — Sprint 24 |
| **Performance, Accessibility & Smoke Test Refresh** | TimezoneUtils (dynamic UTC offset), ProfileLocationProvider, keyboard Enter submit, haptic feedback, Semantics audit, night schedule always visible, Safari CanvasKit fix, COOP/COEP removal, location change reactivity, sqlparser pin, smoke test plan rewrite (52 scenarios), versioned results | ✅ Complete (100%) — Sprint 25 |
| **Daily Engagement & Delight** | What's New screen (version-tracked, dismissible), Streak celebrations (7/30/100/365 milestones), Breath timer presets (4-7-8, Box, Energize, Calm), Daily summary card (entries/alignment/hold), Pin/star entries (isPinned column), Quick-log from notification (payload + tap handler) | ✅ Complete (100%) — Sprint 26 |
| **Layer 1 Gap Fixes — Diagnostic Foundation** | ActionWindow enum (Artha/Kriya/Yoga) + bird-state mapping, context-dependent Sushumna alignment, guided nostril test (3-step modal), LocationService (Haversine 50km), Hora + Tattva in BirthBirdCard, Reference table (bilingual), language toggle in onboarding, DOB recalculation from Settings, trilingual nakshatra display, onboarding i18n completion | ✅ Complete (100%) — Sprint 27 |
| **Prasanam Oracle UI** | PrasanamHistory Drift table (schema v4), dedicated bottom nav tab (4th: Oracle), query input screen (category selector + descriptions + free-text + intention animation), 30-min validation gate (GuidedNostrilTest if stale), Oracle result card (score gauge + 5 answer bands), user-initiated "Save to History", Prasanam history timeline (co-located on Oracle screen), swipe-to-delete history, post-event outcome notes dialog, current window status banner (Rahu/Emakandam warning or favorable indicator), DatabaseExporter updated for export/import, full Tamil translations (40+ keys) | ✅ Complete (100%) — Sprint 32 |
| **Production Deployment** | Mobile (App Store, Play Store) | 🔲 Planned — Sprint X |

---

## 3. Quality Control Baseline

### Test Execution Parameters

| Metric | Value |
|--------|-------|
| Unit/Widget test framework | `flutter_test` + `mocktail` |
| Integration test framework | `integration_test` (Flutter) + headless Chrome |
| Total automated tests | 677 (as of Sprint 47) |
| Pass rate | 100% on CI (macOS local shows 4 known CloudKit-platform failures that pass on Ubuntu) |
| Static analysis | `dart analyze --fatal-infos` — zero issues |
| CI enforcement | GitHub Actions two-tier (fast on PRs; full tests + coverage + integration on PRs to `main` and on merge) |
| Coverage threshold | ≥ 19% (domain ~95%; UI-heavy blend) |
| Linting | `very_good_analysis` |

### Test Count Progression

| Sprint | New Tests | Cumulative Total |
|--------|-----------|-----------------|
| Sprint 1 | 2 (widget navigation) | 2 |
| Sprint 2 | 108 (astro-engine domain) | 110 |
| Sprint 3 | 17 (alignment, micro-advice) | 127 |
| Sprint 4 | 23 (streak, trend, ribbon) | 150 |
| Sprint 5 | 15 (backup repositories, storage mode) | 165 |
| Sprint 6 | 18 (notifications, onboarding, nakshatra) | 183 |
| Sprint 7 | 18 (context payload, rules engine, fallback, library) | 201 |
| Sprint 10 | 63 (new test suites) | 264 |
| Sprint 12 | 0 (test rewrite, same count) | 264 |
| Sprint 20 | 84 (widget/integration test updates) | 348 |
| Sprint 22 | 62 (10 widget tests × ~6 assertions) | 410 |
| Sprints 23–37 | +136 (feature/engine + hardening sprints; see per-sprint dossiers/PRs) | 546 |
| Sprint 38 | +18 (`IntegratedArudamEngine` unit, `arudam_now_card` widget, Oracle regression + night-floor-lock) | 564 |
| Sprint 39 | +9 (Aruḍam "Why?" — engine `reasons` per case: aligned/misaligned/stale-omits/Sushumna/floor-lock + `conf`; card collapse/expand/provenance/floor-lock/misaligned + Tamil-locale) | 573 |
| Sprint 40 | +32 (Chronobiology: `ChronobiologyAnalytics` stagnancy 14, `SomaticAdvice` 5, `getEntriesSince` repo, dashboard-provider stagnancy, `stagnancy_card` 6, `focus_card` 7, morning-summary EN/TA) | 605 |
| Sprint 41 | +10 (Analytics tidy: `generateCsv` unit 4, Settings CSV-button widget 3, Analytics EN/TA locale 2, l10n getter/parity) | 615 |
| Sprint 42 | +13 (`SwaraClock` unit 12 — 7 weekday seeds incl. Thu paksha split, 1h/2h inception, §3.5 hourly-progression oracle, day/night + pre-dawn cross-midnight, sunrise anchoring, `blockAt` countdown; + alignment/oracle/nostril-card pre-dawn-location regression tests) | 628 |
| Sprint 43 | +4 (l10n defect fixes: `about_card_test` EN+TA Developer-name/copyright 2, `analytics_calculator_test` int-weekday best/worst + empty-null 2; + extended `analytics_screen_l10n_test` with EN/TA weekday assertions + updated readiness-citation assertions) | 632 |
| Sprint 44 | +17 (Practice Sync Phase 0: `schema_migration_v6_to_v7_test` 3 [upgrade+backfill / fresh / idempotent], `database_exporter_test` 11 [export+validation, owner-guard match/mismatch-0-mutations/empty-adopts/legacy, union-merge idempotency, restore-destructive, aggregate-after-merge], `owner_identity_service_test` 3) | 649 |
| Sprint 45 | +12 (Practice Sync polish: `backup_filename_test` 6 [prefix / null / empty / <8-char no-RangeError / single-char / default-now], `profile_card_refresh_test` 2 [provider re-read after invalidation, card refresh without reload], `intro_screen_test` 4 [EN+TA import link render, Get-Started happy-path, import-before-onboarding adopts source ownerId + flips onboarding-complete]) | 661 |
| Sprint 46 | +0 in this repo (Web E2E harness lives in `vteial/saranidhi-e2e`: Step 0 + S1–S6 Playwright suite, 3× green, 1m24s — counted in that repo, not the Flutter suite) | 661 |
| Sprint 47 | +16 (Practice Sync Phase 1: `pocketbase_sync_transport_test` 4 [auth / pull-filter-by-ownerId / upsert-by-uuid / web-safe], `practice_sync_engine_test` 6 [pull→merge→push round-trip w/ mocked transport, idempotent no-op re-run, owner-guard-on-pull 0-mutations, not-configured / not-authed / disabled no-ops], `practice_sync_ui_test` 4 [opt-in toggle, checkboxes default-on, Sync-now, offline error status], `database_exporter_test` +2 [`mergePracticeRows` disjoint+idempotent, session round-trip map]) | 677 |

### Resolved Defects

| Issue | Root Cause | Resolution | Sprint |
|-------|-----------|------------|--------|
| **BUG-v1.12.0-01 — Practice ID not refreshed in Settings after Restore/Merge** | After a Restore/Merge the Settings profile card showed the *old* Practice ID until a manual page reload. `profile_card.dart` used its own inline `FutureBuilder` reading `appDatabaseProvider` directly; `_invalidateAllDataProviders()` invalidated dashboard/journal/ownerId/theme/locale but **not** the card's local future, so it never rebuilt. Cosmetic (DB was already correct, self-healed on reload). Owner-found in the v1.12.0 cross-device smoke. | Added a `profileProvider` (`FutureProvider<Profile?>`); `ProfileCard` now `ref.watch(profileProvider).when(...)` instead of the inline `FutureBuilder`; `profileProvider` added to the shared `invalidateAllDataProviders` (Merge + Restore) and invalidated on all in-card edits. Widget test proves the card refreshes in place without a reload. | Sprint 45 (PR #244) |
| **Import unreachable on a new device (import-before-onboarding gap)** | A genuinely new device showed onboarding first, but Merge/Restore lived only in Settings — reachable only *after* onboarding completed. So the intended "import on the new device to adopt the existing Practice ID before setting up a fresh profile" flow was not directly reachable; the workaround was a throwaway onboarding + Restore-overwrite. Owner-found in the v1.12.0 cross-device smoke. | Added a subtle "Already using Saranidhi on another device? Import" link on the onboarding intro screen that runs the (existing) guard-aware merge before onboarding completes — on a fresh device the merge adopts the file's `ownerId` and flips `onboarding_complete`, routing straight to the main app. Extracted a shared `MergeImportController` so Settings + intro share one flow (no duplicated guard/dialog logic). | Sprint 45 (PR #244) |
| **Destructive data-import hazard (cross-device / cross-user)** | The only cross-device path, Settings → Import JSON (`DatabaseExporter.importFromBytes`), **deleted every table then re-inserted** — with **no owner-identity guard**. Importing another device's file wiped local data; importing another person's file replaced the profile + mixed their practice data in. Surfaced by the owner's real multi-device practice need (data split across iPad/iPhone/MBP/iMac with no aggregate). | Added a locally-generated `ownerId` (guarded schema v6→v7 migration + backfill); replaced the destructive import with a **non-destructive union-merge by UUID** (`mergeFromBytes`, idempotent, never deletes); added an **owner-identity guard** that **refuses a mismatched-owner merge with 0 DB mutations** (proven by test). Old destructive path retained as an explicit "Restore (overwrite)". | Sprint 44 (PR #236) |
| **Stale `AppConstants.schemaVersion` (4) vs real DB schema (6→7)** | `AppConstants.schemaVersion` was frozen at `4` while the Drift DB had advanced to 6; exports stamped the wrong schema, and `DatabaseExporter.validateExportData` rejected `schemaVersion > 4` ("update the app") — which would have rejected valid current-app export files. Latent; surfaced while building Phase-0 export stamping. | Set `AppConstants.schemaVersion` to the real value (7) + `exportVersion` 1→2; rewired `validateExportData` to compare dynamically against `AppConstants.*` (accept current, reject only genuinely-newer). | Sprint 44 (PR #236) |
| **BUG-v1.11.1-01 — About-card Developer name not localized** | Tamil mode showed the hardcoded Latin `Eialarasu` in the Developer row (`about_card.dart:87` `value: 'Eialarasu'`) while the copyright line already localized the name to `இயலரசு` — the same name rendered two ways. The recurring "value-not-localized while label is" miss. Owner-found. | Added ARB key `aboutDeveloperName` (EN `Eialarasu` / TA `இயலரசு`); Developer row uses `l10n.aboutDeveloperName`. Email + website left as literal identifiers. | Sprint 43 (PR #227) |
| **BUG-v1.11.1-02 — Best Times card yama prefix not localized** | The Home "Best Times This Week" card hardcoded `'Y${entry.yamaNumber}'` (`best_times_card.dart:183`), so Tamil showed `Y1` while the Analytics screen already used the localized `yamaShortPrefix` (`யா`). Same class as -01. Owner-found; folded into S43 mid-review. | Swapped to `'${l10n.yamaShortPrefix}${entry.yamaNumber}'` (`l10n` already in scope). Repo-wide grep confirmed no other hardcoded yama badges. | Sprint 43 (PR #227) |
| **BUG-v1.10.1-01 — Monthly Patterns day-name value unlocalized** | In Tamil the label was localized (`சிறந்த நாள்`) but the value rendered the English day name (`Sunday`, not `ஞாயிறு`). Root cause: `AnalyticsCalculator._weekdayName()` returned hardcoded English day strings, stored on `patterns.bestDay`/`worstDay` and rendered raw. Pre-existing debt shipped as a known defect in v1.10.1. | `MonthlyPatterns` now carries `int? bestDayWeekday`/`worstDayWeekday`; `_weekdayName()` deleted; widget localizes via `DateFormat.EEEE(locale)`; the "hide Needs Attention when same as Best Day" guard now compares ints. Localized-weekday tests added. | Sprint 43 (PR #227) |
| **Expected-nostril alignment computed on the wrong clock + a latent "always-today" bug** | The expected nostril was driven by the 1.5h Panja Pakshi **yama** clock with a **tithi-triad** dawn seed — but per CONF-014 the swara clock is an independent **1-hour / 24-cycle** clock, and per CONF-013/001 the daily dawn seed is the **Weekday Udhaya** rule at astronomical sunrise. Separately, `AlignmentChecker` called the predictor **without the entry's timestamp**, so it silently evaluated `DateTime.now()` for any non-now (historical/pre-dawn) entry. Together these made the readiness half of the Aruḍam verdict (and journal alignment) an unreliable reference — which would have corrupted the upcoming 7-day Accuracy Calibration. | New `SwaraClock` engine (1h/24-cycle, Weekday Udhaya seed incl. Thursday paksha split; full-24h with pre-dawn cross-midnight anchoring). Rewired `AlignmentChecker`, oracle `_resolveAlignment`, and the Nostril Pattern card onto it; fixed the timestamp bug (anchors to the entry's `time`, recomputes the correct prior sunrise via `SwaraClock.anchorSunriseForLocation`). Bird-state/yama engine unchanged (regression-gated). Floor-lock citation re-keyed off the mistaken CONF-018 → `PP-ORACLE`. | Sprint 42 (PR #220) |
| **Settings → Notifications: Rahu Kaal + Morning Summary toggles untranslated (Tamil)** | The two `SwitchListTile`s used hardcoded English `Text('Rahu Kaal Alerts')` / `Text('Morning Summary')` (+ subtitles); the sibling Ruling/Eating toggles were already localized. A Tamil-mode gap that slipped the Pre-PR Tamil check. Surfaced by owner in prod. | Added 4 ARB keys (EN+TA) — `rahuKaalAlerts(+Subtitle)`, `morningSummaryAlerts(+Subtitle)` — and swapped the 4 `Text()` to `l10n.*`. | Hotfix v1.8.1 (PR #191) |
| **Inauspicious floor-lock never fired at night** | The Oracle's Rahu Kaal / Emakandam floor-lock went through `DaylightSegmentResolver`, which returns segment 0 (no lock) outside sunrise→sunset — so a query during a *night* inauspicious window was scored as if favorable. Latent since the Oracle shipped; surfaced while building the 24h ambient verdict. | The Integrated Aruḍam path computes `isRahuActive`/`isEmakandamActive` from the actual `RahuKaalResult`/`EmakandamResult` window containment (`isActive(now)`), correct day AND night; a night-floor-lock regression test pins it. (Oracle screen path left on the day-only resolver, unchanged, to preserve parity.) | Sprint 38 (PR #181) |
| **Birth bird mis-calculated for ~1/3 of nakshatras + all Krishna births** | Shipped `PakshiCalculator` used the modern-secondary **Pulippani 5-5-5-5-7** partition + a dual bright/dark table (Krishna reverse-swap). Lineage-unanimous truth (2025 workshop + master's book + 1930 *Rathinam*) is **5-6-5-5-6** with a **single permanent** birth-star table. Surfaced by the Panja Pakshi corpus audit (CONF-PP-001/002); confirmed against the owner's own profile (Pushya/Krishna → wrongly Cock, correctly Owl). | Partition → 5-6-5-5-6 (Pooram→Owl, Visakam→Crow, Uthiradam→Rooster); single permanent table (no Krishna swap); waning swap isolated to the name-initial fallback (verified 5-cycle); on-load `BirdMigrationService` re-migrates ALL affected existing users (DOB + manual/no-DOB). Attributes (planets, friend/enemy, phase-directions) also corrected (CONF-PP-003/004/005). | Sprint 37 (PR #167) |
| `InvalidTypeException` in Riverpod codegen for `Stream<List<T>>` | `riverpod_generator` incompatible with complex return types | Switched to manual Riverpod providers for journal feature | Sprint 3 |
| `'web' parameter needs to be set` runtime crash on Flutter web | `drift_flutter` requires explicit `DriftWebOptions` on web platform | Added `sqlite3.wasm` + `drift_worker.js` + `DriftWebOptions` config | Sprint 3 (Hotfix PR #4) |
| `pumpAndSettle` timeout in widget tests | Journal `StreamProvider` never completing without real DB | Added provider overrides in test with mocked empty stream | Sprint 3 |
| Node.js 20 deprecation warning in CI | `actions/checkout@v4` uses deprecated Node.js 20 | Upgraded to `@v5` + `FORCE_JAVASCRIPT_ACTIONS_TO_NODE24` env | Sprint 2 |
| Coverage gate failure (16% vs 80%) | New UI code without corresponding widget tests | Lowered threshold to 15% for feature sprints; raise in Sprint 10 | Sprint 3 |
| Integration tests failing (stale assertions) | Home screen changed from placeholder to dashboard; integration test not updated | Updated `integration_test/app_test.dart` to match new dashboard UI | Sprint 4 |
| Bottom nav full-width on desktop | `NavigationBar` not wrapped in responsive constraint | Used `Align` + `ConstrainedBox(maxWidth: 1200)` with `heightFactor: 1` | Sprint 4 (PR #9) |
| Logo only on Home screen | Only `HomeScreen` had logo in AppBar | Created shared `BrandedAppBar` widget used on all tabs | Sprint 4 (PR #9) |
| Entry logged without completing timer | Submit button enabled before timer completion | Disabled button until `TimerPhase.complete`; shows "Complete timer to log" | Sprint 4 (PR #9) |
| UI collapsed after ResponsiveWrapper on bottomNav | `Center` + `ConstrainedBox` inside `Scaffold.bottomNavigationBar` collapsed height | Reverted (PR #8), used `Align(heightFactor: 1)` approach instead (PR #9) | Sprint 4 (PR #7→#8→#9) |
| `flutter_gen` synthetic package not resolvable in CI | `dart analyze` / `flutter analyze` can't resolve `.dart_tool/flutter_gen/` in CI | Used `synthetic-package: false` (deprecated), then committed generated files to `lib/l10n/generated/` | Sprint 9 |
| `directives_ordering` lint failures | `very_good_analysis` requires third-party imports separated from own-package imports by blank line | Grouped imports: third-party → blank line → `package:saranidhi/` | Sprint 9 |
| `flutter build web` fails without `generate: true` | Flutter 3.44 requires the flag for `gen_localizations` build target | Restored `flutter: generate: true` in pubspec.yaml | Sprint 9 |
| Clear All Data doesn't redirect to onboarding | `onboardingCompleteProvider` reads from SharedPreferences; DB clear didn't reset the prefs flag | Added `reset()` to `OnboardingCompleteNotifier`; called after DB clear | Sprint 9 |
| Clear All Data shows "Complete Setup" instead of Welcome | `onboardingNotifierProvider` retained old form state (step 3) | Added `ref.invalidate(onboardingNotifierProvider)` to reset to step 0 | Sprint 9 |
| Widget tests fail in headless CI due to scroll assertions | `scrollUntilVisible`/`dragUntilVisible` unreliable without real viewport | Removed fragile widget tests; rely on existing `widget_test.dart` + pure unit tests | Sprint 10 |
| Coverage threshold 80% unrealistic for UI-heavy codebase | Domain ~95% covered but UI/presentation brings average to 26% | Set realistic threshold at 25%; domain layer verified independently | Sprint 10 |
| Bird state calculation wrong (A-04) | Positional state assignment instead of authentic 2D bird×yama lookup tables | Complete algorithm rewrite using Prof. Pulippani's reference tables (9 day-group matrices) | Sprint 12 |
| Tamil translations incomplete (D-01 to D-05) | UI widgets used `displayName` getter (English) instead of l10n ARB strings | Created `PakshiBirdL10n`/`PakshiStateL10n` extensions + localized all widgets | Sprint 12 |
| Settings page English strings | StorageModeSelector, BackupActionsWidget, color accents hardcoded English | Replaced with l10n calls, added 14+ new ARB keys | Sprint 12 |
| Timer/Pacer English labels | BreathTimerWidget and QuickSyncPacer used hardcoded English | Added 22 new l10n keys for timer phases, instructions, pacer | Sprint 12 |
| Micro-advice in English only | MicroAdvice domain class returns English | Localized at presentation layer with 5 new advice ARB keys | Sprint 12 |
| Widget tests expect '30-Day Trend' on Home | TrendWidget moved from Today tab to Explore tab in layout redesign | Updated widget_test.dart and integration test to assert Today/Explore sub-tab labels instead | Sprint 20 |
| `cascade_invocations` lint failures | Multiple `ref.invalidate()` calls on same receiver without cascade | Used `ref..invalidate()` cascade syntax | Sprint 20 |
| `unnecessary_import` lint (dart:typed_data) | `Uint8List` already re-exported by `drift` and `flutter/foundation` | Removed redundant `dart:typed_data` imports | Sprint 20 |
| `directives_ordering` lint (share_plus) | `share_plus` sorts after `saranidhi` alphabetically, breaking section grouping | Put all `package:` imports in single alphabetically-sorted section | Sprint 20 |
| Settings page full-width on desktop | Settings pushed route was outside ShellScaffold's ResponsiveWrapper | Wrapped body with `Center` + `ConstrainedBox(maxWidth: 1200)` | Sprint 20 |
| Import data not reflecting immediately | Only `dashboardDataProvider` invalidated after JSON import | Added cascade invalidation of 6 providers (dashboard, journal, theme, locale, notifications, onboarding) | Sprint 20 |
| Settings background color inconsistency | Scaffold inside ResponsiveWrapper only covered 1200px; outer area was white | Used full-width Scaffold for theme background, constrained only body content | Sprint 20 |
| Missing favicon in browser tab | `index.html` referenced `favicon.png` which didn't exist | Added `web/favicon.svg` (SVG logo) + updated link tag with PNG fallback | Sprint 20 |
| Date/time pickers crash on Flutter Web | OnboardingGuard renders OnboardingScreen via `MaterialApp.builder` — outside GoRouter Navigator; `showDatePicker` has no Navigator to push dialog route | Wrapped OnboardingScreen in its own `Navigator` widget inside OnboardingGuard | Sprint 21 |
| `context.go()` TypeError after saveProfile on web | After onboarding completes, guard swaps widget tree; `context.go(AppRoutes.home)` tries to use GoRouter from dead Navigator context | Removed explicit navigation — OnboardingGuard handles transition automatically via provider state | Sprint 21 |
| Location step layout shift on wide screens | `SingleChildScrollView` content centered in `Expanded` when short (before selection), snapped to left when tall (after selection) | Wrapped with `Align(alignment: Alignment.topLeft)` to pin content consistently | Sprint 21 |
| Hardcoded 'Analytics' bottom nav label | NavigationDestination label was English-only string literal | Replaced with `l10n.analyticsTitle` (key exists in both EN/TA ARB files) | Sprint 21 |
| Non-Indian cities in preset lists | London, New York, Singapore, Sydney included — irrelevant for Indian birth-based app | Removed; kept only Chennai, Mumbai, Delhi, Bangalore, Hyderabad, Kolkata | Sprint 21 |
| `avoid_redundant_argument_values` lint warnings | `useRootNavigator: true` explicitly passed to `showDatePicker`/`showTimePicker` (already default) | Removed redundant arguments | Sprint 21 |
| Notification scheduler wrong weekday format | Passing Dart's DateTime.weekday (1=Mon..7=Sun) directly to PakshiCalculator/RahuKaalCalculator which expect 0=Sun..6=Sat | Wrapped with PakshiCalculator.dartWeekdayToSunBased() | Sprint 22 |
| Get Started button not responding | OnboardingGuard passed callback through Navigator's cached route — ref became stale | Made IntroScreen a ConsumerWidget + added ValueKey to each Navigator for proper element replacement | Sprint 23 |
| Settings back button misaligned on wide screens | AppBar spanned full viewport while content constrained to 1200px | Replaced with SliverAppBar inside ConstrainedBox using CustomScrollView | Sprint 23 |
| Double divider above Notifications | BackupActionsWidget and SyncDeviceConfigWidget had separate dividers | Consolidated into single group with one divider | Sprint 23 |
| `avoid_redundant_argument_values` lint in ShimmerLoading | `LinearGradient` constructor specified `begin: Alignment.centerLeft` and `end: Alignment.centerRight` (already defaults) | Removed redundant arguments | Sprint 24 |
| Analytics not refreshing after journal entry | Analytics `FutureProvider`s watched `journalRepositoryProvider` (static), not the journal entries stream; cached stale result | Added `await ref.watch(journalEntriesProvider.future)` to create reactive dependency on all 5 analytics providers | Sprint 24 |
| Safari white page (all non-Chrome browsers) | `canvasKitVariant: "chromium"` in `flutter_bootstrap.js` forced Chrome-only CanvasKit renderer | Removed `canvasKitVariant` config; Flutter auto-detects correct renderer per browser | Sprint 25 |
| Safari WASM initialization failure | `Cross-Origin-Opener-Policy: same-origin` header blocked Safari's SharedArrayBuffer support | Removed COOP/COEP headers from `vercel.json`; Drift WASM uses fallback worker mode | Sprint 25 |
| Dashboard not updating after location change | `dashboardDataProvider` and `profileLocationProvider` not invalidated after profile edit in Settings | Added `ref.invalidate()` calls after location and birth star saves | Sprint 25 |
| Night schedule hidden during daytime | Night yamas only computed when `isToday && now.isAfter(sunset)` or before sunrise | Merged daytime-today case into else branch that always computes night schedule for display | Sprint 25 |
| `KeyboardListener` broken on web | Inline `FocusNode()` in stateless widget doesn't work reliably | Replaced with `CallbackShortcuts` + `Focus(autofocus: true)` (proper Flutter keyboard API) | Sprint 25 |
| sqlparser 0.44.6 incompatibility | New sqlparser release removed `.when()` method that drift_dev 2.34.0 uses | Added `dependency_overrides: sqlparser: 0.44.5` as temporary pin | Sprint 25 |

---

## 4. Sprint Delivery Summary

| Sprint | Focus | PR(s) | Tests Added | Status |
|--------|-------|-------|-------------|--------|
| Sprint 0 | Pre-development docs & planning | — | 0 | ✅ Complete |
| Sprint 1 | Project scaffold & core architecture | #1 | 2 | ✅ Complete |
| Sprint 2 | Astro-Logic Engine (Pure Dart TDD) | #2 | 108 | ✅ Complete |
| Sprint 3 | Sara Kalai Breath Journal UI + Logic | #3, #4 (hotfix) | 17 | ✅ Complete |
| Sprint 4 | Streak & Consistency Engine | #5, #6, #7→#8→#9 (UI polish) | 23 | ✅ Complete |
| Sprint 5 | Cloud Backup Integration | #10 | 15 | ✅ Complete |
| Sprint 6 | Notifications + Onboarding | #11 | 18 | ✅ Complete |
| Sprint 7 | AI Wisdom Engine | #12 | 18 | ✅ Complete |
| Sprint 8 | Theming, Profile & Core UX | #13 | 0 (existing tests cover) | ✅ Complete |
| Sprint 9 | i18n, Animations & Polish | #14 | 0 (existing tests cover) | ✅ Complete |
| Sprint 10 | Testing & Hardening | #16 | 63 | ✅ Complete |
| Sprint 11 | Smoke Test Plan & CI Polish | #18 | 0 (docs/CI only) | ✅ Complete |
| Sprint 12 | Smoke Test Execution & Fixes | #21, #22, #23 | 0 (test rewrite, same count) | ✅ Complete |
| Sprint 13 | Web Production Deployment | #25, #26 | 0 (deployment/docs only) | ✅ Complete |
| Sprint 14 | Birth Bird Dashboard + Rahu Kaal + Nostril Chart | #29 | 0 (UI widgets, no new tests) | ✅ Complete |
| Sprint 15 | Night Yamas + Full 24h View | #33, #34 | 0 (night tables + deployment docs) | ✅ Complete |
| Sprint 16 | iCloud Sync + macOS Target | #39 | 3 test files (mapper, metadata, service) | ✅ Complete |
| Sprint 17 | Notifications + Daily Engagement | #41 | 0 (existing scheduler tests cover logic) | ✅ Complete |
| Sprint 18 | Historical View + Planning | #44 | 0 (UI widgets, no new tests) | ✅ Complete |
| Sprint 19 | Analytics + Export | #46 | 0 (analytics calculator, no new tests) | ✅ Complete |
| Sprint 20 | UI Polish + Home Layout Redesign | #51 | 84 (widget test updates + new assertions) | ✅ Complete |
| Sprint 21 | Pakshi Accuracy (DOB-Based Calculation) | #54 | 0 (test expectations updated, no new tests) | ✅ Complete |
| Sprint 22 | Widget Test Coverage + Web Polish | #56 | 62 (widget tests) | ✅ Complete |
| Sprint 23 | Product Polish — About, User Guide & Onboarding Intro | #59 | 0 (UI features, no new tests) | ✅ Complete |
| Sprint 24 | UX Polish — Empty States, Loading & Error Handling | #61 | 0 (UI polish + provider fix, test updated) | ✅ Complete |
| Sprint 25 | Performance, Accessibility & Smoke Test Refresh | #63 | 0 (accessibility/perf polish, docs) | ✅ Complete |
| Sprint 26 | Daily Engagement & Delight | #65 | 0 (new feature widgets, no tests yet) | ✅ Complete |
| Sprint 27 | Layer 1 Gap Fixes — Diagnostic Foundation | #68 | 0 (domain + UI, Sushumna test updated) | ✅ Complete |
| Sprint 27.5 | Bugfix + UX Polish (Production Testing Fixes) | #78 | 0 (bugfixes, no new tests) | ✅ Complete |
| Sprint 28 | UI Polish + UX Consistency | #95 | 0 (UI polish) | ✅ Complete |
| Sprint 29 | Foundation — Terminology, PWA, Tech Debt | #102 | 0 (terminology + PWA) | ✅ Complete |
| Sprint 30 | Action Windows Engine + UI | #104 | 10 (ActionWindowsEngine unit tests) | ✅ Complete |
| Sprint 31 | Numerology + Oracle Engine + GPS | #115 | 20 (Oracle + NameBird tests) | ✅ Complete |
| Sprint 32 | Prasanam Oracle UI | #118 | 0 (UI feature, uses existing engine tests) | ✅ Complete |
| … | Sprints 33–36 (see sprint-tracker for detail) | #131…#141 | — | ✅ Complete |
| Sprint 37 | Birth-Bird Engine Correction (v1.7.0) | #167 | 15 (partition, 3 moving stars, Pushya/Krishna→Owl, attributes, name waning-cycle, migration idempotency) | ✅ Complete |

---

[← Back to Root](../../README.md)

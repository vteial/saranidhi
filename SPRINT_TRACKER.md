[← Back to Root](../../README.md)
[← Back to Root](../../README.md)

# Saranidhi — Development Sprint Tracker

> **Reviewed:** v1.13.0-web · **Next review:** every release (docs-audit gate).

Tracks delivery as a sequence of sprints. **Completed and in-progress** sprints
live here; **candidate / future** work lives in the
[Sprint Backlog](BACKLOG.md). Each sprint carries a **Delivery Checklist
(Definition of Done)** — see the template below.

> Legend: ✅ Done · 🔄 In progress · ⬜ Not started · 🚀 Released

---

## Sprint Overview

Owner: **Eialarasu (@vteial)** for all sprints (solo, AI-assisted via Kiro).

| Sprint | Theme | Release | Status |
| :-- | :-- | :-- | :--: |
| 0 | Pre-Development & Project Init | — | ✅ |
| 1–13 | Scaffold → Core Pakshi engine → Web production | v1.0.0-web | ✅ |
| 14–19 | Daily value, multi-device (iCloud), engagement, analytics | v1.1–v1.2 | ✅ |
| 20–27 | Home redesign, Sara Kalai accuracy, polish, Sushumna/Hora/Tattva | v1.2.x | ✅ |
| 28–29 | Layer 2 — Action Windows engine + UI | v1.3.0 | ✅ |
| 30–32 | Numerology + Prasanam Oracle | v1.4.0 | ✅ |
| 33 | Panja Pakshi Accuracy Fix (dual-table birth bird) | v1.4.1 | ✅ |
| 34 | Migration + Onboarding UX Polish | *(bundled)* | ✅ |
| 35 | Somatic Intervention Engine | **v1.5.0** | ✅ 🚀 |
| 36 | Stability & Test Hardening | **v1.6.0** | ✅ 🚀 (PR #141) |
| 37 | Birth-Bird Engine Correction | **v1.7.0** | ✅ 🚀 (PR #167) |
| 38 | ★ Integrated Aruḍam — Slice 1 (ambient "Aruḍam Now" verdict) | **v1.8.0** | ✅ 🚀 (PR #181) |
| 39 | ★ Integrated Aruḍam — "Why?" provenance accordion | **v1.9.0** | ✅ 🚀 (PR #196) |
| 40 | Chronobiology & Holistic Guidance | **v1.10.0** | ✅ 🚀 (PR #202) |
| 41 | Analytics tidy (CSV → Settings) + Tamil l10n fixes | **v1.10.1** | ✅ 🚀 (PR #211) |
| 42 | ★ Swara Clock Engine & Weekday Udhaya (Nostril Pattern correction) | **v1.11.0** | ✅ 🚀 (PR #220) |
| 43 | Localization Defect Fixes (About dev name + Monthly-Patterns day l10n + citation) | **v1.11.1** | ✅ 🚀 (PR #227) |
| 44 | ★ Practice Sync — Phase 0: owner-stamped safe merge-import | **v1.12.0** | ✅ 🚀 (PR #236) |
| 45 | v1.12.1 fast-follow — Practice-Sync polish (onboarding import entry point + refresh-after-restore + export-filename prefix) | **v1.12.1** | ✅ 🚀 (PR #244) |
| 46 | Web E2E Smoke Automation — Playwright harness in `vteial/saranidhi-e2e` (automates S1–S6 vs the deployed preview) | *internal — no prod release* | ✅ Complete (e2e PR #1) |
| 47 | ★ Practice Sync — Phase 1: on-demand cross-device sync (PocketBase transport) | **v1.13.0** | ✅🚀 Shipped (PR #260 · prod #267 · tag v1.13.0-web) |
| — | Golden-Fixture Correctness Gate (`TSK-golden-01`) | *internal* | ✅ Done (PR #280) |
| — | Golden-Fixture Gate Hardening — independent-truth + branch coverage (`TSK-golden-02`) | *internal* | ✅ Done (PR #290) |
| — | Practice Sync Auto-on-Open Fast-Follow (`practice-sync-auto-on-open`) | *fast-follow / unreleased* | ✅ Done (PR #294) |
| — | Saranidhi Diagnostic Dump (`diagnostic-dump`) | *internal / accuracy calibration* | ✅ Done (PR #298) |
| — | Pakshi Scoring Corpus Alignment (`pakshi-scoring-corpus-alignment`) | *correctness-critical / CONF-PP-007* | ✅ Done (PR #304) |
| — | Wire Sprint-26 Deferred Widgets (`deferred-widgets-wiring`) | *v2.0 freeze deliverable* | ✅ Done (PR #312) |
| — | Performance Pass — Startup & Animations (`performance-pass`) | *v2.0 release polish* | ✅ Done (PR #315) |
| — | Localization Polish Sweep (`l10n-polish-sweep`) | *v2.0 polish* | ✅ Done (PR #317) |
| — | User Guide Light Refresh (`user-guide-refresh`) | *v2.0 user-facing content* | ✅ Done (PR #319) |
| 48+ | Native "Now" surface (next — owner-chosen), Accuracy Calibration, v2.0 polish, App Store | *see [backlog](BACKLOG.md)* | ⬜ |

> **Current state:** **v1.12.1-web is now live in production (2026-09-15)** — Sprint 45, the
> **Practice Sync polish** patch (feature PR #244 → /sprint-finish #245 → /sprint-update #247 →
> release-start PR #246 → main→prod promotion PR #248, tag `v1.12.1-web` @ `prod`; targeted patch
> smoke ✅ PASS all 6 on the PR #246 preview). It smooths cross-device setup: a subtle onboarding
> **"Import from another device"** link that lets a fresh device adopt the existing Practice ID
> **before** onboarding (via a shared `MergeImportController` over the existing merge path), the
> Settings **Practice ID refreshing in place** after a Merge/Restore (BUG-v1.12.0-01 — now watches
> a `profileProvider`), and the **Practice ID in export filenames**. No schema change (v7, export v2).
> The preceding feature release **v1.12.0-web** (Sprint 44 — ★ Practice Sync Phase 0) laid the safe
> foundation: a locally-generated **owner id** (schema v6→v7 guarded migration + UUID backfill), a
> **union-by-UUID safe merge-import** with an **owner-guard**, and a Practice ID in Settings —
> reframing the principle to *local-first with optional, user-owned sync*. Earlier: **v1.11.1**
> (Localization fixes), **v1.11.0** (★ Swara Clock Engine), **v1.10.1** (Analytics tidy), **v1.10.0**
> (Chronobiology), **v1.9.0** (Aruḍam "Why?"), **v1.8.0** (ambient "Aruḍam Now"). Both corpora
> (Sara Kalai, Panja Pakshi) remain fully CONF-resolved.
>
> **Next (to schedule via `/plan`):** **Practice Sync Phase 1** (on-open auto-sync — reopens the
> account/network boundary → security-review redo); the **7-day Accuracy Calibration** (Saranidhi vs
> Align27 vs Panchangam vs actual breath) — gated on owner data collection; the native **"Now"
> Surface** (ambient widget → watch → macOS); and the **User Guide — Book-Style Navigation & Search**
> epic (native Dart ToC + search). Known small follow-up: **BUG-v1.11.1-03** (`YamaSegment.label`
> unlocalized in the notification title + AI payload).

> **Historical note (Sprints 1–7).** Early sprints predate the one-PR-per-sprint
> workflow and were merged via a mix of direct commits and early PRs; a clean
> PR-per-sprint mapping does not exist for them. Recorded honestly rather than
> back-filled.

---

## Delivery Checklist (Definition of Done)

Every sprint from Sprint 28 onward carries this checklist. Copy it per sprint:

```markdown
**Delivery Checklist:**
- [ ] **Code merged** — on `main` (PR #N).
- [ ] **PR link** — #N (CI green: Analyze/Fast Tests/Build).
- [ ] **Docs updated** — user-guide / calc-methodology / relevant docs.
- [ ] **Tests** — unit/widget suite green; new tests for new logic.
- [ ] **Smoke test** — scenarios added to the next `smoke-test-v*.md`.
- [ ] **Valuation report** — sprint row added (+20% over AI-estimated time).
- [ ] **Tracker updated** — status ✅.
```

> **Epic-boundary rule:** stakeholder-facing docs (User Guide, valuation) are
> updated when a sprint delivers a real capability shift; internal-only sprints
> mark them `n/a` with a one-line reason.

---

## Sprint 0: Pre-Development & Project Initialization ✅

- [x] Task 0.1: Initialize Git repository with `main` branch and Flutter `.gitignore`
- [x] Task 0.2: Create Kiro steering files (`pr-workflow.md`, `saranidhi-spec.md`)
- [x] Task 0.3: Create `README.md` with project overview, name etymology, architecture, and tech stack
- [x] Task 0.4: Create `docs/project-plan.md` with full feature modules, data schema, and deployment architecture
- [x] Task 0.5: Create `docs/roadmap.md` with sprint-to-release mapping and milestones
- [x] Task 0.6: Create `docs/sprint-tracker.md` (this file)
- [x] Task 0.7: Create `docs/testing-plan.md` with test strategy and scenario matrix
- [x] Task 0.8: Create app logo SVG (`public/logo.svg`)
- [x] Task 0.9: Create `docs/user-guide.md` with app definition, aim, usefulness, and feature descriptions (serves as in-app guide)
- [x] Task 0.10: Commit all pre-development artifacts and push to `main` on `vteial/saranidhi`

---

## Sprint 1: Project Scaffold & Core Architecture ✅ Complete (Merged PR #1)

- [x] Task 1.1: Initialize Flutter project with `flutter create` (iOS, Android, Web targets)
- [x] Task 1.2: Configure `pubspec.yaml` with core dependencies (Riverpod 3, GoRouter, Drift, Freezed, very_good_analysis)
- [x] Task 1.3: Set up `analysis_options.yaml` with very_good_analysis and strict rules
- [x] Task 1.4: Configure Drift database with initial schema (profiles, sara_kalai_journal, breath_sessions, bird_library tables)
- [x] Task 1.5: Set up Riverpod 3 with code generation scaffold and provider structure
- [x] Task 1.6: Configure GoRouter with StatefulShellRoute (bottom nav: Home, Journal, Settings)
- [x] Task 1.7: Implement Material 3 theming (Light, Dark, Emerald, Gold) with persistence
- [x] Task 1.8: Set up feature-first folder structure (`lib/core/`, `lib/features/`, `lib/database/`)
- [x] Task 1.9: Configure GitHub Actions CI workflow (analyze + test + build web)
- [x] Task 1.10: Configure lefthook pre-commit hooks (format + analyze)
- [x] Task 1.11: Verify clean build on all platforms (`flutter build web`, iOS simulator, Android emulator)

---

## Sprint 2: Astro-Logic Engine (Pure Dart TDD) ✅ Complete (Merged PR #2)

- [x] Task 2.1: Implement sunrise/sunset calculator using NOAA solar position algorithm
- [x] Task 2.2: Implement 5 Yamas calculation (divide daylight into 5 equal segments)
- [x] Task 2.3: Implement Panja Pakshi bird state cycling (weekday + lunar phase matrix)
- [x] Task 2.4: Implement Rahu Kaal calculation (8-segment division, day-index offset mapping)
- [x] Task 2.5: Implement 10% Floor Lockout logic (Oracle score override during Rahu Kaal)
- [x] Task 2.6: Implement Hora (planetary hour) calculation
- [x] Task 2.7: Implement Tattva (element) cycle calculation within Yamas
- [x] Task 2.8: Implement lunar phase determination (waxing/waning from date)
- [x] Task 2.9: Write comprehensive unit tests for all calculation functions (edge cases: equinox, solstice, extreme latitudes)
- [x] Task 2.10: Verify zero network dependency — all calculations work in airplane mode

---

## Sprint 3: Sara Kalai Breath Journal UI + Logic ✅ Complete (Merged PR #3)

- [x] Task 3.1: Build two-click breath entry widget (Solar/Lunar/Sushumna selection)
- [x] Task 3.2: Implement real-time alignment comparison against Astro-Logic Engine output
- [x] Task 3.3: Build breath duration timer UI (inhale/hold/exhale with visual feedback)
- [x] Task 3.4: Implement micro-advice display component (context-aware guidance text)
- [x] Task 3.5: Build Quick Sync Pacer animation (breathing guide to shift dominant nostril)
- [x] Task 3.6: Wire journal entries to Drift local repository (CRUD operations)
- [x] Task 3.7: Build journal history list view (chronological, grouped by date)
- [x] Task 3.8: Implement Riverpod state management for breath journal feature

---

## Sprint 4: Streak & Consistency Engine ✅ Complete (Merged PR #5)

- [x] Task 4.1: Implement streak calculation logic (consecutive aligned days from today backwards)
- [x] Task 4.2: Build 7-day calendar ribbon widget (compact visual checkmarks)
- [x] Task 4.3: Implement 30-day rolling trend calculation (alignment percentage)
- [x] Task 4.4: Build trend visualization component (progress bar or mini chart)
- [x] Task 4.5: Implement Yama-level accuracy tracking (which segments user captures most)
- [x] Task 4.6: Build time-of-day heatmap component
- [x] Task 4.7: Handle edge cases (timezone changes, missed days, streak reset logic)
- [x] Task 4.8: Wire streak data to dashboard home view

---

## Sprint 5: Cloud Backup Integration ✅ Complete (Merged PR #10)

- [x] Task 5.1: Implement abstract `CloudBackupRepository` interface
- [x] Task 5.2: Implement iCloud backup/restore (iOS) — stub with architecture ready
- [x] Task 5.3: Implement Google Drive App Data backup/restore (Android/Web) — stub with architecture ready
- [x] Task 5.4: Build storage mode selector in onboarding (Local / iCloud / Google Drive)
- [x] Task 5.5: Implement Apple Sign-In flow (iOS, for iCloud access) — stub
- [x] Task 5.6: Implement Google Sign-In flow (Android/Web, for Drive access) — stub
- [x] Task 5.7: Build backup/restore settings UI (last backup date, manual trigger, auto-backup toggle)
- [x] Task 5.8: Implement database export/encryption before upload
- [x] Task 5.9: Implement restore flow (detect backup on sign-in, offer import)
- [x] Task 5.10: Test full backup-restore cycle on each platform — unit tests for all providers

---

## Sprint 6: Notifications + Onboarding ✅ Complete (Merged PR #11)

- [x] Task 6.1: Implement local notification scheduling at Yama boundary times
- [x] Task 6.2: Build dynamic wisdom payload injection into notification content
- [x] Task 6.3: Implement idempotent notification queue cleanup on app launch
- [x] Task 6.4: Build notification toggle settings (per-state: Ruling, Eating)
- [x] Task 6.5: Build first-run onboarding flow (welcome → birth star → location → storage mode)
- [x] Task 6.6: Implement birth bird calculation from nakshatra input
- [x] Task 6.7: Implement location permission request + geocoding for sunrise accuracy
- [x] Task 6.8: Persist onboarding profile to local Drift database

---

## Sprint 7: AI Wisdom Engine ✅ Complete (Merged PR #12)

- [x] Task 7.1: Implement context payload builder (streak, accuracy, bird, rahu, tattva, hora)
- [x] Task 7.2: Integrate on-device LLM for mobile platforms — stub (architecture ready)
- [x] Task 7.3: Build rules-based wisdom engine for web platform
- [x] Task 7.4: Curate static wisdom library (spiritual proverbs, Sara Kalai teachings)
- [x] Task 7.5: Implement deterministic fallback handler (no model/no network → static proverbs)
- [x] Task 7.6: Build AI insight card UI with skeleton loading state
- [x] Task 7.7: Implement daily insight caching (one generation per day, stored locally)
- [x] Task 7.8: Test AI layer in airplane mode (fallback must always render)

---

## Sprint 8: Theming, Profile & Core UX ✅ Complete (Merged PR #13)

- [x] Task 8.1: Implement 8 theme variants: 4 colors (Default, Emerald, Gold, Purple) × 2 modes (Light/Dark)
- [x] Task 8.2: Add System theme mode (follow OS) + Light/Dark manual toggle
- [x] Task 8.3: Profile completion flag + GoRouter redirect (first launch → onboarding)
- [x] Task 8.4: Profile display card in Settings (name, birth star, bird, location)
- [x] Task 8.5: Editable profile (name, birth star with warning, location)
- [x] Task 8.6: Display sunrise/sunset time on Home dashboard
- [x] Task 8.7: Display current bird state (name + emoji) on Home dashboard
- [x] Task 8.8: Breath timer: show live running seconds during each phase

---

## Sprint 9: i18n, Animations & Polish ✅ Complete (Merged PR #14)

- [x] Task 9.1: Set up Tamil ARB translations (all user-facing strings)
- [x] Task 9.2: Language switcher in Settings (EN/TA)
- [x] Task 9.3: Smooth page transitions between tabs
- [x] Task 9.4: Pull-to-refresh on Home dashboard
- [x] Task 9.5: "Clear All Data" option in Settings
- [x] Task 9.6: Bird emoji/icons for Pakshi display throughout app
- [x] Task 9.7: Accessibility audit (font scaling, contrast, semantic labels)
- [x] Task 9.8: App icon generation from logo SVG

---

## Sprint 10: Testing & Hardening ✅ Complete (Merged PR #16)

- [x] Task 10.1: Write unit tests for all domain layer logic (Astro-Engine, Streaks, AI context)
- [x] Task 10.2: Write widget tests for core UI components (breath entry, timer, streak ribbon)
- [x] Task 10.3: Write integration tests for full user flows (onboarding, log breath, view streak)
- [x] Task 10.4: Write E2E smoke tests (app launch, navigate, log entry, verify persistence)
- [x] Task 10.5: Performance profiling (app startup time, animation smoothness, DB query speed)
- [x] Task 10.6: Fix all identified defects from testing
- [x] Task 10.7: Verify offline functionality (airplane mode full flow)
- [x] Task 10.8: Security review (no data leaks, encrypted backup verification)

---

## Sprint 11: Smoke Test Plan & CI Polish ✅ Complete (Merged PR #18)

- [x] Task 11.1: Create `docs/manual-smoke-test.md` with full scenario matrix (Accuracy, Core Flow, Settings, Edge Cases)
- [x] Task 11.2: Create `docs/smoke-test-results.md` template (ready for manual execution)
- [x] Task 11.3: Add CI `paths-ignore` for docs-only branches (skip quality gates on .md/.kiro changes)
- [x] Task 11.4: Add `/plan` protocol to `docs/dev-workflow.md`
- [x] Task 11.5: Revise `docs/roadmap.md` — updated sprint mapping (11–14), move cloud backup/auth to 1.1
- [x] Task 11.6: Update `docs/sprint-tracker.md` with Sprints 12–14 definitions
- [x] Task 11.7: Improve Tamil translations (deferred to Sprint 12 — completed via PR #21 + #22)

---

## Sprint 12: Manual Smoke Test Execution & Fixes ✅ Complete (PR #21, Hotfix PR #22)

- [x] Task 12.1: Execute manual smoke test (owner — compare with Align27 on Chennai/Pushya)
- [x] Task 12.2: Record results in `docs/smoke-test-results.md`
- [x] Task 12.3: Fix calculation accuracy issues — rewrite Panja Pakshi algorithm with authentic 2D lookup tables
- [x] Task 12.4: Fix Tamil translation gaps (breath page, settings page, bird names in UI)
- [x] Task 12.5: Fix UX issues surfaced during manual testing
- [x] Task 12.6: Re-execute failed scenarios after fixes → all pass

---

## Sprint 13: Web Production Deployment ✅ Complete (PR #25)

- [x] Task 13.1: Verify Vercel production deployment on `main` (saranidhi.vercel.app)
- [x] Task 13.2: Production deployment via Vercel (auto-deploy from `main`)
- [ ] Task 13.3: Set up custom domain (skipped — using platform default URL)
- [x] Task 13.4: Document deployment workflow and rollback procedures
- [x] Task 13.5: Add privacy policy page
- [x] Task 13.6: Include completed smoke-test-results.md as production pass gate
- [x] Task 13.7: Verify production deployment live and functional
- [x] Task 13.8: Tag release `v1.0.0-web`

---

## Sprint 14: Birth Bird Dashboard + Rahu Kaal + Nostril Chart ✅ Complete (PR #29)

- [x] Task 14.1: Birth bird state card on Home — show user's birth bird + current state + Tamil/English guidance text
- [x] Task 14.2: Full-day 5-yama schedule showing user's birth bird state per yama (color-coded: green/yellow/red)
- [x] Task 14.3: Rahu Kaal time window prominently displayed on Home
- [x] Task 14.4: Yama progress indicator (current yama, time remaining)
- [x] Task 14.5: Align27 bird state comparison row (show what Align27 would display — for 6-month validation)
- [x] Task 14.6: Favorability guidance per state (Ruling=act boldly, Eating=prepare, Walking=routine, Sleeping=avoid, Dying=hard stop)
- [x] Task 14.7: Nostril dominance chart — expected flow per yama, alignment status, next switch countdown
- [x] Task 14.8: Today's average hold time card on Home

---

## Sprint 15: Night Yamas + Full 24h View ✅ Complete (PR #33)

- [x] Task 15.1: Night yama calculations (sunset→sunrise divided into 5 equal segments)
- [x] Task 15.2: Night Pakshi state tables (authentic tables from Pulippani reference for night yamas 6-10)
- [x] Task 15.3: 10-yama full-day view (day + night in single scrollable timeline)
- [x] Task 15.4: Active state display works after sunset (currently shows nothing)
- [x] Task 15.5: Night-specific guidance text (meditation, sleep, spiritual practice timing)

---

## Sprint 16: iCloud Sync + macOS Target ✅ Complete (PR #39)

- [x] Task 16.1: CloudKit container setup + schema (profile, journal entries, streaks)
- [x] Task 16.2: Implement sync-on-open (pull remote changes when app launches)
- [x] Task 16.3: Push local changes to iCloud after each journal entry
- [x] Task 16.4: Primary device configuration in Settings (conflict resolution)
- [x] Task 16.5: Add Flutter macOS target + verify build
- [x] Task 16.6: Test sync across iPhone SE ↔ iPad Mini ↔ iMac (macOS)

---

## Sprint 17: Notifications + Daily Engagement ✅ Complete (PR #41)

- [x] Task 17.1: Implement real local notifications (iOS + macOS) at yama transitions
- [x] Task 17.2: "Your bird is now Ruling" notification with guidance text
- [x] Task 17.3: Configurable notification preferences (which states to notify)
- [x] Task 17.4: Morning daily summary notification (today's best times)
- [x] Task 17.5: Rahu Kaal start/end notification
- [x] Task 17.6: Tamil wisdom library (locale-aware Daily Wisdom content)

---

## Sprint 18: Historical View + Planning ✅ Complete (PR #44)

- [x] Task 18.1: Date picker on Home — view any past date's Pakshi schedule
- [x] Task 18.2: Tomorrow's schedule view (plan ahead)
- [x] Task 18.3: "Best times this week" — scan next 7 days for Ruling yamas
- [x] Task 18.4: Journal entries linked to historical dates (retrospective view)
- [x] Task 18.5: Calendar month view with entry indicators

---

## Sprint 19: Analytics + Export ✅ Complete (PR #46)

- [x] Task 19.1: Weekly alignment summary (% aligned per week)
- [x] Task 19.2: Monthly patterns view (best days, worst days, most active yamas)
- [x] Task 19.3: CSV export of journal data
- [x] Task 19.4: Streak insights (longest, current, average gap between entries)
- [x] Task 19.5: Yama performance breakdown (which yama do you practice most/least)
- [x] Task 19.6: Hold time progression — averages per day/week/month/year, trend line chart, personal best

---

## Sprint 20: UI Polish + Home Layout Redesign ✅ Complete (PR #51)

- [x] Task 20.1: Split Home into two sub-tabs: "Today" (default) and "Explore"
- [x] Task 20.2: Today tab — focused 7 cards (Bird, Rahu, Schedule, Nostril, Wisdom, Hold+Streak, Ribbon)
- [x] Task 20.3: Explore tab — Date Selector, Calendar Month, Historical Entries, Best Times, 30-Day Trend
- [x] Task 20.4: Responsive two-column layout consistency audit (all screens ≥600px)
- [x] Task 20.5: Remove redundant widgets from Today tab (Date Selector, Calendar, Yama Accuracy)
- [x] Task 20.6: Full data export/import in Settings (JSON file — all tables + preferences)

---

## Sprint 21: Pakshi Accuracy (DOB-Based Calculation) ✅ Complete (PR #54)

- [x] Task 21.1: Moon longitude calculator — Pure Dart (Jean Meeus ELP 2000/82)
- [x] Task 21.2: Lahiri Ayanamsa calculator — sidereal correction for given date
- [x] Task 21.3: Nakshatra from DOB — Moon sidereal longitude → nakshatra index (0–26)
- [x] Task 21.4: Enhanced onboarding — add DOB date + time fields, merge into 4-step flow with dual-path "Find Your Bird" UI
- [x] Task 21.5: Auto-calculate vs manual — SegmentedButton toggle ("I know my star" / "Calculate from DOB") + keep manual fallback
- [x] Task 21.6: Extended birth bird attributes — friends, enemies, ruling planet, direction, colour

---

## Sprint 22: Widget Test Coverage + Web Polish ✅ Complete (PR #56)

- [x] Task 22.1: BirthBirdCard widget test
- [x] Task 22.2: RahuKaalCard widget test
- [x] Task 22.3: FullDaySchedule widget test
- [x] Task 22.4: NostrilDominanceChart + HoldTimeCard widget tests
- [x] Task 22.5: StreakFlameWidget + TrendWidget + SevenDayRibbonWidget tests
- [x] Task 22.6: YamaAccuracyWidget + WisdomCard widget tests
- [x] Task 22.7: Vercel COOP/COEP headers for Drift WASM (partial — console errors remain on preview, verify on staging)
- [x] Task 22.8: Custom flutter_bootstrap.js with useColorEmoji:true for emoji font preloading
- [x] Task 22.9: Two-tier CI strategy (ci.yml fast PRs, ci-full.yml on merge)
- [x] Task 22.10: Fix notification scheduler weekday conversion bug (Dart weekday → sun-based)

---

## Sprint 23: Product Polish — About, User Guide & Onboarding Intro ✅ Complete (PR #59)

- [x] Task 23.1: Pre-onboarding intro page (scrollable guide + "Get Started" button — shown before 4-step onboarding)
- [x] Task 23.2: About card in Settings (logo, version via package_info_plus, developer name/email/website, links)
- [x] Task 23.3: Add `package_info_plus` dependency + version provider
- [x] Task 23.4: User Guide screen (flat scrollable, pushed route from About — same content accessible post-onboarding)
- [x] Task 23.5: User Guide content — English (What is Saranidhi, The Science, Your Birth Bird, Daily Rhythm, How to Use, Best Practices, Dashboard Guide, Benefits, FAQ)
- [x] Task 23.6: Wire navigation: About → User Guide, About → Privacy Policy (url_launcher)
- [x] Task 23.7: Consistent dialog sizing — birth star + location edit popups use same AlertDialog pattern with adaptive height
- [x] Task 23.8: Tamil translation for About + Guide + Intro content (all new ARB keys)

---

## Sprint 24: UX Polish — Empty States, Loading & Error Handling ✅ Complete (PR #61)

- [x] Task 24.1: Journal empty state — friendly "get started" message with illustration when no entries exist
- [x] Task 24.2: Analytics empty state — guidance message when insufficient data for charts
- [x] Task 24.3: Dashboard loading state — skeleton/shimmer cards while data loads (first launch on web)
- [x] Task 24.4: Error boundary widget — catch and display friendly error messages instead of blank screens
- [x] Task 24.5: Explore tab empty state — message when no historical entries for selected date
- [x] Task 24.6: Streak zero-state improvement — motivational onboarding hint for new users

---

## Sprint 25: Performance, Accessibility & Smoke Test Refresh ✅ Complete (PR #63)

- [x] Task 25.1: Fix notification timezone — derive from profile location instead of hardcoded IST
- [x] Task 25.2: Keyboard/focus navigation for web (Tab traversal, Enter to submit on Journal)
- [x] Task 25.3: Semantic labels audit — verify all interactive widgets have proper Semantics for screen readers
- [x] Task 25.4: Haptic feedback on breath entry selection + timer tap (mobile, no-op on web)
- [x] Task 25.5: Lazy-load Explore tab data (defer night yama calc until tab is selected)
- [x] Task 25.6: Update `docs/manual-smoke-test.md` — slimmer critical-path version covering Sprints 14–24 (~55 scenarios)
- [x] Task 25.7: Restructure smoke test results — archive v1.0.0, create summary index, prepare v1.2.0 checklist

---

## Sprint 26: Daily Engagement & Delight ✅ Complete (PR #65)

- [x] Task 26.1: "What's New" screen on version update (shown once after app update, dismissible)
- [x] Task 26.2: Celebration animations — streak milestone celebrations (7, 30, 100 days)
- [x] Task 26.3: Breath timer presets (4-7-8, box breathing, custom patterns)
- [x] Task 26.4: Daily summary card at end of day (entries logged, alignment %, best yama)
- [x] Task 26.5: Pin/star favourite entries for quick reference
- [x] Task 26.6: Quick-log from notification — tap notification to pre-fill entry (mobile)

---

## Sprint 27: Layer 1 Gap Fixes — Diagnostic Foundation ✅ Complete (PR #68)

- [x] Task 27.1: Sushumna context-dependent alignment — ActionWindow enum (Artha/Kriya/Yoga), bird-state-to-window mapping, modified AlignmentChecker returns aligned only in Yoga window (Sleeping/Dying states)
- [x] Task 27.2: Guided nostril test — 3-step interactive modal (exhale test → isolation test → auto-populate flow selection) before manual logging
- [x] Task 27.3: Dynamic location on app open — GPS ping on mobile (2s timeout, 50km threshold to trigger update), web silently falls back to profile city
- [x] Task 27.4: Hora + Tattva display in Birth Bird card — subtle sub-row showing current planetary hour + active element cycle
- [x] Task 27.5: Reference table in User Guide — 27 nakshatras, 7 planets, 5 elements in English + Tamil + Sanskrit (always bilingual)
- [x] Task 27.6: Language switch in onboarding — EN/TA toggle at top-right corner of Intro + all 4 onboarding steps
- [x] Task 27.7: DOB recalculation from Settings — "Recalculate from DOB" option in profile section (reuses NakshatraCalculator)

---

## Sprint 27.5: Bugfix + UX Polish (Production Testing Fixes) — Complete (PR #78) ✅

- [x] Task 27.5.1: DB migration — `isPinned` column ALTER TABLE for existing installs
- [x] Task 27.5.2: Lunar phase hardcoded in AlignmentChecker → use `LunarPhaseCalculator.phaseForDate()`
- [x] Task 27.5.3: Birth bird swaps with lunar phase (waxing↔waning) — Vulture↔Peacock, Owl↔Rooster, Crow stays
- [x] Task 27.5.4: Kuligai Kaal calculation + display alongside Rahu Kaal
- [x] Task 27.5.5: Enhanced Rahu card (add sunrise/sunset + moon phase + Kuligai)
- [x] Task 27.5.6: Remove Align27 references from app UI (full day schedule row)
- [x] Task 27.5.7: Sushumna UX redesign — disable timer, show meditation advice, log as moment
- [x] Task 27.5.8: Reorder nostril buttons: Lunar (Left) → Sushumna (Both) → Solar (Right)
- [x] Task 27.5.9: Timer reset/cancel button during active phases
- [x] Task 27.5.10: Export: add app version + schema version to JSON
- [x] Task 27.5.11: Import: validate version before proceeding
- [x] Task 27.5.12: `AppConstants` class — centralize global app data
- [x] Task 27.5.13: Tattva display: "English / Sanskrit" format (EN + TA)
- [x] Task 27.5.14: "Best Times This Week" card not translated
- [x] Task 27.5.15: Calendar month view not translated to Tamil
- [x] Task 27.5.16: DOB calculation result text translation
- [x] Task 27.5.17: User Guide back button alignment (match Settings pattern)
- [x] Task 27.5.18: Monthly Patterns: hide "Needs Attention" if same as "Best Day"
- [x] Task 27.5.19: Create `docs/third-party-comparison.md` (bird state mapping + sources)

---

## Sprint 28: UI Polish + UX Consistency ✅ Complete (PR #95)

- [x] Task 28.1: Best Times card — reorder columns (Y# first, ⏰ time range, date last + "Today" badge right-aligned). Fixes Tamil column width issue.
- [x] Task 28.2: Journal history — show today's entries by default, expand older dates on tap (pagination/lazy load)
- [x] Task 28.3: DOB result text — translate "Calculated:" and "Moon sidereal longitude:" to Tamil + localized nakshatra/bird names
- [x] Task 28.4: Rahu card — add Emakandam (எமகண்டம்) calculator + reorder layout: Row1=Rahu Kaal, Row2=Kuligai+Emakandam, Row3=sunrise/sunset+moon phase, Row4=Tithi+Hora
- [x] Task 28.5: Rename "Today's Schedule" → "☀️ Day Schedule" (pairs with 🌙 Night Schedule)
- [x] Task 28.6: Analytics Yama Performance — "Yama 1" → "Y1" for consistency
- [x] Task 28.7: Explore tab — Rahu card height match Bird card (IntrinsicHeight + stretch)
- [x] Task 28.8: Best Times — day format change to "MMM d, EEE" (e.g., "Jul 12, Sat")
- [x] Task 28.9: Settings — move About card to bottom on narrow screens (after Clear All Data)

---

## Sprint 29: Foundation — Terminology, PWA, Tech Debt (v1.3.0) — Complete (PR #102) ✅

- [x] Task 29.1: Terminology l10n — map Siddha/Swarodaya standard terms (Ida/Idakalai, Pingala/Pingalai, Suzhumunai, Pakshi states) to ARB files from `docs/research/saranidhi-terminology-*.md`
- [x] Task 29.2: UI copy audit — update User Guide, tooltips, dashboard headers to match terminology standard
- [x] Task 29.3: User Guide — add Swara Pada Gamana (Grounding foot step rule) section
- [x] Task 29.4: User Guide — add Swara-Ahara (Dietary Chronobiology) section
- [x] Task 29.5: PWA manifest.json — update name, description, theme_color, background_color
- [x] Task 29.6: PWA icons — generate Saranidhi logo PNGs (192, 512, maskable) from SVG
- [x] Task 29.7: Widget test fix — resolve stream-based provider settling issue (un-skip navigation tests)
- [x] Task 29.8: DB migration strategy — replace try-catch with PRAGMA table_info() check

---

## Sprint 30: Action Windows Engine + UI (v1.3.0) — Complete (PR #104) ✅

- [x] Task 30.1: ActionWindowsEngine — yama-to-window consolidation algorithm (merge consecutive matching windows)
- [x] Task 30.2: ActionWindowSegment model — window type, start, end, birdStateName, duration, contains()
- [x] Task 30.3: Rahu Kaal guardrail — auto-block Artha/Kriya windows during Rahu (score clamp to 10%)
- [x] Task 30.4: Integrate into dashboardDataProvider — compute 24h consolidated segments
- [x] Task 30.5: 24h Action Bar widget — color-coded horizontal timeline (green=Artha, blue=Kriya, purple=Yoga, red=Blocked)
- [x] Task 30.6: Current Mode Focus Card — lifestyle recommendation ("Negotiate now" / "Rest and reflect")
- [x] Task 30.7: Expansion sheet — tap Focus Card → bottom sheet with raw Pakshi/Hora/Tattva details
- [x] Task 30.8: Today tab integration — Action Bar at top + Focus Card above existing cards
- [x] Task 30.9: Notification scheduling — 48h rolling queue using consolidated window boundaries
- [x] Task 30.10: Tamil translations for action window guidance text (bilingual notifications)
- [x] Task 30.11: Unit tests for ActionWindowsEngine (all bird states, Rahu overlap, consolidation)

---

## Sprint 31: Numerology + Oracle Engine + GPS (v1.4.0) — Complete (PR #115) ✅

- [x] Task 31.1: NameBirdParser — phonetic vowel-to-bird fallback (EN + Tamil Unicode)
- [x] Task 31.2: Integrate NameBirdParser into onboarding as tertiary fallback (DOB → Nakshatra → Name) — subtle "Use your name" link below DOB section
- [x] Task 31.3: TaraCategory enum — Navatara modulo-9 formula with multiplier weights (0.2–1.5x)
- [x] Task 31.4: HoraSwaraAffinity — planetary energy classification + alignment multiplier matrix
- [x] Task 31.5: OracleCompositeEngine — composite score: Base × Tarabala × Hora-Swara
- [x] Task 31.6: Category Harmony multipliers — Artha/Kriya/Yoga query vs active Action Window (1.2x–0.5x)
- [x] Task 31.7: Inauspicious windows floor lock — hard lock to 10% if Rahu Kaal OR Emakandam active (Kuligai excluded). Uses DaylightSegmentResolver octant lookup.
- [x] Task 31.8: GPS auto-location for web — `navigator.geolocation` API with permission prompt, update profile if >5km from stored location
- [x] Task 31.9: Unit tests for all Oracle calculators + NameBirdParser
- [x] Task 31.10: Nostril Pattern table — add yama timing column (match Day/Night schedule format)

---

## Sprint 32: Prasanam Oracle UI (v1.4.0) — Complete (PR #118) ✅

- [x] Task 32.1: PrasanamHistory Drift table + schema migration
- [x] Task 32.2: FAB on Today tab — oracle icon (🔮), launches Prasanam flow
- [x] Task 32.3: Query input screen — category selector (Artha/Kriya/Yoga) + free-text field + intention anchor animation
- [x] Task 32.4: 30-minute validation gate — check last journal entry recency, trigger GuidedNostrilTest if stale
- [x] Task 32.5: Oracle result card — score gauge + 5 answer bands (Strong Yes / Favorable / Caution / Delay / Hard No)
- [x] Task 32.6: Prasanam history timeline — on Prasanam screen, chronological past queries
- [x] Task 32.7: Post-event outcome notes — tap old query → add reflective notes
- [x] Task 32.8: Tamil translations for Prasanam UI + guidance text

---

## Sprint 33: Panja Pakshi Accuracy Fix (v1.4.1) — Complete (PR #126) ✅

> **Critical:** Birth bird derivation is wrong for ~50% of users (those born during Krishna Paksha).
> All downstream calculations (daily schedule, alignment, Oracle score) are affected.
> Source: Prof. Pulippani's dual-table system confirmed via vedastro.org + Align27 validation.

- [x] Task 33.1: Dual nakshatra→bird lookup tables — implement Bright Half + Dark Half tables per Pulippani (Chapter 2, Tables 1–2)
- [x] Task 33.2: Birth Paksha determination — compute lunar phase at DOB using `LunarPhaseCalculator.phaseForDate(birthDate)` to determine if user was born during Shukla or Krishna Paksha
- [x] Task 33.3: Correct birth bird derivation — use birth Paksha to select correct table (Bright or Dark), store permanent bird in profile
- [x] Task 33.4: Remove `birthBirdForPhase()` swap logic — bird identity is permanent, remove monthly swap from `dashboardDataProvider` and all references
- [x] Task 33.5: Onboarding update — when user selects nakshatra manually OR calculates from DOB, derive birth Paksha and use correct table. Show derived bird with Paksha context ("Your bird: Rooster (Krishna Paksha)")
- [x] Task 33.6: Existing user migration — on app load, if profile has DOB, recalculate bird using correct dual-table; if no DOB, keep existing bird (manual selection assumed correct)
- [x] Task 33.7: Nostril pattern — implement tithi-based starting nostril per Siva Swarodaya (Sutras 52–56): Shukla days 1-3 start Lunar, 4-6 start Solar, alternating; Krishna reverses
- [x] Task 33.8: Tarabala multiplier — integrate transit nakshatra lookup into Oracle composite engine (replace default 1.0)
- [x] Task 33.9: Unit tests — dual-table derivation, birth Paksha determination, nostril tithi logic, Tarabala calculations
- [x] Task 33.10: Update `docs/research/calculation-methodology.md` — mark issues as resolved, document new correct implementation
- [x] Task 33.11: Five Birds reference table (EN/Tamil/Sanskrit) added to User Guide

---

## Sprint 34: Migration + Onboarding UX Polish — Complete (PR #131) ✅ — bundled into v1.5.0

> **Note:** Merged to `main`/staging but NOT released as a standalone v1.4.2.
> Bundled with Sprint 35 into a single **v1.5.0** release (owner decision). The prior
> "v1.4.2" label is retained only in `smoke-test-v1.4.2.md` (scenarios carried into v1.5.0).

> Clears the UX/migration backlog from v1.4.0/v1.4.1 preview + prod testing.
> Leads with the missing auto-recalculation (Task 33.6 was never actually implemented).

- [x] Task 34.1: Auto-recalculate birth bird on app load — if profile has `birthDateEpoch`, recompute via `birthBirdFromNakshatraAndPaksha()` and update if different from stored value. Show a one-time notice ("Your bird has been updated to {Bird} based on corrected calculations") when a change occurs. *(`BirdMigrationService` + `birdMigrationProvider` + `BirdMigrationOnLoadWidget` wired into main.dart.)*
- [x] Task 34.2: Onboarding — 3 equal-weight tabs: "I know my star" / "Calculate from DOB" / "Calculate from name" (promote NameBirdParser from subtle link to co-equal tab)
- [x] Task 34.3: Onboarding — summary confirmation page: shows name, derived bird (+ how it was derived: nakshatra/DOB/name), location, storage mode. Each row has "Edit" to jump back; final "Complete Setup" button. *(New step 4; totalSteps 4→5; `goToStep()`.)*
- [x] Task 34.4: GuidedNostrilTest — add reset/restart button + reorder buttons to anatomical order: Lunar (Left) → Sushumna (Both) → Solar (Right)
- [x] Task 34.5: Oracle history — desktop delete: trash icon on hover (mouse), keep swipe-to-delete for touch. Both trigger same confirmation dialog.
- [x] Task 34.6: Wire WebGeolocation into app startup — call `WebGeolocation.getCurrentPosition()` on app open (web), update profile location if >5km from stored. Graceful fallback if permission denied. *(Conditional-export facade `geolocation.dart` + stub keeps mobile builds clean; `LocationOnOpenService`/`Widget`.)*
- [x] Task 34.7: Unit tests (`location_service_test.dart`; auto-recalc + name-path derivation already covered by existing pakshi/oracle tests) + updated calculation-methodology.md / user-guide.md for onboarding + location changes

**Preview-testing fixes (folded into PR #131):**
- [x] Localized the DOB tab's IST-assumption note (`onboardingIstAssumption`, EN + TA) — was a hardcoded English string.
- [x] Gated onboarding **Complete Setup**: added `OnboardingState.isComplete` (requires birth bird + current location); button disabled until complete, summary shows a warning banner naming what is missing.

**Deferred / follow-up (NOT in PR #131):**
- [ ] Task 34.8: Geolocation-first Location step — on web, attempt browser geolocation first with the **city picker as fallback** on denial/unavailable; keep the >5 km auto-update **silent**. Mobile/desktop keep the picker as source of truth. (Owner-confirmed strategy.)
- [ ] Deferred manual verification: Task 34.1 auto-recalc (owner to test later).

---

## Sprint 35: Somatic Intervention Engine (v1.5.0) — Complete (PR #132) ✅ — 🚀 Released v1.5.0-web (2026-09-04)

> **Released:** v1.5.0-web shipped to production 2026-09-04 (tag `v1.5.0-web`),
> bundling Sprint 34 + Sprint 35. Promotion PRs: #133 (release/v1.5.0→main),
> #134 (main→prod). Two CI fixes were needed during release: #135 (coverage
> gate 19%→18%) and #136 (web integration tests made non-blocking — flaky +
> stale; fate to be decided in a planning session).

> **Release batching decision (owner-approved):** Sprint 34 (was v1.4.2) and Sprint 35
> are bundled into a **single v1.5.0 release**. Sprint 34 is already merged to `main`/staging
> but NOT released separately — v1.4.2 does not ship on its own. One combined smoke test on
> staging covers BOTH sprints (Sprint 34 deferred items + all of Sprint 35), then one
> `/release-start` → `/release-finish` cycle for v1.5.0. Batch capped at two sprints.
>
> **Smoke-test structure:** carry the `smoke-test-v1.4.2.md` scenarios (34.1 auto-recalc still
> to be verified) forward into `smoke-test-v1.5.0.md`, appended with Sprint 35 sections.
> **CRITICAL gate:** Task 35.1 schema migration must be smoke-tested for BOTH fresh install
> and upgrade-from-existing-profile (migration is historically the highest-risk area).
>
> **Spec reference:** `docs/research/advanced_somatic_mastery.md` §1 + §3 (fully specified —
> Dart domain models, Drift schema, cross-lateral mapping table, timer durations, state machine).

- [x] Task 35.1: SomaticInterventionLogs Drift table + schema migration *(schema v4→5; idempotent onUpgrade checks sqlite_master; SomaticInterventionRepository)*
- [x] Task 35.2: SomaticInterventionSession model — type, targetFlow, initialFlow, success evaluation *(+ CrossLateralMapping, BodySide, InterventionType durations)*
- [x] Task 35.3: Intervention Timer Rooms — full-screen Material 3 countdown (180s posture, 300s axillary) *(SomaticTimerRoom)*
- [x] Task 35.4: Sama Vritti pacer animation (4:4:4:4 equal-ratio breathing guide) *(SamaVrittiPacer)*
- [x] Task 35.5: Cross-lateral instruction cards (contralateral body positions per target flow) *(CrossLateralInstructionCard)*
- [x] Task 35.6: Validation flow — auto-trigger GuidedNostrilTest on timer completion, log outcome *(wired in SomaticTimerRoom._onCompleted → repo.insertLog)*
- [x] Task 35.7: Integration with AlignmentChecker — show [Clear Breath Channel] action when blocked *(AlignmentResultWidget + InterventionSelectorSheet)*
- [x] Task 35.8: Tamil translations for intervention UI *(19 keys EN+TA, parity + no mixed-script verified)*
- [x] Task 35.9: Unit tests (SomaticInterventionSession domain) + user-guide.md feature section + spec status update

---
## Sprint 36: Stability & Test Hardening (v1.6.0) — ✅ Shipped v1.6.0-web (PR #141)

> **Goal:** pay down the CI/testing debt exposed during the v1.5.0 release before
> adding new features — so the product and its quality signals are trustworthy.
> No new user-facing features; this is a hardening release. Priority-ordered.

- [x] Task 36.1: **Fix + re-gate the in-repo web integration tests.** Repair the two failing tests — the onboarding-launch `ConnectionClosedException` (ChromeDriver stability) and the stale dashboard assertion (`"Last 7…"` / current UI) — then remove `continue-on-error` so `Integration Tests (Web)` is a trustworthy gate again. *(Migration to the Playwright E2E repo is deferred to a future decision.)* → `app_test.dart` stabilized (stable `pump()`, stale assertion dropped, nav test un-skipped); `ci-full.yml` `continue-on-error` removed + bounded ChromeDriver readiness poll. *(Integration job runs on `push:[main]` / `pull_request:[prod]` — validated at merge + prod promotion.)*
- [x] Task 36.2: **Un-skip the navigation widget test** (`test/widget_test.dart:109`, `skip: true`) — fix the stale `"3 days"` assertion and use a stable `pump()` pattern (no `pumpAndSettle` with stream providers), then remove the skip. → done; un-skipped and green in CI Fast (Tier 1).
- [x] Task 36.3: **DB migration existence-check helper.** Add a small, unit-tested utility (e.g., `tableExists` / `columnExists` via `PRAGMA`/`sqlite_master`) to replace the ad-hoc per-migration checks; refactor existing migrations onto it. Addresses the #1 historical failure class (v1.2.1). → `lib/database/migration_helpers.dart` + `onUpgrade` refactor + `test/database/migration_helpers_test.dart`.
- [x] Task 36.4: **Deep-verify auto-recalc (Task 34.1) on the existing-profile upgrade path** + add a regression test proving an old-logic profile is corrected on load (and a no-DOB profile is left untouched). → `test/features/onboarding/bird_migration_service_test.dart` (corrected / untouched / idempotent / empty-DB).
- [x] Task 36.5: **Lift coverage + re-raise the gate.** Add unit/widget tests for the Sprint 35 somatic UI (timer room, pacer, selector, instruction card) to bring line coverage back to ≥19%, then raise `ci-full.yml` `THRESHOLD` 18 → 19. → 5 somatic tests added; gate raised 18 → 19. *(Coverage % is validated by the full-suite job on `push:[main]`.)*
- [x] Task 36.6: **Geolocation-first onboarding (Task 34.8).** On web, try browser geolocation first on the Location step with the city picker as fallback; keep the >5 km auto-update silent. Mobile/desktop keep the picker as source of truth. → `onboarding_screen.dart` location step; city-picker fallback preserved; +4 EN/TA l10n keys.
- [ ] Task 36.7: **Housekeeping** — backfill the missing `v1.4.1-web` git tag. → **prepared for owner** (tag `v1.4.1-web` @ `bc959c0`); Kiro does not create tags.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** - on `main` (PR #141). _(owner/orchestrator - Kiro cannot merge)_
- [x] **PR link** - [#141](https://github.com/vteial/saranidhi/pull/141) (CI Fast green: Analyze / Tier 1 tests 403 passing / Build web; full-suite coverage 18→19 + re-gated integration tests validated on merge-to-main / prod promotion). _(owner/orchestrator)_
- [x] **Docs updated** - dev-workflow Lessons/Gotchas (DB migration existence-check helper, integration-test fix + re-gate), any relevant docs.
- [x] **Tests** - full suite intended green; skipped navigation test un-skipped; new migration-helper + auto-recalc + somatic-UI tests added (CI is the authoritative gate).
- [x] **Smoke test** - verification scenarios added to `smoke-test-v1.6.0.md` (existing-profile upgrade auto-recalc + onboarding geolocation-first + migration idempotency + regression).
- [x] **Valuation report** - Sprint 36 row added (+20% over AI-estimated time).
- [x] **Tracker updated** - status ✅. _(owner/orchestrator - flips only on merge)_
- [x] **User Guide** - `n/a`: internal hardening sprint with no user-facing capability change, so there is nothing new to document for end users (per the epic-boundary rule).

> **Epic-boundary rule:** internal hardening sprint — User Guide update is `n/a`
> (no user-facing capability change); reasoning noted in the checklist above.

---

## Sprint 37: Birth-Bird Engine Correction (v1.7.0) — ✅ Complete (PR #167)

> **Goal:** correct a **live calculation error** in the shipped Panja Pakshi engine —
> the birth-bird derivation — surfaced by the Panja Pakshi corpus audit and
> owner-adjudicated in **CONF-PP-001…005**. The shipped `PakshiCalculator` uses a
> Pulippani 5-5-5-5-7 nakshatra partition and a dual bright/dark table; the
> lineage-unanimous truth is **5-6-5-5-6** with a **single permanent birth-star
> table**. This mis-assigns the birth bird (and therefore every downstream state,
> yama, and oracle result) for real users. Correctness release; no new features.
>
> **Process:** per the confirmed division of labor, **the implementation is done in
> the Antigravity IDE coding setup** (Saranidhi local dev; local `flutter test`/`analyze` before PR);
> **Kiro Web authored the spec** ([`docs/process/sprints/sprint-37-birth-bird/spec.md`](sprints/sprint-37-birth-bird/README.md))
> and will **review the resulting PR**. Bird calc is correctness-critical → local
> green test run is required before it ships (v1.2.1 lesson).

- [x] Task 37.1: **CONF-PP-001 — nakshatra partition 5-5-5-5-7 → 5-6-5-5-6.** Update the bright/single table in `pakshi_calculator.dart` so Pooram/Purva Phalguni → Owl, Visakam/Vishakha → Crow, Uthiradam/Uttara Ashadha → Rooster. (See spec §2.)
- [x] Task 37.2: **CONF-PP-002 — single permanent birth-star table.** The known-birth-star path uses ONE permanent (Valarpirai) table — no Krishna reverse-swap. Neutralize `birthPaksha` in `birthBirdFromNakshatraAndPaksha`; retire/collapse the dark table for the birth-star path. (Spec §3.)
- [x] Task 37.3: **Name-initial fallback carries the paksha swap.** Add `birthBirdFromNameInitialAndPaksha(initial, paksha)` — the waxing/waning bird split applies ONLY to the name-initial (Nama Pakshi) path, per lineage. Wire it as the fallback when both nakshatra and DOB are unknown. (Spec §4.)
- [x] Task 37.4: **Existing-user re-migration — cover ALL affected users.** The wired `BirdMigrationService` already re-derives DOB-based profiles on load; **extend it to also correct manual "known-star / no-DOB" profiles** (owner decision: re-migrate them via the corrected single table — the old bird is simply wrong). Add regression tests for both paths + idempotency. (Spec §5.)
- [x] Task 37.5: **CONF-PP-003 — friend/enemy matrix** in `pakshi_attributes.dart` → unified: Vulture allies Peacock+Owl, enemies Crow+Rooster (etc., full table in spec §6).
- [x] Task 37.6: **CONF-PP-004 — ruling planets** → Vulture=Jupiter, Owl=Venus, Crow=Mars, Rooster=Mercury, Peacock=Saturn (+ dependent colour associations). (Spec §6.)
- [x] Task 37.7: **CONF-PP-005 — cardinal directions** → phase-dependent (Valarpirai/Theipirai sets), replacing the static assignments. (Spec §6.)
- [x] Task 37.8: **Tests + docs.** Update `pakshi_calculator_test`, `pakshi_attributes_test`, `onboarding_test`, `bird_migration_service_test` to the corrected values; add the 3 disputed-star cases (Pooram→Owl, Visakam→Crow, Uthiradam→Rooster) + owner's Pushya/Krishna→**Owl** case; refresh `calculation-methodology.md` §1 and cross-link the CONF-PP resolutions.

> **Deferred:** CONF-PP-006 (dual equal/weighted sub-yama modes + settings toggle) — it is a **new user-facing option**, not a correction; scheduled to a later sprint to keep v1.7.0 a tight correctness release.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #167). _(owner/orchestrator — Kiro cannot merge)_
- [x] **PR link** — [#167](https://github.com/vteial/saranidhi/pull/167) (CI green: Analyze / Fast Tests / Build + Full Suite; local run 546 pass / 4 known-CloudKit baseline, analyze clean, `build web` clean). Implemented in the Antigravity IDE coding setup; Kiro Web reviewed (incl. Antigravity source-verification of the name-initial waning 5-cycle — exact match to workshop + master book).
- [x] **Docs updated** — `calculation-methodology.md` §1 rewritten to 5-6-5-5-6 + single permanent table; CONF-PP cross-links.
- [x] **Tests** — corrected derivation + 3 disputed stars + Pushya/Krishna→Owl + re-migration (DOB & manual paths) + idempotency; local green before PR (macOS baseline = same 4 known CloudKit failures and no others).
- [x] **Smoke test** — scenarios in `releases/v1.7.0/smoke-test.md`: existing Pushya/Krishna user sees bird change Cock→Owl on load; manual-star user corrected; onboarding new user gets 5-6-5-5-6 bird.
- [x] **Valuation report** — Sprint 37 row added (+20% over AI-estimated time).
- [x] **Tracker updated** — status ✅ (this update).
- [x] **User Guide** — update the birth-bird section (corrected partition; note existing users may see a one-time corrected bird) — real capability/accuracy change, so **not** `n/a`.

> **Migration note (v1.4.1 lesson):** this changes existing users'' stored birth
> bird. The on-load `BirdMigrationService` must re-derive on app open (not rely on
> manual "Recalculate from DOB"), and Task 37.4 extends it to the manual/no-DOB
> profiles too. Test the existing-user UPGRADE path explicitly, not just fresh
> onboarding.

---

## Sprint 38: Integrated Aruḍam — Slice 1 (v1.8.0) — ✅ 🚀 Shipped v1.8.0-web (PR #181)

> **Goal:** ship the first slice of the flagship **[★ Integrated Aruḍam](BACKLOG.md#-flagship--integrated-aruḍam)**
> epic — an **always-on "Aruḍam Now" verdict card on Home** that fuses the separate
> engines (Sara Kalai swara × Panja Pakshi bird-state × Hora/Tarabala × inauspicious
> windows) into ONE answer to *"is now a good moment, and what should I do?"*.
> Scoring = **Moment × Readiness** (Moment sets the ceiling; breath is a readiness
> multiplier — aligned ~1.0 / misaligned ~0.75, **never a floor-lock**). Owner-confirmed
> in the Phase-2b `/plan` (PR #179).
>
> **North Star:** the app cultivates **natural** alignment as a lifelong practice — it
> never sells shortcuts. Forced shifting is **urgency-only + warning-toned**; the app
> must never present it as the "fix"/success path.
>
> **Process:** spec → coding-setup → review (Kiro Web authors the spec + reviews;
> Antigravity IDE implements + local green before PR). **Correctness-critical:** Task
> 38.3 touches shipped calculation logic (`DaylightSegmentResolver`) → local `analyze`
> + full `flutter test` green before the PR is required (v1.2.1 lesson), and the
> refactor must be **behavior-preserving for existing day-time Oracle verdicts**.
>
> **Engine reality:** the fusion is ~80% already built inside `OracleCompositeEngine`
> but trapped in the Oracle screen (pull-only); `dashboardDataProvider` already
> assembles every ingredient 24h. So most of this slice is **extraction + wiring + one
> card**, plus the night floor-lock fix.

- [x] Task 38.1: **Extract `IntegratedArudamEngine`** from `OracleCompositeEngine` so the composite fusion (bird-state × Tarabala × Hora-Swara × category) is callable from the dashboard, not only the Oracle screen. Reuse the existing bands (Siddha/Vardhana/Mandha/Stambhana/Sunya) + bilingual guidance. **Behavior-preserving:** the Oracle keeps producing identical verdicts through the extracted engine.
- [x] Task 38.2: **Fuse breath-alignment as the Readiness multiplier** (Moment × Readiness): wire `AlignmentChecker`'s result into the score — aligned → ~1.0, misaligned → ~0.75 (uniform for v1; tuned later via Accuracy Calibration), Sushumna → existing Yoga-context rule. Never a floor-lock.
- [x] Task 38.3: **24h-correct the inauspicious floor-lock** — replace/extend the day-only `DaylightSegmentResolver` path so Rahu/Emakandam (and night equivalents) gate correctly after sunset. **Regression-critical** (see DoD).
- [x] Task 38.4: **Ambient "Aruḍam Now" verdict card on Home** — always-on, reads `dashboardDataProvider`, shows band + the **two-clock plain-language breakdown** (Moment: bird/Hora · You: aligned?). Honest-but-partial when swara is stale (reuse the confirmed staleness rule — degrade to "expected + check", never fabricate a match).
- [x] Task 38.5: **Natural-vs-forced framing** — misalignment default guidance = *wait / accept / note*; forced-shift only behind a secondary, **warning**-toned "Urgent?" affordance ("depleting; an exception, not a habit"); language never promises success (CONF-016/017: a nudge, not a guarantee). Loop ends with "re-check", not "done".
- [x] Task 38.6: **Reward natural alignment — flag only (analytics rework deferred).** Add the data flag distinguishing force-shifted sessions so they are **not** rewarded as natural alignment. Scope = design + persist the flag; the full streak/analytics rework is a fast-follow, not this sprint.
- [x] Task 38.7: **Bilingual (EN/TA) verdict states + framing**, keeping the sacred tone.

> **Explicitly out of scope (named fast-follows, not this slice):** the "Why?"
> provenance accordion; native ambient surface (widget/watch/macOS); calendar-aware
> proactive nudge; tuning the 0.75 penalty via the 7-day 3-way comparison; the full
> streak/analytics natural-alignment rework.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #181, merge `d83347d`). _(owner merged — Kiro cannot merge)_
- [x] **PR link** — [#181](https://github.com/vteial/saranidhi/pull/181) (CI green pre-merge: Analyze / Fast Tests / Build + Full Suite + Integration; local run 564 pass / 4 known-CloudKit baseline / 0 regressions, analyze clean, web build clean). Implemented in the Antigravity IDE coding setup; **Kiro Web reviewed the real diff and APPROVED** (regression gate verified — Oracle day-time behavior preserved, alignment-feeds-score is the authorized Q2-A change, night floor-lock now gates).
- [x] **Regression gate (Task 38.3/38.1)** — **existing Prasanam Oracle day-time verdicts are UNCHANGED** by the engine extraction + floor-lock refactor (add/keep tests pinning current day-time scores), **AND** night verdicts now gate correctly (Rahu/Emakandam after sunset). Extraction refactors are exactly where behavior silently drifts — this must be proven, not assumed.
- [x] **Docs updated** — `calculation-methodology.md` (integrated verdict + Moment × Readiness + night floor-lock); User Guide gets the "Aruḍam Now" card + the natural-vs-forced philosophy.
- [x] **Tests** — `IntegratedArudamEngine` unit tests (Moment × Readiness math, misalignment penalty, Sushumna-in-Yoga, night floor-lock); Oracle-unchanged regression tests; verdict-card widget test; local green before PR.
- [x] **Smoke test** — scenarios authored for v1.8.0 (verdict card day + night; aligned vs misaligned; stale-swara degrade; forced-shift warning tone; EN/TA); relocated at `/release-start` to `docs/testing/releases/v1.8.0/smoke-test.md` (repo convention) and executed ✅ PASS.
- [ ] **Valuation report** — Sprint 38 row (+20%) — deferred to `/sprint-update`.
- [x] **Tracker updated** — status ✅ (this `/sprint-finish`).
- [x] **User Guide** — "Aruḍam Now" section + the natural-alignment philosophy — real capability change, so **not** `n/a`.

---

## Sprint 39: ★ Integrated Aruḍam — "Why?" Provenance Accordion (v1.9.0) — ✅ 🚀 Shipped (PR #196)

> **Shipped to production** as **v1.9.0-web** (2026-09-12, tag `v1.9.0-web` @ `prod`).
> Feature PR [#196](https://github.com/vteial/saranidhi/pull/196) (merge `8a7aa62`) →
> release-start PR #199 → main→prod promotion PR #200. Smoke test ✅ **PASS** (6/6 + regression
> eyeball + version confirm, on the PR #199 Vercel preview via the automation-bypass).
> Antigravity implemented + local green (573 pass / 4 known-CloudKit / 0 other);
> **Kiro Web reviewed the real diff and approved** — behavior-preserving (zero test-assertion
> deletions), full EN/TA parity (pure Tamil script), doctrinal copy honors the North Star.
> Release dossier: [`docs/testing/releases/v1.9.0/`](../testing/releases/v1.9.0/README.md).

> **Dossier:** [`sprints/sprint-39-why-accordion/`](sprints/sprint-39-why-accordion/README.md)
> ([spec](sprints/sprint-39-why-accordion/spec.md)). A named **fast-follow** of the flagship
> [★ Integrated Aruḍam](BACKLOG.md#-flagship--integrated-aruḍam) epic — it delivers
> the **verdict-transparency** promise slice 1 (Sprint 38) deliberately deferred.
>
> **What:** a tap-to-expand **"Why?"** accordion on the always-on "Aruḍam Now" verdict card
> that explains the verdict **doctrinally, in plain language, with provenance** — each
> contributing factor cites the corpus practice + CONF id it rests on. Owner-confirmed rules:
> **no raw math, no tooltips**, **collapsed by default**, bilingual EN/TA.
>
> **Process:** spec → coding-setup → review (Kiro Web authors + reviews; Antigravity IDE
> implements + local green before PR). **Transparency sprint, not a scoring sprint** — the
> scoring math, bands, and floor-lock are untouched (behavior-preserving; see DoD).

- [x] Task 39.1: **Add a structured factor breakdown to the engine result** — `ArudamFactor` enum + `FactorStrength` + `ArudamReason{factor, strength, conf}`; add a `List<ArudamReason> reasons` field to `IntegratedArudamResult`, built inside `evaluate()` from the factors already computed there. **Behavior-preserving:** one new field only; no existing field changes; Oracle path unaffected.
- [x] Task 39.2: **Provenance/citation source of truth** — each `ArudamReason` carries its CONF id (bird-state → CONF-PP-004, hora-swara → CONF-014, tarabala → CONF-PP-001/002, harmony → CONF-015, readiness → CONF-016/017, Sushumna → CONF-026, floor-lock → CONF-018). Documented in the engine (data = source of truth), not duplicated in the widget.
- [x] Task 39.3: **Render the "Why?" accordion in the card** — a small stateful `_WhySection` (collapsed by default) inserted as the last child of the card `Column`; reasons grouped **Moment / You**, or a single **Blocked** reason when floor-locked; new bilingual `arudamWhy*` ARB keys; **zero hardcoded `Text()`**.
- [x] Task 39.4: **Keep the Oracle path unaffected** — `OracleCompositeEngine` delegate output identical; the Oracle screen renders identically (leaving `reasons` unread is fine).
- [x] Task 39.5: **Tests** — engine `reasons` per case (aligned / misaligned / stale-omits-readiness / Sushumna / floor-lock single-reason + `conf` strings); card collapse-by-default → expand → provenance text + `CONF-` citation + floor-lock + misaligned; existing engine + card tests pass **unchanged**.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #196, merge `8a7aa62`). _(owner merged — Kiro cannot merge)_
- [x] **PR link** — [#196](https://github.com/vteial/saranidhi/pull/196) (CI green: Analyze / Fast Tests / Build + Full Suite). Antigravity implemented + local green before PR; **Kiro Web reviewed the real diff and approved**.
- [x] **Regression gate** — `IntegratedArudamResult` gains one field (`reasons`) only; `evaluate()` returns identical `score/momentScore/readinessMultiplier/band/isFloorLocked/guidance`; Oracle output + screen unchanged; the collapsed card renders exactly as today. **Verified: zero deletions in existing engine/card test assertions.**
- [ ] **Docs updated** — User Guide ("Why?" accordion + how provenance is surfaced) + `calculation-methodology.md` (factor→CONF note) — **deferred to `/sprint-update`** (PR #196 was code+l10n only; stakeholder docs are the `/sprint-update` + docs-audit job).
- [x] **Tests** — engine + card tests extended (reasons per case; collapse/expand/provenance/floor-lock/misaligned + Tamil-locale); existing tests unchanged; local green (573 / 4 CloudKit / 0 other) before PR.
- [ ] **Smoke test** — scenarios added to the next `smoke-test` (collapse/expand; provenance visible; floor-lock explanation; EN/TA "Why?") — **at `/release-start` v1.9.0**.
- [ ] **Valuation report** — Sprint 39 row (+20%) — **at `/sprint-update`**.
- [x] **Tracker updated** — status ✅ (this `/sprint-finish`).
- [ ] **User Guide** — real capability change (verdict transparency), so **not** `n/a` — **updated at `/sprint-update`**.

---

## Sprint 40: Chronobiology & Holistic Guidance (v1.10.0) — ✅ 🚀 Shipped (PR #202)

> **Shipped to production** as **v1.10.0-web** (2026-09-13, tag `v1.10.0-web` @ `prod`).
> Feature PR [#202](https://github.com/vteial/saranidhi/pull/202) (merge `85b3cfb`) →
> release-start PR #205 → main→prod promotion PR #208. Smoke test ✅ **PASS** (8/8 + regression
> eyeball + version confirm, on the PR #205 Vercel preview) + docs-audit ✅ **PASS** (no drift).
> Antigravity implemented + local green (605 pass / 4 known-CloudKit / 0 other; analyze clean;
> web build clean); **Kiro Web reviewed the real diff and approved** — behavior-preserving
> (zero test-assertion deletions), 13/13 EN/TA parity (pure Tamil script), reuses the Sprint 35
> somatic engine, tone reliability-first (CONF-017). Both review-note items from the
> implementation plan (flow-primary temperature tip; verified `localeProvider.code`) resolved
> in code. Release dossier: [`docs/testing/releases/v1.10.0/`](../testing/releases/v1.10.0/README.md).

> **Dossier:** [`sprints/sprint-40-chronobiology/`](sprints/sprint-40-chronobiology/README.md)
> ([spec](sprints/sprint-40-chronobiology/spec.md)). Derives from the
> [Chronobiology & Holistic Guidance](BACKLOG.md#chronobiology--holistic-guidance)
> backlog epic.
>
> **What:** turns the app from "what is my rhythm now" into "your rhythm has drifted — here
> is a holistic correction," grounded in the chronobiology corpus. All bilingual EN/TA,
> gentle/reliability-first tone (CONF-017), never medical-diagnostic.
>
> **Reuse, don't rebuild:** the "shift your breath" action routes into the shipped **Sprint 35
> somatic engine** (`lib/features/somatic/`) — no new timed protocol; Pada Gamana / Swara-Ahara
> doctrine prose is **already localized** (`guidePadaGamanaBody`, `guideSwaraAharaBody`).
>
> **Process:** spec → coding-setup → review (Kiro Web authors + reviews; Antigravity IDE
> implements + local green before PR).

- [x] Task 40.1: **`ChronobiologyAnalytics`** — time-weighted sliding-window nostril-**stagnancy** detection (`StagnancyLevel{none,mild,chronic}`, `StagnancyAnalysisResult{level, stuckFlow, continuousDuration}`) over the rolling-24h journal per `advanced_somatic_mastery.md` §2: **mild ≥6h & ≥3 logs; chronic ≥8h & ≥4 logs**; Sushumna breaks a run. Pure Dart, unit-tested.
- [x] Task 40.2: **Wire stagnancy into the dashboard** — add `getEntriesSince(cutoff)` to the journal repo; add `DashboardData.stagnancy` (defaults to `none`); `dashboardDataProvider` reads the last 24h (mirror the hold-time query) and calls the analytics.
- [x] Task 40.3: **Dashboard stagnancy-warning card** — heating (stuck-left/cold → Surya Bhedana + warming) vs cooling (stuck-right/hot → Sheetali + cooling); mild vs chronic tone; **hidden when healthy**; a low-emphasis affordance routes into the existing somatic timer (target = opposite flow).
- [x] Task 40.4: **Swara-Ahara dietary "fire" prompt on the Kriya Focus Card** — flow-aware (`FocusCard` gains an optional `currentFlow`); left-flow at a Kriya/eating moment → flip-to-right nudge into the somatic engine; right-flow → affirming line; short-form ARB keys.
- [x] Task 40.5: **Tattva temperature-regulation tips** — `Tattva.fire`/excess heat → Sheetali (cooling), cold/stuck-left → Surya Bhedana (warming); advisory text only (no new timed protocol); surfaced on the stagnancy card or the tattva row.
- [x] Task 40.6: **Swara Pada Gamana waking advice in the morning summary** — thread a `languageCode` through `generateForToday`/`_generateMorningSummary` (like the window path) so the currently-hardcoded-English body becomes **bilingual**, and append the grounding foot/nostril waking advice. Gated by the existing `notifyMorningSummary` pref.

> **Explicitly out of scope (fast-follows):** Cognitive Energy Budgeting labels; ≥6h/≥8h
> *notification* nudges (vs the dashboard card); a new **timed** Sheetali/Surya Bhedana
> breathwork protocol (advisory text only this sprint); Analytics-screen CSV decision
> (separate `/plan` item); any rewrite of the Sprint 35 somatic engine.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #202, merge `85b3cfb`). _(owner merged — Kiro cannot merge)_
- [x] **PR link** — [#202](https://github.com/vteial/saranidhi/pull/202) (CI green: Analyze / Fast Tests / Build + Full Suite). Antigravity implemented + local green before PR; **Kiro Web reviewed the real diff and approved**.
- [x] **Regression gate** — `DashboardData` + `FocusCard` gained optional/defaulted fields only; no existing field changed; existing dashboard / focus / notification tests pass **unchanged** (verified: **zero deletions** in existing test assertions); `createTestDashboardData` updated with a `none` default.
- [ ] **Docs updated** — User Guide (stagnancy card / Swara-Ahara Kriya prompt / Pada Gamana morning advice / temperature tips) + `calculation-methodology.md` (stagnancy thresholds) — **deferred to `/sprint-update`** (PR #202 was code + l10n only).
- [x] **Tests** — `ChronobiologyAnalytics` (14) + `SomaticAdvice` (5) + `getEntriesSince` repo + dashboard-provider stagnancy + stagnancy-card (6) + focus-card (7) + morning-summary EN/TA (notification scheduler) + tattva-tip; existing tests unchanged; local green (605 / 4 CloudKit / 0 other) before PR.
- [ ] **Smoke test** — scenarios (stagnancy card mild/chronic + heating/cooling; Kriya prompt flow states; morning-summary Pada Gamana EN/TA) — **at `/release-start` v1.10.0**.
- [ ] **Valuation report** — Sprint 40 row (+20%) — **at `/sprint-update`**.
- [x] **Tracker updated** — status ✅ (this `/sprint-finish`).
- [ ] **User Guide** — real capability change, so **not** `n/a` — **updated at `/sprint-update`**.

---

## Sprint 41: Analytics Tidy (CSV → Settings) + Tamil l10n fixes (v1.10.1) — ✅ 🚀 Shipped (PR #211)

> **Shipped to production** as **v1.10.1-web** (2026-09-13, tag `v1.10.1-web` @ `prod`).
> Feature PR [#211](https://github.com/vteial/saranidhi/pull/211) (merge `8400e69`) →
> release-start PR #214 → main→prod promotion PR #216. **Slim** smoke ⚠️ PASS (3/3 + version;
> light patch, v1.8.1 precedent) — CSV-from-Settings incl. web share ✅, layout ✅, targeted Analytics
> Tamil ✅ — with **BUG-v1.10.1-01** noted (pre-existing cosmetic Monthly-Patterns day-name l10n debt,
> owner-accepted, backlogged, NOT a S41 regression). Antigravity implemented + local green (615 pass);
> **Kiro Web reviewed the real diff and approved**; owner confirmed the Tamil strings (`யா`/`நா`/`வி`).
> Release dossier: [`docs/testing/releases/v1.10.1/`](../testing/releases/v1.10.1/README.md).
>
> **Scheduled via `/plan`.** A deliberately **small, low-risk** sprint (no core-calc changes) —
> a clean quick release before the correctness-critical Sprint 42.
>
> **What:** (1) move the Analytics `_ExportCard` (journal-only CSV) to **Settings** alongside the
> full JSON export/import — keep the CSV (built + useful, just mis-placed; owner-decided option 2),
> free the Analytics slot; (2) fix the **Analytics-page Tamil localization** gaps (hardcoded /
> untranslated strings — the recurring partially-localized-widget miss).
>
> **Vehicle:** spec → coding-setup → review (low-risk; a widget-move + ARB additions, no engine
> logic). Ships as **v1.10.1** (patch).

- [x] Task 41.1: **Move CSV export Analytics → Settings.** Relocate `_ExportCard` (`AnalyticsCalculator.generateCsv` / `csvExportProvider`) into the Settings data-export area beside the JSON export; remove it from the Analytics screen. Keep behavior identical (share-sheet/download). Free the Analytics slot (leave clean, no placeholder).
- [x] Task 41.2: **Analytics Tamil l10n audit + fix.** Find hardcoded-English / untranslated `Text()` on the Analytics screen; move to ARB (EN + pure-Tamil), swap to `l10n.*`. Pre-PR Tamil-mode eyeball.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #211, merge `8400e69`). _(owner merged)_
- [x] **PR link** — [#211](https://github.com/vteial/saranidhi/pull/211) (CI green). Antigravity implemented + local green before PR; **Kiro Web reviewed the real diff and approved**.
- [x] **Regression gate** — no core-calc/engine change; `generateCsv` untouched (CSV byte-identical); no schema change; existing analytics/settings tests pass unchanged (verified).
- [x] **Tests** — `generateCsv` unit + Settings CSV-button widget + Analytics EN/TA locale render + l10n getter/parity; local green (615 / 4 CloudKit / 0 other).
- [ ] **Smoke test** — CSV export from Settings + Analytics screen in Tamil (no leakage) — **at `/release-start` v1.10.1**.
- [ ] **Valuation report** — Sprint 41 row (+20%) — **at `/sprint-update`**.
- [x] **Tracker updated** — status ✅ (this `/sprint-finish`).
- [ ] **User Guide** — CSV export now lives in Settings — **updated at `/sprint-update`** (feature PR was code + l10n only).

---

## Sprint 42: ★ Swara Clock Engine & Weekday Udhaya Calibration (v1.11.0) — ✅ 🚀 Shipped (PR #220, v1.11.0-web)

> **Dossier:** [`sprints/sprint-42-swara-clock/`](sprints/sprint-42-swara-clock/README.md) —
> spec (Kiro Web) → implemented (Antigravity, local green) → reviewed (Kiro Web) → merged (PR #220).
>
> **Scheduled via `/plan` — correctness-critical.** Fixes how the app predicts the **expected
> nostril** (the readiness half of the flagship Aruḍam verdict). Owner-adjudicated doctrine; full
> rationale + provenance in the
> [Swara Clock Engine epic](BACKLOG.md#swara-clock-engine--weekday-udhaya-nostril-pattern-correction).
>
> **The fix (two owner-confirmed calls):**
> 1. **Rebuild expected-nostril on the 1-hour / 24-cycle swara clock (CONF-014)** — decouple from
>    the Pakshi bird-state yama clock (which today wrongly drives it via `nostril_pattern.dart`).
> 2. **Seed dawn from the CONF-013 Weekday Udhaya table** (NOT tithi): 1h days Sun R / Mon L /
>    Thu-Shukla L / Sat R; 2h days Tue R / Wed L / Thu-Krishna R / Fri L (Heating=R, Cooling=L,
>    Thu flips by paksha). 1h days alternate hourly from the seed; 2h days hold the seed for the
>    2-hour Udhaya inception window, then alternate hourly.
>
> **Why now (before the pause):** the 7-day Accuracy Calibration compares Saranidhi vs Align27 vs
> Panchangam vs *actual breath* — if the swara clock stays broken, every breath log tests the wrong
> engine. This MUST ship before data collection.
>
> **Vehicle:** the **Sprint 37 birth-bird protocol** — formal spec (Kiro Web) → Antigravity
> implements with a **local green baseline** + isolated test cases against the workshop transcripts
> → Kiro Web reviews the real diff. Correctness-critical: local green required before PR (not CI-only).

- [x] Task 42.1: **New `SwaraClock` engine** — expected nostril on the **1-hour / 24-cycle** clock (sunrise-anchored civil day, CONF-001), replacing the yama-based prediction path.
- [x] Task 42.2: **CONF-013 Weekday Udhaya dawn seed** — the weekday→(nostril, 1h/2h) table incl. the Thursday paksha split; seeds the first swara at astronomical sunrise.
- [x] Task 42.3: **Hourly progression** — 1h-days alternate every hour from the seed; 2h-days hold the seed 2h (Udhaya inception) then alternate hourly; correct across the full 24h (day + night).
- [x] Task 42.4: **Rewire consumers** — `AlignmentChecker` (journal alignment + `expectedFlow`), the Aruḍam Now **readiness multiplier**, and the **Nostril Pattern dashboard card** (+ next-switch countdown → the ~1h swara switch, not the yama boundary) all read the new `SwaraClock`. Retire/replace `NostrilPattern.expectedFlowForYama`.
- [x] Task 42.5: **Regression gate** — Pakshi **bird-state / yama** logic UNCHANGED (pin with tests); only the nostril clock moves. Explicit `SwaraClock` tests: each weekday seed, 1h vs 2h dawn, hourly alternation, day/night boundary, sunrise anchoring.
- [x] Task 42.6: **Citation cleanup** — re-key the `integrated_arudam_engine.dart` floor-lock citation off `CONF-018` (which is the Day/Night macro-seal, not the inauspicious-window rule) to `PP-ORACLE`.
- [x] Task 42.7: **Bilingual (EN/TA)** for any new/changed nostril-pattern copy; Nostril Pattern card + guidance reflect the 1h clock.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #220, merge commit `3303171`). _(owner merged)_
- [x] **PR link** — [#220](https://github.com/vteial/saranidhi/pull/220) (CI green: Analyze / Fast Tests / Build + Full Suite). Antigravity implemented + **local green before PR**; **Kiro Web reviewed the real diff** (fix commit `0055dea` corrected doc tables + unified pre-dawn anchoring).
- [x] **Regression gate** — bird-state/yama/Pakshi outputs UNCHANGED (pinned); Aruḍam Now score changes ONLY where the corrected nostril clock legitimately changes readiness; no schema change.
- [x] **Docs updated** — User Guide (Nostril Pattern now on the ~1h swara clock + weekday dawn rule) + `calculation-methodology.md` (new §: Swara Clock + Weekday Udhaya table) + the CONF-018 citation fix.
- [x] **Tests** — `SwaraClock` unit tests (weekday seeds, 1h/2h dawn, hourly progression, boundaries); alignment/readiness regression; existing bird/Pakshi tests unchanged & green; local green before PR.
- [ ] **Smoke test** — expected-nostril matches a checked nostril at a known weekday sunrise (the "Sunday morning" test); next-switch countdown ≈ hourly; EN/TA. _(at `/release-start v1.11.0`)_
- [ ] **Valuation report** — Sprint 42 row (+20%) at `/sprint-update`.
- [x] **Tracker updated** — status ✅.
- [x] **User Guide** — real capability/accuracy change, so **not** `n/a`.

---

## Sprint 43: Localization Defect Fixes (v1.11.1) — ✅ 🚀 Shipped (PR #227, v1.11.1-web)

> **Dossier:** [`sprints/sprint-43-l10n-fixes/`](sprints/sprint-43-l10n-fixes/README.md) —
> spec (Kiro Web) → implemented (Antigravity, local green) → reviewed (Kiro Web) → merged (PR #227).
>
> **Scheduled via `/plan` — a small, tight bug-fix patch.** Clears the known localization
> defects (the recurring "partially-localized widget / value-not-localized" miss — same class as
> the v1.8.1 notification-l10n hotfix and BUG-v1.10.1-01), plus one trivial parked citation fix.
> Ships as **v1.11.1-web** (patch). Bug-only — no new features.
>
> **Vehicle:** 43.1 + 43.3 are trivial (additive ARB key / one-line doc-comment) — low risk.
> 43.2 touches the analytics domain model + a widget, so the whole sprint goes through the
> **spec → Antigravity (local green) → Kiro Web review** path with a localized-weekday test, not
> CI-only.

- [x] Task 43.1: **BUG-v1.11.1-01 — About-card Developer name not localized.** In Tamil mode the Developer row value is the hardcoded Latin `Eialarasu` (`about_card.dart:87` `value: 'Eialarasu'`), while the copyright line already localizes the name to `இயலரசு` (`aboutCopyright`) — the same name renders two ways. **Fix:** add ARB key `aboutDeveloperName` (EN `Eialarasu` / TA `இயலரசு`) and use it for the Developer row value. Leave the email + website values as literal identifiers (correctly not localized).
- [x] Task 43.2: **BUG-v1.10.1-01 — Monthly-Patterns day-name value unlocalized.** In Tamil mode the label is localized (`சிறந்த நாள்`) but the value renders the English day name (`Sunday`, not `ஞாயிறு`). Root cause: `AnalyticsCalculator._weekdayName()` (`analytics_calculator.dart:434–443`) returns hardcoded English day strings, stored on `patterns.bestDay`/`worstDay` and rendered raw by `_MonthlyPatternsCard` (`analytics_screen.dart:225–226`). **Fix:** carry the integer weekday on the domain model and map via `DateFormat.EEEE(Localizations.localeOf(context).toString())` in the widget (localize `worstDay` too); add a localized-weekday unit/widget test.
- [x] Task 43.3: **Citation fix — `readiness` factor.** In `integrated_arudam_engine.dart` the `readiness` `ArudamFactor` is cited `CONF-016 / CONF-017` (therapeutic occlusion / Kumbhaka consistency). Since Sprint 42, readiness rides the swara clock → re-key to **`CONF-014`** (the 1-hour swara clock). Update the enum doc-comment + the `ArudamReason` conf string; no logic change. *(Owner-confirmed during the S42 review.)*
- [x] Task 43.4: **DoD sweep** — while in the About + Analytics cards, grep for any other hardcoded display `value:` / `Text('…')` that should be localized (the recurring miss); localize or explicitly justify leaving literal (e.g. email/URL).
- [x] Task 43.5: **BUG-v1.11.1-02 — Best Times card yama prefix not localized.** The Best Times card hardcoded `'Y${entry.yamaNumber}'` (`best_times_card.dart:183`), so Tamil mode showed `Y1` while the Analytics screen already used the localized `yamaShortPrefix` (`யா`). Same class as 43.1/43.2. **Fix:** swap to `'${l10n.yamaShortPrefix}${entry.yamaNumber}'` (`l10n` already in scope in `_BestTimeRow`). Owner-found (2026-09-14). *(Folded into S43 mid-flight — same theme, trivial.)*

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #227, merge commit `7a4d043`). _(owner merged)_
- [x] **PR link** — [#227](https://github.com/vteial/saranidhi/pull/227) (CI green: Analyze / Fast Tests / Build + Full Suite). 43.2 implemented by Antigravity with **local green before PR**; **Kiro Web reviewed the real diff** (approved; folded in Task 43.5 mid-review, commit `ccbab10`).
- [x] **Tests** — localized-weekday tests for 43.2 (`analytics_screen_l10n_test.dart` + `analytics_calculator_test.dart`); `about_card_test.dart`; readiness-citation assertions updated; EN/TA ARB key parity maintained (43.1's `aboutDeveloperName` in both); suite green.
- [x] **Pre-PR Tamil gate** — About card (Developer name → `இயலரசு`) + Analytics Monthly-Patterns (day → `ஞாயிறு`) verified in Tamil mode via widget tests. _(Best Times `யா` badge from 43.5 to eyeball on the release preview.)_
- [ ] **Docs updated** — `project-evaluation.md` Resolved Defects rows (BUG-v1.11.1-01 + -02 + BUG-v1.10.1-01) at `/sprint-update`; CHANGELOG `[1.11.1-web]`.
- [ ] **Smoke test** — cosmetic l10n patch → slim gate (CI green + Tamil-mode eyeball of the three cards on the preview), not a full matrix. Decide light-hotfix-flow vs `/release-start` at release time.
- [ ] **Valuation report** — Sprint 43 row (+20%) at `/sprint-update`.
- [x] **Tracker updated** — status ✅.
- [x] **User Guide** — `n/a` (no user-facing capability change — cosmetic l10n only).

---

## Sprint 44: ★ Practice Sync — Phase 0: owner-stamped safe merge-import (v1.12.0) — ✅ 🚀 Shipped (PR #236, v1.12.0-web)

> **Dossier:** [`sprints/sprint-44-practice-sync-p0/`](sprints/sprint-44-practice-sync-p0/README.md) —
> spec authored (Kiro Web); Antigravity implementation complete; PR #236 open for Kiro Web review.
>
> **Scheduled via `/plan` (owner-confirmed).** Phase 0 of the **Practice Sync** epic — the
> near-term, **zero-backend** win pulled ahead of the Now Surface because it directly affects the
> owner's daily Sara Kalai practice (data split across iPad / iPhone SE / MBP / iMac with no
> aggregate view). See the [Practice Sync epic](BACKLOG.md#-practice-sync--cross-device-aggregate).
>
> **The problem:** the app is per-device local-first, so breath-session / hold-time data lives in
> separate stores on each device — no aggregate streak / trend / personal-best. And today's
> **JSON import is destructive** (`database_exporter.dart` l.77–94 deletes every table before
> insert) with **no owner identity guard** — importing another device's (or another person's)
> file wipes local data or silently mixes two people's practice. **This sprint makes the existing
> manual export/import SAFE** so the owner can aggregate across their 4 devices today, with no
> backend — and lays the owner-identity foundation Phase 1 auto-sync builds on.
>
> **Architecture note:** consciously reframes the principle from *local-first / zero-backend* to
> **local-first WITH optional, user-owned data portability** — offline still works fully; this adds
> a safe merge. No network, no account in Phase 0 (owner ID is locally generated). Grounds the
> Phase-1 auto-sync epic.
>
> **Grounding facts (verified in code this session):** all tables use **UUID v4** `TextColumn id`
> primary keys (`journal_repository.dart` `_uuid.v4()`), so session union-merge is **collision-free**
> (insert rows whose ID isn't already present). Schema is **v6** → this adds a guarded migration to
> **v7** for `ownerId`. `DatabaseExporter.importFromBytes` is the destructive path to replace.

- [x] Task 44.1: **Locally-generated owner ID.** On first run (and as a guarded schema-v6→v7 migration for existing installs), generate a stable `ownerId` (UUID v4) and store it on the profile. No login. Surface it in Settings (read-only, labeled — e.g. "Practice ID"), so devices belonging to the same person can be recognized. Existing single profile is the home (`profiles` table).
- [x] Task 44.2: **Stamp the export with `ownerId` + schema/app version.** Extend `DatabaseExporter.exportToBytes` JSON to carry `ownerId` (already carries schema + app version per the v1.2.x lesson). Backward-compatible read (older exports have no `ownerId` → treated as "unknown owner").
- [x] Task 44.3: **MERGE import (replace the destructive import).** New non-destructive path: **union breath-sessions (and journal) by `id`** — insert only rows whose UUID isn't already local; never delete existing local rows. Idempotent (re-importing the same file is a no-op). Keep the old full-replace as an explicit, clearly-labeled "Restore (overwrite)" option distinct from "Merge".
- [x] Task 44.4: **Owner-identity guard (the safety core).** On import, compare the file's `ownerId` to the local `ownerId`: **match → merge** silently; **mismatch → refuse the merge** with a clear dialog ("This backup belongs to a different Practice ID — merging is disabled to protect your data. Options: Cancel / Restore-overwrite as a new profile"). Legacy no-`ownerId` files → warn + require explicit confirm. This structurally prevents "sync with another person's data."
- [x] Task 44.5: **Aggregate correctness after merge.** Confirm streak, 7/30-day trend, hold-time average, and personal-best recompute correctly over the unioned session set (they read the local DB, so this should follow — add a test that merging two disjoint session sets yields the correct aggregate).
- [x] Task 44.6: **Bilingual (EN/TA)** for all new Settings copy (Practice ID label, Merge vs Restore buttons, the mismatch dialog).

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #236, merge commit `dd26218`). _(owner merged)_
- [x] **PR link** — [#236](https://github.com/vteial/saranidhi/pull/236) (local analyze & test green; CI green). Correctness-critical (schema migration + data-merge + identity guard) → Antigravity implemented with local green before PR; **Kiro Web reviewed the real diff and approved** (2 non-blocking notes: early pubspec bump; new-device "import-before-onboarding" identity-propagation guidance).
- [x] **Migration gate** — guarded v6→v7 (column-exists check, per the Sprint 36 lesson); existing profiles get an `ownerId` on load without data loss; tested on an existing-profile upgrade path (not just fresh install).
- [x] **Merge-safety tests** — union-by-id merge (disjoint sets → union; overlapping ids → idempotent no dup); owner-ID **mismatch refuses** merge; legacy no-ownerId file warns; aggregate (streak/trend/PB) correct post-merge.
- [x] **Regression gate** — normal single-device use unchanged; the old overwrite/restore path still available (relabeled), not silently removed.
- [x] **Docs updated** — User Guide (a short "Use Saranidhi on more than one device — export & merge" section — **this IS a real capability, so NOT `n/a`**) + calc/architecture note on the owner-id + merge model.
- [ ] **Smoke test** — real cross-device flow: export from Device B → merge-import on Device A → aggregate view shows both devices' sessions; mismatch file is refused; EN/TA. _(at `/release-start v1.12.0`)_
- [ ] **Valuation report** — Sprint 44 row (+20%) at `/sprint-update`.
- [x] **Tracker updated** — status ✅.
- [x] **User Guide** — real multi-device capability → refreshed (not `n/a`).

---

## Sprint 45: v1.12.1 fast-follow — Practice-Sync polish — ✅ 🚀 Shipped (PR #244, v1.12.1-web)

> **Dossier:** [`sprints/sprint-45-practice-sync-polish/`](sprints/sprint-45-practice-sync-polish/README.md) —
> spec authored (Kiro Web); Antigravity implemented with local green (analyze clean, 661 pass / 4
> known CloudKit baseline / 0 regressions, +12 tests); Kiro Web reviewed the real diff and approved
> PR #244. Merged to `main`; release pending (`/release-start v1.12.1`).
>
> **Scheduled via `/plan` (owner-confirmed).** The three Practice-Sync polish items deferred from
> Sprint 44 and logged in the backlog during the v1.12.0 owner smoke (PR #240). Shipped together as
> the patch release **v1.12.1-web**. Full sprint (not a fold-into-PR hotfix) because 45.1 changes
> onboarding navigation, which warrants a spec + review. No schema change (still schema v7,
> export v2). See the [Practice Sync epic](BACKLOG.md#-practice-sync--cross-device-aggregate).
>
> **Why these three:** the v1.12.0 owner cross-device smoke surfaced one structural gap and two
> cosmetic/quality-of-life issues that don't block the release but sharpen the Practice-Sync
> experience the owner uses daily across four devices.

- [x] Task 45.1: **Onboarding "Import from another device" entry point (🔴 structural).** A genuinely new device shows onboarding first, but Merge/Restore live in Settings — only reachable *after* onboarding completes — so the intended "import-before-onboarding to adopt the existing Practice ID" flow is **not directly reachable** in v1.12.0. Add a **subtle "Already using Saranidhi on another device? Import" link on the onboarding screen** (owner-chosen option (a) — least intrusive, matches the "adopt existing Practice ID" intent) that routes to the Merge/Restore file picker *before* onboarding completes, so the new device adopts the existing `ownerId` rather than minting a fresh one. Bilingual EN/TA copy. Regression: the normal onboarding happy-path (no import) is unchanged.
- [x] Task 45.2: **BUG-v1.12.0-01 — Practice ID not refreshed after Restore/Merge (🟢).** After a Restore/Merge the Settings profile card shows the *old* Practice ID until a manual page reload. Root cause (verified): `profile_card.dart` (l.59) uses its own `FutureBuilder` reading `appDatabaseProvider` directly; `_invalidateAllDataProviders()` in `data_export_import_widget.dart` invalidates dashboard/journal/ownerId/theme/locale but **not** the profile card's local future. Fix: have the profile card watch a `profileProvider` that IS in the invalidate list (add + invalidate one, or reuse an existing invalidated provider). Cosmetic — DB is already correct, self-heals on reload — but should refresh in place.
- [x] Task 45.3: **Practice ID prefix in export filename (🟢).** Name exports `saranidhi_backup_<first8-of-ownerId>_<timestamp>.json` (`data_export_import_widget.dart` l.196) so files are identifiable across devices and the owner avoids Restoring the wrong file. Forward-compatible: at Phase 1 the label becomes the account id / email. Filename-string change only — no logic/schema change. Guard the case where `ownerId` is null/empty (pre-onboarding) by falling back to the current unprefixed name.

**Delivery Checklist (Definition of Done):**
- [x] **Code merged** — on `main` (PR #244).
- [x] **PR link** — [#244](https://github.com/vteial/saranidhi/pull/244) (CI green: Analyze/Fast Tests/Build + Full Suite + Coverage). 45.1 touched onboarding navigation → Antigravity implemented with **local green** before PR; **Kiro Web reviewed the real diff** and approved (shared `MergeImportController` extraction — no duplicated guard/dialog logic).
- [x] **45.1 DoD** — a new device reaches import/adopt an existing Practice ID **without first completing onboarding**; adopts the existing `ownerId` (does not mint a new one); EN/TA copy present. Widget test asserts adopted-ownerId == source + `onboardingCompleteProvider` flips true.
- [x] **45.2 DoD** — after Restore/Merge, the Settings profile card shows the correct Practice ID **without a page reload** (`profileProvider` watched + invalidated). Widget test proves in-place refresh.
- [x] **45.3 DoD** — exported filename carries the first-8 of the owner id; null/empty/`<8`-char `ownerId` falls back / no `RangeError` (`buildBackupFilename`, 6 unit tests).
- [x] **Regression gate** — onboarding happy-path (no import) unchanged; existing Merge/Restore-in-Settings flows unchanged (Settings keeps its mismatch→restore fallback).
- [x] **Tests** — unit/widget suite green; new tests for the onboarding-import route + the filename builder + the profile-card refresh (+12 net; 661 pass / 4 known CloudKit baseline / 0 regressions).
- [x] **Smoke test** — `docs/testing/releases/v1.12.1/smoke-test.md` ✅ PASS (all 6: S1 import-before-onboarding adopts source Practice ID + bypasses onboarding, S2 in-place refresh, S3 filename prefix, S4/S5/S6 regression + owner-guard + EN/TA), owner-run on the PR #246 preview.
- [x] **Valuation report** — Sprint 45 row (~3.0h) added at `/sprint-update` (PR #247).
- [x] **Tracker updated** — status ✅.

---

## Sprint 46: Web E2E Smoke Automation (Playwright, `vteial/saranidhi-e2e`) — ✅ Complete (e2e PR #1)

> **Dossier:** [`sprints/sprint-46-e2e-automation/`](sprints/sprint-46-e2e-automation/README.md) —
> spec authored (Kiro Web); Antigravity built the harness **in the separate repo
> `vteial/saranidhi-e2e`** (scaffold + S1–S6 suite, 3× green run before PR); Kiro Web reviewed the
> real code and approved [e2e PR #1](https://github.com/vteial/saranidhi-e2e/pull/1) (merged). §0
> resolved (owner created the repo, private — fine, preview reached via the bypass secret).
> **Internal / QA-tooling sprint — no user-facing change, no `pubspec` bump, no prod release.** The
> deliverable is a test harness in a **separate repo** (`vteial/saranidhi-e2e`), not app code.
>
> **Scheduled via `/plan` (owner-confirmed).** Origin: the v1.12.1-web smoke run took ~1h48m active
> / ~2h total (see [Release Effort Reference](../testing/smoke-test-results.md#release-effort-reference--the-smoke-gate-is-mostly-fixed-cost-per-release)),
> and an Antigravity post-mortem diagnosed the bottleneck as **ad-hoc CDP scripting** (on-the-fly
> coordinate discovery, fixed `sleep()`s, a cookie-wipe SSO bounce, CanvasKit semantics toggling) —
> not the number of scenarios. A pre-scripted, deterministic Playwright harness that tests the
> **deployed preview URL** should collapse the *scripted-scenario* portion of the gate dramatically.
>
> **Confirmed decisions:** (1) **separate repo `vteial/saranidhi-e2e`** (Playwright/TS, own CI,
> tests deployed URLs — the long-standing E2E strategy; NOT in-repo `tool/qa/`); (2) **internal, no
> version bump**; (3) the two cheap stopgap fixes (selective state reset + event-driven waits) were
> **adopted immediately** in this same PR into `qa-verify-agent-prompt.md` — they do not wait for
> this sprint.

- [x] Task 46.1: **Scaffold `vteial/saranidhi-e2e`** — Playwright + TypeScript, its own CI (GitHub Actions), README, single-command entry (`PREVIEW_URL=… BYPASS_SECRET=… pnpm test`). Reads the Vercel bypass from env (`env.ts` fail-fast); secret never committed (`.gitignore` covers `.env`).
- [x] Task 46.2: **Context-level Vercel bypass** — `gotoWithBypass` routes preview-origin requests injecting `x-vercel-protection-bypass` + sets the bypass cookie; `resetAppState` clears `localStorage`/`sessionStorage`/IndexedDB but **never cookies** (the v1.12.1 bounce root cause avoided).
- [x] Task 46.3: **Event-driven waiting + Flutter-web semantics** — `flt-semantics-placeholder` activation, `waitForSemantic`/`waitForFunction` polling, leaf-most candidate selection, auto-scroll for off-viewport elements.
- [x] Task 46.4: **State seeding for regression scenarios** — `ensureSeeded` reaches the S2/S5 preconditions via the app's own import (documented method per spec §5).
- [x] Task 46.5: **Automate the current smoke matrix S1–S6** (+ Step 0 pre-flight) — asserts behavior + copy (adopted PID via clipboard, in-place refresh with no reload, filename regex, UUID-v4 shape, mismatch guard + Restore fallback, exact Tamil strings); 32 per-step screenshots via `captureStep`.
- [x] Task 46.6: **CI wiring** — `.github/workflows/e2e.yml` `workflow_dispatch`-only against a preview URL input, repo-secret injected, evidence artifacts uploaded, **off the Flutter PR path**.

**Delivery Checklist (Definition of Done):**
- [x] **Harness green** — Step 0 + S1–S6 pass deterministically against the deployed v1.12.1 preview, with per-step screenshot evidence.
- [x] **Measured runtime recorded** — **1m24s (84s)** across all 7 scenarios (per-scenario timings in [`test-summary.md`](sprints/sprint-46-e2e-automation/test-summary.md)) — the real number, not the aspirational ~2 min. _(Release Effort Reference baseline NOT yet rewritten — this is on-demand automation, the ~2h **human** gate still stands; revisit if/when automation formally replaces part of the manual gate.)_
- [x] **Scope honesty** — dev-workflow pointer + e2e README state the harness covers **scripted functional scenarios**; the **human visual / UX / Tamil-doctrinal eyeball still gates** each release.
- [x] **Flakiness risk addressed** — `retries: 1` capped, stable semantic locators. _(Kiro review flagged two non-blocking follow-ups: a few soft `waitForTimeout` settle-waits + hardcoded pixel fallbacks in `navigateToSettings`/`goBackFromSettings` — logged in backlog to tighten before this ever becomes a blocking gate.)_
- [x] **Docs** — `saranidhi-e2e` README + `dev-workflow.md` /release pointer added; backlog E2E rows flipped to ✅ (this PR).
- [x] **Tracker updated** — status ✅.

> **Vehicle:** spec → Antigravity implements in `vteial/saranidhi-e2e` with a green run before PR →
> Kiro Web reviews. Owner is sole merge authority. Note: this sprint's PRs land in the **e2e repo**,
> not `vteial/saranidhi` (this tracker just records the sprint + links out).

---

## Sprint 47: ★ Practice Sync — Phase 1: on-demand cross-device sync (PocketBase) — ✅ Complete (PR #260)

> **Dossier:** [`sprints/sprint-47-practice-sync-p1/`](sprints/sprint-47-practice-sync-p1/README.md) —
> spec authored (Kiro Web); Antigravity implemented in `vteial/saranidhi` with local green (against
> the Docker Compose PocketBase); Kiro Web reviewed the real diff and approved
> [PR #260](https://github.com/vteial/saranidhi/pull/260) (merged). Ships as **v1.13.0** (release
> pending). ⚠️ **Still to do before `/release-start v1.13.0`:** owner stands up the hosted
> PocketBase instance + collections per the runbook (`docs/deployment/pocketbase-hosting.md`;
> host-agnostic — owner's choice is **Fly.io**) — coding greened against local Compose; the hosted
> instance is the release-smoke gate.
>
> **Scheduled via `/plan` (owner-confirmed).** Phase 1 of the **Practice Sync** epic — the first
> real cross-device sync over a network, building on Phase 0's owner-identity + union-merge
> foundation (v1.12.0). Ships as **v1.13.0** (minor — real user-facing capability). See the
> [Practice Sync epic](BACKLOG.md#-practice-sync--cross-device-aggregate).
>
> **★ Boundary-reopening sprint.** This is the **first real network / account / off-device
> boundary change** since the app's deliberate local-first / zero-backend posture was set. It is a
> conscious, owner-confirmed reopening: offline-first still holds fully (sync is additive), but a
> **security-review REDO is a hard gate** (new network path + a PocketBase auth token at rest +
> third-party data egress).
>
> **Owner-confirmed decisions (this `/plan`):**
> - **Transport = PocketBase** (SQLite + auth + REST, self-hostable) — chosen deliberately as a
>   **lean, reusable infra pattern for future mini-projects**, over Supabase (owner knows it well —
>   80% of their work — but wants the leaner floor) and over **Google Drive / GCP (REJECTED** — the
>   OAuth/GCP dependency + hyperscaler gravity is exactly what the owner is moving away from).
> - **Hosting = Fly.io** (lean, owned, ~free, reusable) for the deployed instance; PocketBase Cloud
>   was considered and set aside (paid, less lean).
> - **Long-term intent (recorded, NOT this sprint):** a *minimal, owned, consent-based backend* is
>   the eventual direction — so the sync engine talks to a **`SyncTransport` interface**, making the
>   backend a swappable adapter (PocketBase now; minimal-backend later = one adapter, not a rewrite).
> - **Scope = sessions + journal**, with a **user choice: two checkboxes (sync sessions / sync
>   journal), both default ON** (note: journal drives the hold-time/streak aggregates, per Sprint 44).
> - **Opt-in toggle + manual "Sync now"** for v1.13.0; **auto-on-open is OUT (fast-follow)**.
> - **Local dev infra:** a **Docker Compose for PocketBase only** (in `saranidhi` under `tool/dev/`);
>   Flutter stays native and points at `localhost:8090` locally / the Fly URL deployed via config.

- [ ] Task 47.0 (**§0 gated prerequisite — owner**): stand up the deployed PocketBase on **Fly.io** + collections per the runbook. **STILL OPEN** — owner deferred; coding greened against local Compose. Required before `/release-start v1.13.0` (the release-smoke gate), NOT before merge.
- [x] Task 47.1: **`SyncTransport` interface + `PocketBaseSyncTransport`** — web-safe (`package:http` + `pocketbase`, no `dart:io`), injectable client for tests, upsert-by-uuid, pull filtered by `ownerId`; CloudKit untouched. Auth via the `users` collection (email/passphrase). _(Note: token held in-memory `AuthStore` — no token at rest; user re-signs-in per session.)_
- [x] Task 47.2: **On-demand sync engine** (`PracticeSyncEngine`) — pull → union-merge → push; keyed by `id ?? uuid`; **idempotent both ways**; **never deletes**; **owner-guard on pull refuses foreign rows with 0 DB mutations**; whole run in `try/catch` → `SyncOutcome.error` (never throws).
- [x] Task 47.3: **Sync-scope selection** — two checkboxes (sessions / journal), **both default ON**, with the journal-drives-aggregates note.
- [x] Task 47.4: **Opt-in gate + manual trigger** — master Sync toggle (**default OFF**; `syncNow()` no-ops when off = zero network), **"Sync now"**, quiet last-synced status, non-blocking error. Auto-on-open out of scope.
- [x] Task 47.5: **Offline-first regression** — toggle-off = zero network; error = quiet status, no data loss. Test-pinned.
- [x] Task 47.6: **Local dev infra** — `tool/dev/docker-compose.yml` (PocketBase only, :8090, healthcheck) + `pb_migrations/` seed matching §0 (uuid unique index, ownerId index, `deleteRule: null`) + README; `pb_data/` gitignored. Flutter native via `--dart-define POCKETBASE_URL`.
- [x] Task 47.7: **Bilingual (EN/TA)** for all new Settings copy.

**Delivery Checklist (Definition of Done):**
- [ ] **§0 satisfied** — Fly instance live per the runbook. **STILL OPEN** (owner deferred) — the one remaining gate before `/release-start v1.13.0`; local Compose covered the green.
- [x] **Code merged** — on `main` ([PR #260](https://github.com/vteial/saranidhi/pull/260); CI green: Analyze/Fast + **Full Suite + Coverage** + Integration). Antigravity implemented with local green (against Compose); **Kiro Web reviewed the real diff and approved**.
- [x] **SECURITY-REVIEW REDO** — `security-review.md` re-run + re-stamped v1.13.0 (network path, in-memory token, opt-in consent, owner-scoped server rules + client guard, append-only, data-egress ⚠️ acknowledged).
- [x] **Sync correctness** — union by `id ?? uuid`; idempotent (0-dup on re-sync, tested); never deletes; owner-guard refuses foreign records (tested).
- [x] **Opt-in + offline-first** — toggle OFF ⇒ zero network; error ⇒ quiet status; regression-pinned.
- [x] **Checkboxes** — sessions/journal independent, both default ON.
- [ ] **E2E** — sync scenario in `saranidhi-e2e` deferred to a follow-up (needs a test PocketBase reachable from CI); manual smoke scenario to be added at `/release-start v1.13.0`.
- [x] **Docs** — architecture + user-guide + CHANGELOG updated; PocketBase-as-lean-infra recorded; runbook at `docs/deployment/pocketbase-hosting.md` (host-agnostic — Fly.io / Railway).
- [ ] **Valuation / tracker** — tracker ✅ (this PR); valuation row at `/sprint-update`.

> **Rule-form reconciliation (review note ①, owner-accepted):** PR #261 had pinned the `user`-relation
> rule form; the shipped migration + security-review use the **`ownerId = @request.auth.id`
> string-match** (createRule binds `ownerId` to the auth id, adequate for the 1–6-user trust model).
> Owner accepted the string-match; the spec §0 + runbook are updated to match the shipped code (this PR).

> **Out of scope (named, to hold the boundary):** auto-on-open sync (fast-follow), device
> registry / trusted-device UX (management layer, not correctness), profile/preferences sync
> (session + journal only), real-time sync, native CloudKit (Apple-only, deferred to the App Store
> track). Sprint 48 = the native **"Now" Surface** (owner-chosen as the next sprint).

---

## Quality Gate: Golden-Fixture Correctness Gate (`TSK-golden-01`) — ✅ Done (PR #280, merged 2026-10-03)

> Path: `.kiro/specs/golden-fixture-gate/` · Spec ID: `golden-fixture-gate` · Backlog: `TSK-golden-01`
> Frozen correctness gate over the astro-engines (`lib/features/astro_engine/domain/`).

- [x] T0 — Preflight (P1–P5 on `sprint/golden-fixture-gate`; baseline clean)
- [x] T1 — Author fixture (`test/golden/astro_golden.json`, 37 cases; `test/golden/README.md`)
- [x] T2 — Reconcile test (`test/golden/golden_fixture_test.dart`, fail-closed)
- [x] T3 — Regen tool (`tool/regen_golden.dart`, controlled manual run)
- [x] T4 — CI + validate-local wiring (`.github/workflows/ci.yml` Tier-1 + `validate-local.sh`)
- [x] TG — Governance lockstep (`CHANGELOG.md` + `SPRINT_TRACKER.md`)
- [x] TQ — Quality gates verification (`just validate-local` green)
- [x] TP — PR + Human Verification Plan

**Delivery Checklist (Definition of Done):**
- [x] **Frozen fixture** — 37 cases across moonLongitude, nakshatra, swara, hora, tattva, oracle (N >= 20).
- [x] **Reconcile test** — fail-closed, pure & deterministic, tolerance on floats, exact on discrete.
- [x] **Controlled regen** — `flutter test tool/regen_golden.dart`, manual only, never in CI.
- [x] **CI gate** — Tier-1 CI includes `test/golden/`, blocking check.
- [x] **Local green** — `just validate-local` green before PR.

---

## Quality Gate: Golden-Fixture Gate Hardening (`TSK-golden-02`) — ✅ Done (PR #290, merged 2026-10-22)

> Path: `.kiro/specs/golden-fixture-gate-v2/` · Spec ID: `golden-fixture-gate-v2` · Backlog: `TSK-golden-02`
> Hardens `TSK-golden-01` from a self-referential snapshot into a **correctness proof**:
> independent ground-truth cases (external/corpus literals) + coverage for the unpinned
> engine branches. Test/fixture/tooling-only — **no `lib/` engine change**.

- [x] T0 — Preflight + engine-source read (OQ-1/2/3 resolved)
- [x] T1 — Independent-truth fixture (`test/golden/astro_independent.json`, 7 cases, mandatory `groundTruth`)
- [x] T2 — Reconcile test extended (`independent-truth` group, loaded separately, fail-closed)
- [x] T3 — Regen-guard (`tool/regen_golden.dart` never touches the independent fixture; header states why)
- [x] T4 — Coverage cases appended to `astro_golden.json` (R2.1–R2.7)
- [x] T5 — CI + `validate-local` confirmed (runs `test/golden/` directory — no re-wire)
- [x] TG — Governance lockstep (`CHANGELOG.md` + `SPRINT_TRACKER.md`)
- [x] TQ — Quality gates verification (`just validate-local` green; 37 v1 cases unchanged)
- [x] TP — PR + Human Verification Plan (PR #290 opened; owner merged 2026-10-22)

**Delivery Checklist (Definition of Done):**
- [x] **Independent-truth set (R1)** — Meeus Example 47.a Moon longitude (tol `1e-5`) + 6 nakshatra→bird rows from the CONF-PP-001 5-6-5-5-6 table (every bird; peacock ×2), each `groundTruth`-cited; a failure is a revealed bug, not a drift.
- [x] **Regen-guard (R1.4)** — `tool/regen_golden.dart` never reads/writes `astro_independent.json` (verified byte-identical after a run).
- [x] **Branch coverage (R2)** — night-yama tattva, tattva yama2–5, Sushumna aligned/not, Emakandam lockout, 7 hora day-lords + day→night boundary, longitude→nakshatra→bird end-to-end, pre-dawn + late-day swara.
- [x] **No regression (RQ.3)** — the 37 v1 cases are byte-identical; `lib/` + `test/features/astro_engine/` untouched.
- [x] **Local green** — `just validate-local` green (analyze clean, tests green except the 4 known CloudKit macOS failures, coverage 42.4%, web build compiles).

---

## Feature: Practice Sync — Auto-on-Open Fast-Follow (`practice-sync-auto-on-open`) — ✅ Done (PR #294, merged 2026-10-22)

> Path: `.kiro/specs/practice-sync-auto-on-open/` · Spec ID: `practice-sync-auto-on-open` · Backlog: Phase-1 fast-follow
> Promotes the manual Sync-now flow (PocketBase, v1.13.0) to an automatic pull-merge-push cycle
> on app open and resume from background. Consent-gated on existing opt-in (`enabled == true`)
> and active session (`isAuthenticated == true`) with zero network traffic when disabled.
> Debounced (per-session once on cold open + 5-min resume interval) with in-flight guard and
> silent, non-blocking error containment preserving offline-first startup. Core sync engine,
> PocketBase transport, owner-ID union-merge, and iCloud path remain completely unchanged.

- [x] T0 — Preflight + seam read (P1–P6; OQ-1/2/3 resolved in REPORT)
- [x] T1 — The trigger (`PracticeSyncAutoTrigger` wrapper widget mounted in `main.dart` builder)
- [x] T2 — The gate (`_shouldAutoSync`: enabled && isAuthenticated && !isSyncing; zero traffic when off)
- [x] T3 — Debounce (`_firedThisSession` per-session once + `kAutoSyncMinInterval = Duration(minutes: 5)`)
- [x] T4 — Silent / non-blocking (fire-and-forget `syncNow()`; no error dialogs; offline startup unaffected)
- [x] T5 — Tests (`test/features/cloud_backup/practice_sync_auto_trigger_test.dart`, 16 unit/widget tests)
- [x] TS — Security re-review (RS.1 — re-run Phase-1 checklist, recorded in REPORT)
- [x] TL — l10n (RT.1 — N/A, headless trigger widget, no new user-facing strings)
- [x] TG — Governance lockstep (`CHANGELOG.md` + `SPRINT_TRACKER.md`)
- [x] TQ — Quality gates verification (`just validate-local` green; coverage 42.9% >= 19%)
- [x] TP — PR + Human Verification Plan (V1–V5 + VS + VQ emitted; waiting for owner review)

**Delivery Checklist (Definition of Done):**
- [x] **Auto-sync fires on app open (R1)** — opt-in ON + signed in triggers sync without user tap.
- [x] **Zero traffic when OFF (R1.2, R4.2)** — asserted by unit tests; no transport calls when disabled or unauthenticated.
- [x] **Debounced (R2)** — per-session once on cold open + 5-min resume interval; no sync storm.
- [x] **Silent failure (R3)** — offline startup intact, no blocking dialogs/spinners, passive error recording in state.
- [x] **Core unchanged (R4)** — engine, PocketBase transport, owner-ID union-merge, and iCloud path untouched.
- [x] **Security re-review (RS.1)** — Phase-1 checklist verified and recorded in REPORT.
- [x] **RT & RC (standing)** — RT: N/A noted; RC: N/A infrastructure noted.
- [x] **Local green (RQ)** — `just validate-local` green (analyze clean, tests green except 4 CloudKit macOS baseline, coverage 42.9%, web build compiles).

---

## Feature: Saranidhi Diagnostic Dump (`diagnostic-dump`) — 👀 In Review

> Path: `.kiro/specs/diagnostic-dump/` · Spec ID: `diagnostic-dump` · Backlog: Accuracy & Validation epic
> Read-only CLI tool (`tool/dump_diagnostic.dart`) for the Accuracy & Validation epic to generate 7-day
> reports (70 yamas across daytime Y1–Y5 and nighttime Y6–Y10 via `calculateNight`) containing
> sunrise, sunset, lunar phase, nakshatra, ruling bird, and subject-bird state in deterministic JSON
> or Markdown table format. Unblocks owner data collection for three-way accuracy calibration against
> Align27 and Tamil Panchangam without modifying any engine code.

- [x] T0 — Preflight + seam read (OQ-1/2/3 resolved; pure Dart readers, zero `lib/` changes)
- [x] T1 — Script skeleton (`tool/dump_diagnostic.dart`, hand-rolled parser, `--help`, validation)
- [x] T2 — Day path (Y1–Y5 ruling bird + subject-bird state via `PakshiDayResult`, sunrise/sunset, weekday, lunar phase, nakshatra)
- [x] T3 — Night path (Y6–Y10 via `calculateNight` → `NightYamaResult` + night state table)
- [x] T4 — Serializers (`--format json` deterministic sorted keys, `--format md` GitHub table, `--out` support)
- [x] T5 — Tests (`test/tool/dump_diagnostic_test.dart`, 6 tests: 70-record shape, determinism, markdown table, all birds)
- [x] TV — Self-verify (`REPORT.md` emitted with full 7-day sample; golden suite 66 tests green; `lib/` diff empty)
- [x] TR — RT (Tamil) standing: N/A recorded (developer CLI, no user-facing UI strings)
- [x] TC — RC (CONF) standing: recorded (subject-bird default Owl traces to CONF-PP-001/002)
- [x] TG — Governance lockstep (`CHANGELOG.md` + `SPRINT_TRACKER.md`)
- [x] TQ — Quality gates (`just validate-local` green: analyze clean, tests green except 4 CloudKit macOS baseline, coverage 42.9%, web build compiles)
- [ ] TP — PR + Human Verification Plan (Executor opens; owner merges)

**Delivery Checklist (Definition of Done):**
- [x] **Full 7-day output (R1)** — emits 70 records covering Y1–Y10 with ruling bird and subject-bird state, sunrise, sunset, weekday, lunar phase, nakshatra.
- [x] **Subject bird default (R1.4)** — defaults to Owl (CONF-PP-001/002); invalid bird exits non-zero with valid list.
- [x] **Matrix-ready output (R2)** — `--format json` and `--format md` supported; deterministic byte-identical JSON pinned by tests.
- [x] **Read-only & self-contained (R3)** — zero writes under `lib/`, zero network calls, offline pure Dart, `--help` works.
- [x] **No regression (R4)** — `git diff main...HEAD -- lib/ test/golden/` empty; golden suite green (66 tests).
- [x] **RT & RC standing** — RT: N/A developer CLI; RC: CONF-PP-001/002 provenance noted.
- [x] **Local green (RQ)** — `just validate-local` green before PR.

---

## Feature: Pakshi Scoring Corpus-Alignment (`pakshi-scoring-corpus-alignment`) — 👀 In Review

> Path: `.kiro/specs/pakshi-scoring-corpus-alignment/` · Spec ID: `pakshi-scoring-corpus-alignment` · Class: Correctness-critical
> Aligns `IntegratedArudamEngine.getBaseBirdScore` with the primary Tamil source *"பஞ்ச பட்சி ஆருடம்"* (Thirumathi Kottumozhi Sathya, p. 12, CONF-PP-007)
> by encoding failure/downtime semantics: Ruling=100 (100% success), Eating=80 (80% success), Walking=50 (neutral midpoint, 40% mixed/dragging),
> Sleeping=20 (adverse, 80% failure), and Dying=5 (severe adverse, 90% failure). Implements pure, data-driven `PakshiAdhikara` helper exposing
> Adhikara (ruling authority, 1.15 boost) and Padu-Pakshi (complete downtime, 0.5 reduction) tables across both lunar fortnights (pp. 14, 17, 18, 22).
> Per-yama sequence tables (`PakshiCalculator._*Group*`) remain byte-unchanged (CONF-PP-007 sequence invariant).

- [x] T0 — Seam read + source re-transcribe (verified pp. 12, 17, 18, 22 from PDF image renders; confirmed design.md grids)
- [x] T1 — Pin the sequence regression FIRST (R3) (`test/features/astro_engine/pakshi_sequence_regression_test.dart` green, SHA256 digest pinned)
- [x] T2 — Rescale base scores (R1) (`getBaseBirdScore`: ruling 100, eating 80, walking 50, sleeping 20, dying 5; doc comment citing CONF-PP-007 / Kottumozhi p12)
- [x] T3 — Golden before/after (R4) (`test/features/astro_engine/oracle_scoring_golden_test.dart` green, floor-locks unchanged)
- [x] T4 — `PakshiAdhikara` helper (R2) (`lib/features/astro_engine/domain/pakshi_adhikara.dart` + `test/features/astro_engine/pakshi_adhikara_test.dart`, 14 tests green)
- [x] T5 — Wiring per OQ-2 (R2.3/D3) (`OracleCompositeEngine.evaluate` accepts optional `bird` and applies Adhikara/Padu modifier)
- [x] TV — Validate (`just validate-local` green except the 4 known CloudKit macOS baseline failures; coverage >= 19%)
- [x] TR — Regression statement (per-yama sequence UNCHANGED, Ruling/Eating classification preserved)
- [x] TC — Provenance (cites CONF-PP-007 + Kottumozhi Sathya pp. 12, 14, 17, 18, 22)
- [x] TL — Tamil (RT: N/A recorded; no new user-facing UI strings surfaced)
- [x] TG — Lockstep (`CHANGELOG.md` + `SPRINT_TRACKER.md`)
- [x] TP — PR + Human Verification Plan (PR #304 merged)

**Delivery Checklist (Definition of Done):**
- [x] **Base state scores reflect corpus semantics (R1)** — 100 / 80 / 50 / 20 / 5 mapped with citation.
- [x] **Adhikara & Padu-Pakshi helper (R2)** — data-driven pure helper `PakshiAdhikara` covering all 5 birds across both pakshas.
- [x] **Per-yama sequence untouched (R3)** — `PakshiCalculator._*Group*` byte-unchanged; 28-instance regression test green.
- [x] **Scoring shift characterized (R4)** — before/after golden tests explicit; floor-locks invariant.
- [x] **RT & RC standing** — RT: N/A; RC: CONF-PP-007 Kottumozhi Sathya cited throughout.
- [x] **Local green (RQ)** — `just validate-local` green before PR.

---

## Feature: Adhikara / Padu-Pakshi Activation (`adhikara-padu-activation`) — 👀 In Review

> Path: `.kiro/specs/adhikara-padu-activation/` · Spec ID: `adhikara-padu-activation` · Class: Correctness-critical
> Activates the corpus-confirmed Adhikara ruling authority (×1.15 boost) and Padu-Pakshi downtime (×0.5 penalty)
> modifiers (Kottumozhi Sathya pp. 14, 17, 18, 22 under CONF-PP-007) across the Prasanam (`prasanam_screen.dart`)
> and Home ambient card (`arudam_now_card.dart`) surfaces. Pure extraction helper `PakshiAdhikara.multiplierFor`
> guarantees both surfaces evaluate identically. Null-bird un-onboarded profiles are 100% byte-identical no-ops.
> Rahu Kaal and Emakandam inauspicious floor-locks (score=10, sunya) strictly override the boost.

- [x] T0 — Seam re-read (verified `OracleCompositeEngine.evaluate`, `IntegratedArudamEngine.evaluate`, `prasanam_screen.dart`, `arudam_now_card.dart`)
- [x] T1 — Pin safety invariants FIRST (`adhikara_padu_activation_test.dart`: null-bird no-op, floor-lock over boost, sequence firewall green)
- [x] T2 — Extract shared derivation helper (`PakshiAdhikara.multiplierFor` added, unit-tested, wired into `oracle_engine.dart`)
- [x] T3 — Activate Prasanam (R1) (`prasanam_screen.dart` passes `bird: effectiveBirthBird ?? birthBird`)
- [x] T4 — Activate Home "now" card (R2) (`arudam_now_card.dart` derives `adhikaraMultiplier` and passes to `IntegratedArudamEngine.evaluate`; two-surface agreement pinned)
- [x] T5 — Characterize score shift (R5) (`adhikara_padu_activation_test.dart`: Adhikara 60→69, Padu 60→30, normal 60→60, floor-lock locked at 10)
- [x] TV — Validate (`just validate-local` green except known 4 CloudKit failures; coverage >= 19%)
- [x] TR — Regression statement (null-bird, normal days, floor-lock byte-identical to pre-activation)
- [x] TC — Provenance (cites CONF-PP-007 + Kottumozhi Sathya pp. 14, 17, 18, 22; Owl-basis caveat carried)
- [x] TT — Tamil (RT: N/A; no new user-facing UI strings surfaced; existing verdict bands preserved)
- [x] TG — Lockstep (`CHANGELOG.md` + `SPRINT_TRACKER.md`)
- [x] TP — Open PR + emit Human Verification Plan, then STOP (PR #306 open; /verification-done verified by Human owner)

**Delivery Checklist (Definition of Done):**
- [x] **Prasanam activated (R1)** — passes `effectiveBirthBird ?? birthBird`; null-bird preserved.
- [x] **Home card activated & synchronized (R2)** — shared `multiplierFor` ensures surfaces agree 100%.
- [x] **Floor-lock absolute (R3)** — Rahu/Emakandam floor-lock returns 10 / sunya before modifier applied.
- [x] **Sequence untouched (R4)** — `pakshi_calculator.dart` byte-unchanged; 28-instance SHA-256 test passes.
- [x] **Score shift characterized (R5)** — test suite explicitly asserts 1.15, 0.5, 1.0, and floor-lock.
- [x] **RT & RC standing** — RT: N/A; RC: CONF-PP-007 Kottumozhi Sathya cited throughout.
- [x] **Local green (RQ)** — `just validate-local` green before PR.

---

## Future Sprints

Sprints **42** (★ Swara Clock Engine, v1.11.0) and **43** (Localization Defect Fixes, v1.11.1)
are scheduled above. Remaining future/candidate sprints — **Accuracy Calibration** (the 7-day
3-way comparison; unblocked by Sprint 42, now gated only on owner data collection), the native
**"Now" Surface**, v2.0 Polish, E2E Automation, App Store Prep — live in the
**[Sprint Backlog](BACKLOG.md)** with full task lists. They graduate into this tracker (with a Delivery Checklist) when scheduled via `/plan`.

> **Note on numbering:** Sprint 37 was reassigned from "Chronobiology" to
> "Birth-Bird Engine Correction" — the CONF-PP audit surfaced a live calculation
> bug that takes priority over feature work. Chronobiology shifts later.

---

[← Back to Root](../../README.md)

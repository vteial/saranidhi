# Saranidhi — Technical Design

> Reflects the codebase as of **v1.13.0-web plus `main` through #324** (refreshed 2026-12-22; previously v1.6.0; Adhikara/Padu and the scoring alignment are unreleased until v2.0.0).
> Kept in sync during `/sprint-update`. If this file disagrees with the code, the code wins:
> open a docs fix. Detailed algorithms live in `docs/reference/architecture.md`.

## Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│  PRESENTATION LAYER                                  │
│  Flutter Widgets + GoRouter (StatefulShellRoute)     │
│  4 tabs: Home | Journal | Oracle (Prasanam) | Analytics │
│  Settings + Onboarding as top-level routes           │
│  Settings via gear icon (AppBar action)              │
├─────────────────────────────────────────────────────┤
│  STATE MANAGEMENT                                    │
│  Riverpod 3 (NotifierProvider, FutureProvider)       │
├─────────────────────────────────────────────────────┤
│  DOMAIN LAYER (Pure Dart — zero framework deps)      │
│  Astro Engine: Sunrise, Yama, Rahu, Emakandam,      │
│  Kuligai, Hora, Pakshi(+Attributes, Adhikara/Padu), │
│  Tattva, LunarPhase, Moon longitude (Meeus), Lahiri, │
│  Nakshatra, NostrilPattern, Tara, SwaraClock         │
│  Action Windows: ActionWindowsEngine, Segments       │
│  Prasanam: OracleCompositeEngine over the shared     │
│  IntegratedArudamEngine (5 bands)                    │
│  Somatic: guided nostril-shift protocols             │
│  Chronobiology: nostril stagnancy + thermal advice   │
│  Practice Sync: PracticeSyncEngine over SyncTransport│
│  Analytics: Streak, Trend, Weekly, Monthly, HoldTime │
│  Wisdom: RulesEngine, FallbackHandler, Libraries     │
├─────────────────────────────────────────────────────┤
│  DATA LAYER                                          │
│  Drift (SQLite/WebAssembly) — 6 tables, schemaVersion 7 │
│  (Profiles, SaraKalaiJournal, BreathSessions,       │
│   PrasanamHistory, SomaticInterventionLogs,          │
│   BirdLibrary) + migration_helpers                   │
│  SharedPreferences — settings, cache, sync state     │
│  CloudKit (MethodChannel) — iCloud sync              │
│  PocketBase (HTTP, opt-in) — Practice Sync transport │
├─────────────────────────────────────────────────────┤
│  PLATFORM LAYER                                      │
│  iOS: CloudKitPlugin.swift + entitlements            │
│  macOS: CloudKitPluginMacOS.swift + entitlements     │
│  Android: standard Flutter setup                     │
│  Web: Drift WASM + drift_worker.js (no COOP/COEP)   │
└─────────────────────────────────────────────────────┘
```

## Key Design Decisions

| Decision | Rationale |
|----------|-----------|
| Local-first, zero-backend | Privacy guarantee — no user data on developer servers |
| Pure Dart domain layer | All Vedic calculations offline, testable, no platform deps |
| Drift (SQLite) over Hive/Isar | SQL power, WebAssembly support, typed queries, migrations |
| Riverpod over Bloc | Less boilerplate, better async handling, code generation |
| GoRouter StatefulShellRoute | Persistent tab state, deep linking ready |
| MethodChannel for CloudKit | No dependency on unmaintained third-party packages |
| Feature-first folder structure | Each feature is self-contained (domain/data/presentation/providers) |
| Two-column responsive (>=600px) | Desktop/iPad readability without separate layouts |

## Data Schema (Drift/SQLite) — 6 tables, `schemaVersion = 7`

### profiles
User profile, birth star, location, preferences (1 row per user).

### sara_kalai_journal
Breath journal entries — timestamp, expected/actual flow, alignment, nostril, durations, active yama/bird/state/element, `isPinned`.

### breath_sessions
Detailed breath session recordings (cycles, inhale/hold/exhale lengths).

### prasanam_history (v2.0 — Layer 3)
Oracle query snapshots — category, query text, score/band, EN+TA guidance, floor-lock flag, diagnostic snapshot (swara, birdState, actionWindow) + optional post-event outcome notes/timestamp.

### somatic_intervention_logs (Sprint 35)
Guided nostril-shift session logs — `protocolType` (postureShift / axillaryPressure), `targetFlow`, `initialFlow`, `resolvedFlow` (post-verification, nullable), `isSuccess`, `durationSeconds`.

### bird_library
Panja Pakshi bird reference data (nakshatra groups).

### Schema history (from `app_database.dart`)
| Version | Change |
|---------|--------|
| 4 | `prasanam_history` table (Sprint 32) |
| 5 | `somatic_intervention_logs` table (Sprint 35) |
| 6 | `was_forced_shift` column on `sara_kalai_journal` (Sprint 38) |
| 7 | `owner_id` column on `profiles` plus a UUID backfill: the Practice ID used by Practice Sync (Sprint 44) |

### Migrations
`database/migration_helpers.dart` provides tested column-existence utilities. Never `ALTER TABLE`/`addColumn` without checking existence first (Sprint 36 — replaces the ad-hoc `sqlite_master` / try-catch pattern that caused historical failures).

## Sync Architecture

- **Strategy:** Record-level sync via CloudKit (not file-based backup)
- **Trigger:** On app open + on resume + on pull-to-refresh + after each write
- **Conflict resolution:** Primary device wins (configurable per device)
- **Container:** `iCloud.com.vteial.saranidhi` (private database)

### Practice Sync (cross-device, opt-in, default OFF)

- **Engine:** `cloud_backup/domain/practice_sync_engine.dart` runs pull, union-merge, push. It
  scopes by Practice ID (`ownerId`), refuses foreign rows on pull (client-side owner guard),
  merges by UUID append-only (never deletes) and pushes idempotently. Failures are contained so
  offline-first startup is unchanged.
- **Transport:** abstract `SyncTransport`; the implementation is `PocketBaseSyncTransport`
  (`pocketbase` package) talking to the user's own PocketBase (Fly.io or local Docker Compose,
  see `docs/deployment/pocketbase-hosting.md`).
- **Triggers:** on-demand "Sync now", plus automatic on app open and resume
  (`practice_sync_auto_trigger.dart`), only when the opt-in and sign-in gates pass.
- **Boundary:** this is the only feature that crosses the network boundary. See
  `docs/reference/security-review.md`.

## Notification Architecture

- **Package:** flutter_local_notifications (zonedSchedule)
- **Types:** Yama transitions (bird state), Rahu Kaal start/end, Morning summary
- **Content:** Personalized with birth bird name + state-specific guidance
- **Platform:** iOS, macOS, Android (web: no-op)

## Localization

- **Languages:** English (en), Tamil (ta)
- **Method:** ARB files → `flutter gen-l10n` (non-synthetic, committed to `lib/l10n/generated/`)
- **Wisdom:** Separate Tamil proverb library (52+ entries), locale-aware selection



## v1.3.0 — Layer 2: Action Windows Architecture

### ActionWindowEngine

Computes a full 24h schedule of action windows from the diagnostic data:

```
Input: sunrise, sunset, nextSunrise, weekday, lunarPhase, birthBird, rahuKaal
Output: ActionWindowSchedule (list of timed windows with type + blocked status)
```

**Rules:**
1. For each yama (day + night), derive `ActionWindow` from birth bird's state via `ActionWindow.fromBirdState()`
2. If a window's time range overlaps Rahu Kaal → mark as "Blocked" (10% floor lockout)
3. Merge adjacent windows of same type for cleaner timeline display

### UI: Progressive Disclosure

1. **24h Action Bar** — thin color-coded timeline at top (always visible)
2. **Current Mode Focus Card** — lifestyle text, not technical (largest card on Today)
3. **Expansion Sheet** — tap Focus Card → reveals raw Pakshi + Hora + Tattva

## Layer 3: Prasanam Oracle and Integrated Aruḍam

> The original three-vector formula (V1 0.35, V2 0.40, V3 0.25) and five tiers described here
> before v1.13.0 were superseded in Sprint 38. Current behaviour is below. Check the code for
> weights.

- `OracleCompositeEngine.evaluate(...)` (`astro_engine/domain/oracle_engine.dart`) keeps the
  caller signature and the day-only `DaylightSegmentResolver` behaviour, and delegates composite
  scoring to the shared `IntegratedArudamEngine`.
- **Bands** (`OracleBand`, score 0 to 100): `siddha` 90 to 100, `vardhana` 70 to 89, `mandha` 50 to 69,
  `stambhana` 30 to 49, `sunya` 0 to 29.
- **Doctrinal reasons carry provenance:** bird state (CONF-PP-004), hora x swara affinity
  (CONF-014), tarabala (CONF-PP-001/002), category harmony (CONF-015).
- **Bird-state base scores** follow the primary Tamil source (Kottumozhi Sathya p.12):
  Ruling 100, Eating 80, Walking 50, Sleeping 20, Dying 5 (`pakshi-scoring-corpus-alignment`, #304).
- **Adhikara / Padu day-block modifiers:** `PakshiAdhikara` multiplies by 1.15 for Adhikara and
  0.5 for Padu when a bird is supplied (`adhikara-padu-activation`, #306). A null bird is a no-op.
  The floor lockout on Rahu Kaal plus a Dying bird still caps the result.
- **Firewall (CONF-PP-007):** the per-yama bird-state sequence tables stay byte-unchanged until
  the lineage is ruled. Do not edit them without an owner ruling.
- **History:** Prasanam queries save to `prasanam_history` on the user's request only.

## Swara Clock (Weekday Udhaya)

`astro_engine/domain/swara_clock.dart` gives the expected swara (nostril) on the 1-hour,
24-cycle clock, seeded at astronomical sunrise by the Weekday Udhaya rule (CONF-013, CONF-001,
CONF-014).

## Chronobiology

`chronobiology/domain/chronobiology_analytics.dart` detects nostril stagnancy over a rolling
window with severity levels. `somatic_advice.dart` maps the active tattva and stuck channel to
thermal advice. Both are pure Dart.

## Correctness gate: golden fixtures

`test/golden/` holds a frozen 37-case fixture (`astro_golden.json`) reconciled fail-closed by
`golden_fixture_test.dart`, and independent ground-truth literals (`astro_independent.json`).
`tool/regen_golden.dart` regenerates the fixture; the independent literals are never
engine-regenerated. See `.kiro/specs/golden-fixture-gate/` and `golden-fixture-gate-v2/`.

## Sprint 35 — Somatic Interventions Architecture

When the diagnostic layer flags the user's breath channel (nostril dominance) as **unaligned** with the expected cosmic pattern, the app offers a guided, time-bound **intervention** to actively shift the flow — moving beyond passive observation to active correction.

### Engine / Flow

```
Detect unaligned flow → offer intervention → user selects protocol
  → SomaticTimerRoom (guided, time-bound) → post-session GuidedNostrilTest
  → log resolvedFlow + isSuccess to SomaticInterventionLogs
```

### Protocols

| Protocol (`protocolType`) | Technique |
|---------------------------|-----------|
| `postureShift` | Lie/lean on the side opposite the desired nostril (cross-lateral pressure) |
| `axillaryPressure` | Apply pressure under the armpit opposite the desired nostril |

Supporting UI: `SomaticTimerRoom` (guided countdown), `CrossLateralInstructionCard`, `InterventionSelectorSheet`, `SamaVrittiPacer` (equal-ratio breath pacer). Each session records target vs. initial vs. resolved flow and whether the shift succeeded, feeding future analytics on intervention efficacy.

> Note: Somatic interventions are an **active** complement to the passive diagnostic layer. The birth bird and daily rhythm are never altered — only the user's current nostril flow is coached toward alignment.

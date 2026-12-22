/// PocketBase v0.40 JSVM migration for Practice Sync (TSK-pbupgrade-01).
///
/// Replaces the three v0.22 migrations (`1710000000`, `1710000001`, `1710000002`).
/// Uses the v0.23+/v0.40 API (`app.findCollectionByNameOrId`, `fields`, `app.save`).
///
/// Idempotent by design:
/// - On a FRESH instance, creates `sessions` and `journal` with the exact Practice Sync
///   schema (only identity fields `uuid`/`ownerId` required with min 1, max 100; all data
///   fields optional so zero values `false`, `0`, `""` are accepted; per-owner unique
///   index on `(ownerId, uuid)`).
/// - On an UPGRADED Fly database where `sessions` and `journal` already exist, finds each
///   collection and skips it without dropping, renaming, or recreating anything.
///
/// WARNING (down migration): NEVER run `migrate down` on Fly or any database holding user
/// data. The down handler is intended only for tearing down a fresh local instance and
/// refuses to delete a collection that contains any records.
migrate((app) => {
  const ensureCollection = (name, fields, indexes) => {
    try {
      app.findCollectionByNameOrId(name);
      return; // Already exists (e.g. upgraded Fly database): leave untouched.
    } catch (_) {
      // Missing: create on fresh instance.
    }

    const rule = '@request.auth.id != "" && ownerId = @request.auth.id';
    const collection = new Collection({
      type: "base",
      name: name,
      listRule: rule,
      viewRule: rule,
      createRule: rule,
      updateRule: rule,
      deleteRule: null, // append-only: deletes disabled via API
      fields: fields,
      indexes: indexes,
    });
    app.save(collection);
  };

  // 1. Collection: sessions (mirrors Drift BreathSessions)
  ensureCollection(
    "sessions",
    [
      { name: "uuid", type: "text", required: true, min: 1, max: 100 },
      { name: "ownerId", type: "text", required: true, min: 1, max: 100 },
      { name: "timestamp", type: "number", required: false },
      { name: "totalDurationMs", type: "number", required: false },
      { name: "nostril", type: "text", required: false },
      { name: "inhaleLengthMs", type: "number", required: false },
      { name: "holdAfterInhaleMs", type: "number", required: false },
      { name: "exhaleLengthMs", type: "number", required: false },
      { name: "holdAfterExhaleMs", type: "number", required: false },
      { name: "completedCycles", type: "number", required: false },
      { name: "mood", type: "text", required: false },
      { name: "consciousnessRating", type: "number", required: false },
      { name: "notes", type: "text", required: false },
    ],
    [
      "CREATE UNIQUE INDEX idx_sessions_owner_uuid ON sessions (ownerId, uuid)",
      "CREATE INDEX idx_sessions_ownerId ON sessions (ownerId)",
    ],
  );

  // 2. Collection: journal (mirrors Drift SaraKalaiJournal)
  ensureCollection(
    "journal",
    [
      { name: "uuid", type: "text", required: true, min: 1, max: 100 },
      { name: "ownerId", type: "text", required: true, min: 1, max: 100 },
      { name: "timestamp", type: "number", required: false },
      { name: "expectedFlow", type: "text", required: false },
      { name: "actualFlow", type: "text", required: false },
      { name: "nostril", type: "text", required: false },
      { name: "isAligned", type: "bool", required: false },
      { name: "inhaleDurationMs", type: "number", required: false },
      { name: "holdDurationMs", type: "number", required: false },
      { name: "exhaleDurationMs", type: "number", required: false },
      { name: "activeYama", type: "text", required: false },
      { name: "activeBird", type: "text", required: false },
      { name: "activeBirdState", type: "text", required: false },
      { name: "activeElement", type: "text", required: false },
      { name: "notes", type: "text", required: false },
      { name: "isPinned", type: "bool", required: false },
      { name: "wasForcedShift", type: "bool", required: false },
    ],
    [
      "CREATE UNIQUE INDEX idx_journal_owner_uuid ON journal (ownerId, uuid)",
      "CREATE INDEX idx_journal_ownerId ON journal (ownerId)",
    ],
  );
}, (app) => {
  // NEVER run on Fly. Deletes only empty collections (fresh local instance safety).
  for (const name of ["sessions", "journal"]) {
    try {
      const col = app.findCollectionByNameOrId(name);
      if (app.countRecords(col) === 0) {
        app.delete(col);
      }
    } catch (_) {}
  }
});

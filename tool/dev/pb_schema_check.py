#!/usr/bin/env python3
"""Compare PocketBase collections schema between v0.22 (expected) and v0.40 (actual).

Stdlib only. Supports both v0.22 (`schema` + `options`) and v0.23+/v0.40 (`fields` flat)
collection JSON formats, ignoring documented v0.40 system additions (e.g. the explicit
`id` system text field).

Usage:
  python3 tool/dev/pb_schema_check.py --expected v022.json --actual v040.json
  python3 tool/dev/pb_schema_check.py --expected v022.json --url http://127.0.0.1:8090 \
      --email admin@test.invalid --password 'secret'
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from typing import Any

TARGET_COLLECTIONS = ("sessions", "journal")
RULE_KEYS = ("listRule", "viewRule", "createRule", "updateRule", "deleteRule")
# v0.23+/v0.40 explicitly lists `id` inside `fields` with system=True.
V040_SYSTEM_FIELDS = {"id"}


def _normalize_index(sql: str) -> str:
    """Normalize SQL index strings for cross-version comparison."""
    s = sql.strip().replace("`", "").replace('"', "")
    s = re.sub(r"\s+", " ", s)
    return s


def _normalize_field(raw: dict[str, Any]) -> dict[str, Any]:
    """Normalize a v0.22 schema field or v0.40 field into a common dict."""
    ftype = raw.get("type")
    opts = raw.get("options") if isinstance(raw.get("options"), dict) else {}

    norm: dict[str, Any] = {
        "name": raw.get("name"),
        "type": ftype,
        "required": bool(raw.get("required", False)),
    }
    if ftype == "text":
        min_val = opts.get("min") if "min" in opts else raw.get("min")
        max_val = opts.get("max") if "max" in opts else raw.get("max")
        pattern = opts.get("pattern") if "pattern" in opts else raw.get("pattern", "")
        norm["min"] = min_val if min_val not in (None, 0) else 0
        norm["max"] = max_val if max_val not in (None, 0) else 0
        norm["pattern"] = pattern or ""
    elif ftype == "number":
        min_val = opts.get("min") if "min" in opts else raw.get("min")
        max_val = opts.get("max") if "max" in opts else raw.get("max")
        # v0.22 uses `noDecimal`; v0.23+ uses `onlyInt`.
        only_int = (
            bool(opts.get("noDecimal", False))
            if "noDecimal" in opts
            else bool(raw.get("onlyInt", False))
        )
        norm["min"] = min_val
        norm["max"] = max_val
        norm["onlyInt"] = only_int
    return norm


def _extract_collections(doc: Any) -> dict[str, dict[str, Any]]:
    items = doc.get("items", doc) if isinstance(doc, dict) else doc
    if not isinstance(items, list):
        raise ValueError("Expected a JSON list or an object with an 'items' list.")
    return {c["name"]: c for c in items if isinstance(c, dict) and "name" in c}


def _fetch_actual(url: str, email: str, password: str) -> Any:
    base = url.rstrip("/")
    # Try v0.23+/v0.40 superusers endpoint first, then fallback to v0.22 admins.
    token = None
    last_err: Exception | None = None
    for endpoint in (
        "/api/collections/_superusers/auth-with-password",
        "/api/admins/auth-with-password",
    ):
        req = urllib.request.Request(
            f"{base}{endpoint}",
            data=json.dumps({"identity": email, "password": password}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                token = json.loads(resp.read().decode("utf-8"))["token"]
                break
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code in (404, 405):
                continue
            raise
    if not token:
        raise RuntimeError(f"Failed to authenticate against {base}: {last_err}")

    req = urllib.request.Request(
        f"{base}/api/collections?perPage=100",
        headers={"Authorization": token},
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compare_schemas(
    expected_doc: Any, actual_doc: Any
) -> tuple[list[str], list[str]]:
    """Return (diffs, system_notes)."""
    expected_map = _extract_collections(expected_doc)
    actual_map = _extract_collections(actual_doc)
    diffs: list[str] = []
    notes: list[str] = []

    if "users" not in actual_map:
        diffs.append("Missing default 'users' auth collection in actual instance.")
    elif actual_map["users"].get("type") != "auth":
        diffs.append(
            f"Collection 'users' has type {actual_map['users'].get('type')!r}, expected 'auth'."
        )

    for name in TARGET_COLLECTIONS:
        if name not in expected_map:
            diffs.append(f"Expected schema is missing collection '{name}'.")
            continue
        if name not in actual_map:
            diffs.append(f"Actual schema is missing collection '{name}'.")
            continue

        exp = expected_map[name]
        act = actual_map[name]

        if exp.get("type") != act.get("type"):
            diffs.append(
                f"{name}.type: expected {exp.get('type')!r}, actual {act.get('type')!r}"
            )

        for rk in RULE_KEYS:
            if exp.get(rk) != act.get(rk):
                diffs.append(
                    f"{name}.{rk}: expected {exp.get(rk)!r}, actual {act.get(rk)!r}"
                )

        exp_idx = sorted(_normalize_index(i) for i in (exp.get("indexes") or []))
        act_idx = sorted(_normalize_index(i) for i in (act.get("indexes") or []))
        if exp_idx != act_idx:
            diffs.append(
                f"{name}.indexes mismatch:\n  expected: {exp_idx}\n  actual:   {act_idx}"
            )

        exp_fields_raw = exp.get("schema") if "schema" in exp else exp.get("fields")
        act_fields_raw = act.get("fields") if "fields" in act else act.get("schema")

        exp_fields = {
            f["name"]: _normalize_field(f) for f in (exp_fields_raw or [])
        }
        act_fields: dict[str, dict[str, Any]] = {}
        for f in act_fields_raw or []:
            fname = f["name"]
            if fname in V040_SYSTEM_FIELDS and f.get("system"):
                notes.append(f"{name}: ignored v0.40 system field '{fname}' (type={f.get('type')})")
                continue
            act_fields[fname] = _normalize_field(f)

        missing = sorted(set(exp_fields) - set(act_fields))
        extra = sorted(set(act_fields) - set(exp_fields))
        if missing:
            diffs.append(f"{name}.fields missing: {missing}")
        if extra:
            diffs.append(f"{name}.fields unexpected: {extra}")

        for fname in sorted(set(exp_fields) & set(act_fields)):
            ef = exp_fields[fname]
            af = act_fields[fname]
            if ef != af:
                diffs.append(
                    f"{name}.fields.{fname} mismatch:\n  expected: {ef}\n  actual:   {af}"
                )

    return diffs, notes


def main() -> int:
    parser = argparse.ArgumentParser(description="PocketBase v0.22 vs v0.40 schema checker")
    parser.add_argument("--expected", required=True, help="Path to expected v0.22 collections JSON")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--actual", help="Path to actual v0.40 collections JSON")
    src.add_argument("--url", help="Base URL of running PocketBase instance")
    parser.add_argument("--email", help="Superuser/admin email (required with --url)")
    parser.add_argument("--password", help="Superuser/admin password (required with --url)")
    args = parser.parse_args()

    with open(args.expected, encoding="utf-8") as fh:
        expected_doc = json.load(fh)

    if args.actual:
        with open(args.actual, encoding="utf-8") as fh:
            actual_doc = json.load(fh)
    else:
        if not args.email or not args.password:
            parser.error("--email and --password are required when using --url")
        actual_doc = _fetch_actual(args.url, args.email, args.password)

    diffs, notes = compare_schemas(expected_doc, actual_doc)
    for note in notes:
        print(f"NOTE: {note}")
    if diffs:
        print("SCHEMA DIFFS FOUND:", file=sys.stderr)
        for diff in diffs:
            print(f"  - {diff}", file=sys.stderr)
        return 1

    print("OK: v0.40 schema matches expected v0.22 schema (sessions, journal, users present).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

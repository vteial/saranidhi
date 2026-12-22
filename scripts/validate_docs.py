#!/usr/bin/env python3
"""validate_docs.py — Documentation gate for Saranidhi (PRJ-001).

Checks tracked Markdown files outside frozen audit trees:
  1. Relative links and images resolve to tracked files or directories.
  2. `#fragment` anchors match GitHub-style heading slugs or HTML `<a id/name>`.
  3. Durable docs carry a freshness stamp (`> **Reviewed:** vX.Y.Z-web` or
     `Last verified: YYYY-MM-DD`); stale Reviewed stamps warn (error with --strict).
  4. Deprecated lifecycle command names do not appear outside the allowlist.

Python 3.9+ standard library only. No network calls. Writes no files (except
temporary directories inside --selftest).
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Pattern, Sequence, Set, Tuple

DEFAULT_CONFIG_PATH = Path("scripts/validate-docs.config.json")

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*$")
TRAILING_HASH_RE = re.compile(r"\s+#+\s*$")
MD_LINK_INLINE_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
INLINE_CODE_RE = re.compile(r"(`+)([^`]*?)\1")
HTML_ANCHOR_RE = re.compile(
    r"""<a\b[^>]*\b(?:id|name)\s*=\s*(?:"([^"]+)"|'([^']+)'|([^\s"'=<>`]+))""",
    re.IGNORECASE,
)
REVIEWED_STAMP_RE = re.compile(r">\s*\*\*Reviewed:\*\*\s*v(\d+)\.(\d+)\.(\d+)-web\b")
LAST_VERIFIED_RE = re.compile(r"Last verified:\*{0,2}\s*(\d{4}-\d{2}-\d{2})\b")

SemVer = Tuple[int, int, int]


@dataclass(frozen=True)
class Finding:
    check: str
    severity: str  # "error" or "warning"
    path: str
    line: int
    message: str

    def format(self) -> str:
        return f"{self.path}:{self.line}: {self.message}"


def _glob_to_regex(pattern: str) -> Pattern[str]:
    """Convert a POSIX glob with optional `**` segments into a regex."""
    norm = pattern.replace("\\", "/")
    out: List[str] = ["^"]
    i = 0
    n = len(norm)
    while i < n:
        c = norm[i]
        if c == "*":
            if i + 1 < n and norm[i + 1] == "*":
                if i + 2 < n and norm[i + 2] == "/":
                    out.append("(?:.*/)?")
                    i += 3
                else:
                    out.append(".*")
                    i += 2
            else:
                out.append("[^/]*")
                i += 1
        elif c == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(c))
            i += 1
    out.append("$")
    return re.compile("".join(out))


def matches_any(path: str, patterns: Sequence[Pattern[str]]) -> bool:
    return any(p.match(path) for p in patterns)


def github_slug(heading_text: str) -> str:
    """Compute a GitHub-style Markdown heading anchor slug.

    Rules:
      - unwrap inline Markdown links `[label](url)` -> `label`
      - strip trailing closing hashes (e.g. `## Title ##`)
      - lowercase
      - keep Unicode letters/marks/digits, spaces, hyphens, underscores
      - replace each space with a hyphen without collapsing
    """
    text = TRAILING_HASH_RE.sub("", heading_text.strip())
    text = MD_LINK_INLINE_RE.sub(r"\1", text)
    text = text.lower()
    chars: List[str] = []
    for ch in text:
        if ch in (" ", "-", "_"):
            chars.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat[0] in ("L", "M", "N"):
                chars.append(ch)
    return "".join(chars).replace(" ", "-")


def strip_inline_code(line: str) -> str:
    """Remove inline code spans while preserving character positions isn't needed."""
    return INLINE_CODE_RE.sub("", line)


def extract_anchors(lines: Sequence[str]) -> Set[str]:
    """Return the set of lowercased heading slugs and HTML `<a id/name>` anchors."""
    anchors: Set[str] = set()
    seen_counts: Dict[str, int] = {}
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in lines:
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if in_fence:
            continue

        hm = HEADING_RE.match(line)
        if hm:
            raw_slug = github_slug(hm.group(2))
            if raw_slug in seen_counts:
                seen_counts[raw_slug] += 1
                anchors.add(f"{raw_slug}-{seen_counts[raw_slug]}")
            else:
                seen_counts[raw_slug] = 0
                anchors.add(raw_slug)

        for am in HTML_ANCHOR_RE.finditer(line):
            anchor_id = am.group(1) or am.group(2) or am.group(3)
            if anchor_id:
                anchors.add(anchor_id.lower())

    return anchors


def iter_non_fenced_lines(lines: Sequence[str]) -> List[Tuple[int, str]]:
    """Return (1-based line number, text) pairs for lines outside fenced code blocks."""
    result: List[Tuple[int, str]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for idx, line in enumerate(lines, start=1):
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if not in_fence:
            result.append((idx, line))
    return result


def git_ls_files(repo_root: Path) -> List[str]:
    proc = subprocess.run(
        ["git", "ls-files"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        check=True,
    )
    return [line.replace("\\", "/") for line in proc.stdout.splitlines() if line]


def latest_prod_tag(repo_root: Path, tag_regex: Pattern[str]) -> Optional[Tuple[SemVer, str]]:
    try:
        proc = subprocess.run(
            ["git", "tag"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            check=True,
        )
    except (subprocess.CalledProcessError, OSError):
        return None

    best: Optional[Tuple[SemVer, str]] = None
    for tag in proc.stdout.splitlines():
        tag = tag.strip()
        m = tag_regex.match(tag)
        if not m:
            continue
        ver: SemVer = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if best is None or ver > best[0]:
            best = (ver, tag)
    return best


def _build_tracked_dirs(tracked_files: Set[str]) -> Set[str]:
    dirs: Set[str] = set()
    for path in tracked_files:
        cur = posixpath.dirname(path)
        while cur:
            if cur in dirs:
                break
            dirs.add(cur)
            cur = posixpath.dirname(cur)
    return dirs


def _resolve_target(source_file: str, raw_path: str) -> str:
    decoded = urllib.parse.unquote(raw_path)
    if decoded.startswith("/"):
        norm = posixpath.normpath(decoded.lstrip("/"))
    else:
        src_dir = posixpath.dirname(source_file)
        joined = posixpath.join(src_dir, decoded) if src_dir else decoded
        norm = posixpath.normpath(joined)
    if norm == ".":
        return ""
    return norm.rstrip("/")


def load_config(config_path: Path) -> Dict[str, object]:
    with config_path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError(f"Config must be a JSON object: {config_path}")
    return data


def validate_repo(
    repo_root: Path,
    config: Dict[str, object],
    strict: bool = False,
    today: Optional[datetime.date] = None,
) -> Tuple[int, List[Finding]]:
    """Run all checks against `repo_root` and return (files_checked, findings)."""
    if today is None:
        today = datetime.date.today()

    frozen_pats = [_glob_to_regex(str(g)) for g in config.get("frozen", [])]  # type: ignore[union-attr]
    link_exempt_pats = [_glob_to_regex(str(g)) for g in config.get("link_exempt", [])]  # type: ignore[union-attr]
    stamp_exempt_pats = [_glob_to_regex(str(g)) for g in config.get("stamp_exempt", [])]  # type: ignore[union-attr]
    durable_root_set = {str(p).replace("\\", "/") for p in config.get("durable_root", [])}  # type: ignore[union-attr]
    durable_glob_pats = [_glob_to_regex(str(g)) for g in config.get("durable_globs", [])]  # type: ignore[union-attr]
    tag_regex = re.compile(str(config.get("prod_tag_regex", r"^v(\d+)\.(\d+)\.(\d+)-web$")))
    deprecated_names = [str(n) for n in config.get("deprecated_names", [])]  # type: ignore[union-attr]

    deprecated_allow_entries = config.get("deprecated_allow", [])
    deprecated_allow_pats: List[Pattern[str]] = []
    for entry in deprecated_allow_entries:  # type: ignore[union-attr]
        if not isinstance(entry, dict) or not entry.get("path") or not entry.get("reason"):
            raise ValueError("Every deprecated_allow entry must have non-empty 'path' and 'reason'")
        deprecated_allow_pats.append(_glob_to_regex(str(entry["path"])))

    all_tracked = git_ls_files(repo_root)
    tracked_files: Set[str] = set(all_tracked)
    tracked_dirs = _build_tracked_dirs(tracked_files)

    md_files = [f for f in all_tracked if f.endswith(".md")]
    non_frozen_md = [f for f in md_files if not matches_any(f, frozen_pats)]

    # Read content & precompute anchors for all non-frozen md files.
    # Also lazily compute anchors for a frozen md file only if linked to by a non-frozen file.
    contents: Dict[str, List[str]] = {}
    anchors_cache: Dict[str, Set[str]] = {}

    def get_lines(rel_path: str) -> List[str]:
        if rel_path not in contents:
            full = repo_root / rel_path
            text = full.read_text(encoding="utf-8", errors="replace")
            contents[rel_path] = text.splitlines()
        return contents[rel_path]

    def get_anchors(rel_path: str) -> Set[str]:
        if rel_path not in anchors_cache:
            anchors_cache[rel_path] = extract_anchors(get_lines(rel_path))
        return anchors_cache[rel_path]

    for rel_path in non_frozen_md:
        get_anchors(rel_path)

    findings: List[Finding] = []

    # 1 & 2. Link and anchor checks
    for rel_path in non_frozen_md:
        if matches_any(rel_path, link_exempt_pats):
            continue
        lines = get_lines(rel_path)
        for line_no, raw_line in iter_non_fenced_lines(lines):
            cleaned = strip_inline_code(raw_line)
            for m in LINK_RE.finditer(cleaned):
                target = m.group(1).strip()
                if (
                    target.startswith("http://")
                    or target.startswith("https://")
                    or target.startswith("mailto:")
                    or target.startswith("//")
                ):
                    continue

                if "#" in target:
                    path_part, fragment = target.split("#", 1)
                else:
                    path_part, fragment = target, ""

                # Strip query string if present on local path
                if "?" in path_part:
                    path_part = path_part.split("?", 1)[0]

                if path_part == "":
                    target_md = rel_path
                else:
                    resolved = _resolve_target(rel_path, path_part)
                    if resolved == "":
                        target_md = ""
                    elif resolved in tracked_files:
                        target_md = resolved if resolved.endswith(".md") else ""
                    elif resolved in tracked_dirs:
                        target_md = ""
                    else:
                        findings.append(
                            Finding(
                                check="links",
                                severity="error",
                                path=rel_path,
                                line=line_no,
                                message=f"broken link target '{target}' (resolved '{resolved}')",
                            )
                        )
                        continue

                if fragment and target_md:
                    frag_decoded = urllib.parse.unquote(fragment).lower()
                    target_anchors = get_anchors(target_md)
                    if frag_decoded not in target_anchors:
                        findings.append(
                            Finding(
                                check="anchors",
                                severity="error",
                                path=rel_path,
                                line=line_no,
                                message=f"broken anchor '#{fragment}' in '{target_md}'",
                            )
                        )

    # 3. Freshness stamps
    prod_tag_info = latest_prod_tag(repo_root, tag_regex)
    if prod_tag_info is None:
        findings.append(
            Finding(
                check="stamps",
                severity="warning",
                path="<repo>",
                line=1,
                message="no matching -web prod tag found; stamp freshness could not be compared",
            )
        )

    durable_files = [
        f
        for f in non_frozen_md
        if (f in durable_root_set or matches_any(f, durable_glob_pats))
        and not matches_any(f, stamp_exempt_pats)
    ]

    for rel_path in durable_files:
        lines = get_lines(rel_path)
        full_text = "\n".join(lines)
        reviewed_matches = list(REVIEWED_STAMP_RE.finditer(full_text))
        verified_matches = list(LAST_VERIFIED_RE.finditer(full_text))

        if not reviewed_matches and not verified_matches:
            findings.append(
                Finding(
                    check="stamps",
                    severity="error",
                    path=rel_path,
                    line=1,
                    message=(
                        "missing freshness stamp "
                        "(expected '> **Reviewed:** vX.Y.Z-web' or 'Last verified: YYYY-MM-DD')"
                    ),
                )
            )
            continue

        # Check Last verified dates are not in the future
        for idx, line in enumerate(lines, start=1):
            for vm in LAST_VERIFIED_RE.finditer(line):
                date_str = vm.group(1)
                try:
                    stamped_date = datetime.date.fromisoformat(date_str)
                except ValueError:
                    findings.append(
                        Finding(
                            check="stamps",
                            severity="error",
                            path=rel_path,
                            line=idx,
                            message=f"invalid Last verified date '{date_str}'",
                        )
                    )
                    continue
                if stamped_date > today:
                    findings.append(
                        Finding(
                            check="stamps",
                            severity="error",
                            path=rel_path,
                            line=idx,
                            message=f"Last verified date '{date_str}' is later than today ({today.isoformat()})",
                        )
                    )

        # Check Reviewed stamps against latest prod tag
        if prod_tag_info is not None and reviewed_matches:
            latest_ver, latest_tag = prod_tag_info
            for idx, line in enumerate(lines, start=1):
                for rm in REVIEWED_STAMP_RE.finditer(line):
                    ver: SemVer = (int(rm.group(1)), int(rm.group(2)), int(rm.group(3)))
                    if ver < latest_ver:
                        sev = "error" if strict else "warning"
                        findings.append(
                            Finding(
                                check="stamps",
                                severity=sev,
                                path=rel_path,
                                line=idx,
                                message=(
                                    f"stale Reviewed stamp v{ver[0]}.{ver[1]}.{ver[2]}-web "
                                    f"(latest prod tag is {latest_tag})"
                                ),
                            )
                        )

    # 4. Deprecated command names
    for rel_path in non_frozen_md:
        if matches_any(rel_path, deprecated_allow_pats):
            continue
        lines = get_lines(rel_path)
        for line_no, raw_line in iter_non_fenced_lines(lines):
            for name in deprecated_names:
                if name in raw_line:
                    findings.append(
                        Finding(
                            check="deprecated",
                            severity="error",
                            path=rel_path,
                            line=line_no,
                            message=f"deprecated command name '{name}' (not on allowlist)",
                        )
                    )

    return len(non_frozen_md), findings


def print_report(files_checked: int, findings: Sequence[Finding]) -> int:
    """Print findings grouped by check and return exit code (0 or 1)."""
    check_order = ("links", "anchors", "stamps", "deprecated")
    labels = {
        "links": "Links",
        "anchors": "Anchors",
        "stamps": "Freshness stamps",
        "deprecated": "Deprecated command names",
    }

    errors = [f for f in findings if f.severity == "error"]
    warnings = [f for f in findings if f.severity == "warning"]

    for check in check_order:
        group = [f for f in findings if f.check == check]
        if not group:
            continue
        print(f"## {labels[check]} ({len(group)})")
        for item in group:
            tag = "ERROR" if item.severity == "error" else "WARN "
            print(f"  [{tag}] {item.format()}")
        print()

    print(
        f"Summary: {files_checked} file(s) checked, "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    return 1 if errors else 0


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(cwd), check=True, capture_output=True, text=True)


def _init_temp_repo(root: Path, files: Dict[str, str], tags: Sequence[str]) -> None:
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "test@example.com")
    _git(root, "config", "user.name", "Test")
    for rel, content in files.items():
        full = root / rel
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_text(content, encoding="utf-8")
    _git(root, "add", ".")
    _git(root, "commit", "-q", "-m", "fixture")
    for tag in tags:
        _git(root, "tag", tag)


def _base_selftest_config() -> Dict[str, object]:
    return {
        "frozen": ["docs/process/sprints/**", "docs/testing/releases/**"],
        "link_exempt": ["docs/process/templates/**"],
        "stamp_exempt": ["docs/research/**", "docs/process/templates/**"],
        "durable_root": ["README.md"],
        "durable_globs": ["docs/**/*.md"],
        "prod_tag_regex": r"^v(\d+)\.(\d+)\.(\d+)-web$",
        "deprecated_names": ["/release-complete", "/sprint-finish"],
        "deprecated_allow": [
            {"path": "CHANGELOG.md", "reason": "history"},
            {"path": ".kiro/steering/*.md", "reason": "mapping note"},
        ],
    }


def run_selftest() -> int:
    """Run self-tests against temporary fixture git repositories."""
    cfg = _base_selftest_config()
    today = datetime.date(2026, 12, 22)

    # 1. Real heading slug case from SPRINT_TRACKER.md
    real_heading = (
        "Sprint 38: Integrated Aruḍam — Slice 1 (v1.8.0) — ✅ 🚀 Shipped v1.8.0-web (PR #181)"
    )
    expected_slug = "sprint-38-integrated-aruḍam--slice-1-v180---shipped-v180-web-pr-181"
    # Wait: verify spaces around em-dash and emojis carefully:
    # "Sprint 38: Integrated Aruḍam — Slice 1 (v1.8.0) — ✅ 🚀 Shipped v1.8.0-web (PR #181)"
    # After stripping non-(L,M,N,space,-,_):
    # "sprint 38 integrated aruḍam  slice 1 v180    shipped v180-web pr 181"
    # Spaces -> hyphens (no collapsing):
    expected_slug = "sprint-38-integrated-aruḍam--slice-1-v180----shipped-v180-web-pr-181"
    actual_slug = github_slug(real_heading)
    assert actual_slug == expected_slug, f"slug mismatch: {actual_slug!r} != {expected_slug!r}"

    # Duplicate heading suffixes
    dup_anchors = extract_anchors(["# Notes", "# Notes", "# Notes"])
    assert dup_anchors == {"notes", "notes-1", "notes-2"}, f"dup anchors: {dup_anchors}"

    # 2. Fixture: all-clean case (HTML id, code fence link, template link, frozen broken link,
    #    newer-than-tag stamp, allowlisted deprecated name, Last verified date)
    tmp_base = Path(tempfile.mkdtemp(prefix="validate_docs_selftest_"))
    try:
        clean_dir = tmp_base / "clean"
        clean_dir.mkdir()
        _init_temp_repo(
            clean_dir,
            {
                "README.md": (
                    "> **Reviewed:** v1.14.0-web\n"
                    "\n"
                    "[Topic](docs/research/corpus.md#topic-1)\n"
                    "[RealHeading](docs/guide.md#" + expected_slug + ")\n"
                    "[Template](docs/process/templates/note.template.md)\n"
                    "Inline `[nope](missing.md)` ignored.\n"
                    "```md\n"
                    "[fenced](also-missing.md)\n"
                    "/release-complete\n"
                    "```\n"
                ),
                "docs/guide.md": (
                    "Last verified: 2026-12-22\n"
                    "\n"
                    "## " + real_heading + "\n"
                ),
                "docs/research/corpus.md": (
                    '<a id="topic-1"></a>\n'
                    "### Topic One\n"
                    '<a name="legacy-anchor"></a>\n'
                ),
                "docs/process/templates/note.template.md": "[placeholder](./does-not-exist.md)\n",
                "docs/process/sprints/s01.md": "[old](gone.md)\n/sprint-finish\n",
                "CHANGELOG.md": "Used /release-complete in old notes.\n",
                ".kiro/steering/rules.md": "Mapping note: /sprint-finish -> /sprint-done\n",
            },
            tags=["v1.13.0-web"],
        )
        _, clean_findings = validate_repo(clean_dir, cfg, strict=True, today=today)
        assert not clean_findings, f"expected clean repo, got: {clean_findings}"

        # 3. Fixture: broken link, broken anchor, missing stamp, deprecated name
        broken_dir = tmp_base / "broken"
        broken_dir.mkdir()
        _init_temp_repo(
            broken_dir,
            {
                "README.md": (
                    "> **Reviewed:** v1.13.0-web\n"
                    "[bad](missing.md)\n"
                    "[badfrag](docs/guide.md#nope)\n"
                    "Run /release-complete now.\n"
                ),
                "docs/guide.md": "# Title\n",
            },
            tags=["v1.13.0-web"],
        )
        _, broken_findings = validate_repo(broken_dir, cfg, strict=False, today=today)
        checks = {(f.check, f.severity) for f in broken_findings}
        assert ("links", "error") in checks, f"missing link error: {broken_findings}"
        assert ("anchors", "error") in checks, f"missing anchor error: {broken_findings}"
        assert ("stamps", "error") in checks, f"missing stamp error: {broken_findings}"
        assert ("deprecated", "error") in checks, f"missing deprecated error: {broken_findings}"

        # 4. Fixture: stale stamp warns normally, errors under --strict
        stale_dir = tmp_base / "stale"
        stale_dir.mkdir()
        _init_temp_repo(
            stale_dir,
            {"README.md": "> **Reviewed:** v1.12.0-web\n"},
            tags=["v1.13.0-web"],
        )
        _, stale_norm = validate_repo(stale_dir, cfg, strict=False, today=today)
        assert len(stale_norm) == 1 and stale_norm[0].severity == "warning", (
            f"expected stale warning, got: {stale_norm}"
        )
        _, stale_strict = validate_repo(stale_dir, cfg, strict=True, today=today)
        assert len(stale_strict) == 1 and stale_strict[0].severity == "error", (
            f"expected stale error in strict mode, got: {stale_strict}"
        )

        # 5. Fixture: no tags yields R4.4 warning only (exit 0)
        notag_dir = tmp_base / "notag"
        notag_dir.mkdir()
        _init_temp_repo(
            notag_dir,
            {"README.md": "> **Reviewed:** v1.13.0-web\n"},
            tags=[],
        )
        _, notag_findings = validate_repo(notag_dir, cfg, strict=True, today=today)
        assert len(notag_findings) == 1 and notag_findings[0].severity == "warning", (
            f"expected single no-tag warning, got: {notag_findings}"
        )

        # 6. Fixture: future Last verified date is an error
        future_dir = tmp_base / "future"
        future_dir.mkdir()
        _init_temp_repo(
            future_dir,
            {"README.md": "Last verified: 2026-12-23\n"},
            tags=["v1.13.0-web"],
        )
        _, future_findings = validate_repo(future_dir, cfg, strict=False, today=today)
        assert any(f.check == "stamps" and f.severity == "error" for f in future_findings), (
            f"expected future-date error, got: {future_findings}"
        )

        # 7. Fixture: same-file anchor link works (both heading and HTML id)
        self_anchor_dir = tmp_base / "self_anchor"
        self_anchor_dir.mkdir()
        _init_temp_repo(
            self_anchor_dir,
            {
                "README.md": (
                    "> **Reviewed:** v1.13.0-web\n"
                    "[Go](#top)\n"
                    '<a id="top"></a>\n'
                    "[Missing](#nonexistent)\n"
                )
            },
            tags=["v1.13.0-web"],
        )
        _, self_findings = validate_repo(self_anchor_dir, cfg, strict=False, today=today)
        assert len(self_findings) == 1 and self_findings[0].check == "anchors", (
            f"expected 1 broken self-anchor, got: {self_findings}"
        )

    finally:
        shutil.rmtree(tmp_base, ignore_errors=True)

    print("selftest: all assertions passed")
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Saranidhi Markdown documentation.")
    parser.add_argument(
        "--config",
        type=Path,
        default=DEFAULT_CONFIG_PATH,
        help="Path to JSON config file (default: scripts/validate-docs.config.json)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Promote stale '> **Reviewed:**' stamp warnings to errors.",
    )
    parser.add_argument(
        "--selftest",
        action="store_true",
        help="Run built-in fixture tests and exit.",
    )
    args = parser.parse_args(argv)

    if args.selftest:
        return run_selftest()

    repo_root = Path.cwd()
    config = load_config(args.config)
    files_checked, findings = validate_repo(repo_root, config, strict=args.strict)
    return print_report(files_checked, findings)


if __name__ == "__main__":
    sys.exit(main())

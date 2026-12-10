"""Decision register (.green-vibe/decisions.md) and ignore list (.green-vibe/ignore).

A finding dismissed once comes back on every run. Dismissed six times, it
teaches everyone to skim past the audit. The register closes the question:

    NR-XXX  path/to/file  ACCEPTED  reason
    NR-XXX  path/to/file  TODO      reason

ACCEPTED silences that rule for that file only. TODO stays visible: a debt
taken on deliberately is not an exemption. The audit reports how many
findings it hid and where the file lives.

The ignore file lists path patterns (grep -E per line) excluded from the
audit entirely. Test suites and rule catalogs contain faulty code without
executing it; reporting them is a false positive by construction.
"""

from __future__ import annotations

import os
import re
from pathlib import Path


def default_decisions_path(root: Path | None = None) -> Path:
    env = os.environ.get("GREEN_VIBE_DECISIONS")
    if env:
        return Path(env)
    base = root or Path.cwd()
    return base / ".green-vibe" / "decisions.md"


def default_ignore_path(root: Path | None = None) -> Path:
    env = os.environ.get("GREEN_VIBE_IGNORE")
    if env:
        return Path(env)
    base = root or Path.cwd()
    return base / ".green-vibe" / "ignore"


def load_decisions(path: Path) -> dict[tuple[str, str], str]:
    """Parse decisions.md into {(rule_id, file_path): status}.

    Lines not matching the format are free prose and ignored.
    Status is ACCEPTED or TODO (uppercased).
    """
    decisions: dict[tuple[str, str], str] = {}
    if not path.is_file():
        return decisions
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 3)
        if len(parts) < 3:
            continue
        rule_id, file_path, status = parts[0], parts[1], parts[2].upper()
        if status in ("ACCEPTED", "TODO"):
            decisions[(rule_id, file_path)] = status
    return decisions


def load_ignore_patterns(path: Path) -> list[re.Pattern]:
    """Parse the ignore file into compiled regex patterns (grep -E semantics)."""
    patterns: list[re.Pattern] = []
    if not path.is_file():
        return patterns
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            patterns.append(re.compile(line))
        except re.error:
            continue
    return patterns


def is_ignored(file_path: str, patterns: list[re.Pattern]) -> bool:
    """True when the file path matches any ignore pattern."""
    return any(p.search(file_path) for p in patterns)


def filter_findings(
    findings: list[dict],
    decisions: dict[tuple[str, str], str],
) -> tuple[list[dict], int]:
    """Split findings into (kept, hidden_count).

    A finding is hidden when its (rule, path) pair is ACCEPTED in the
    register. TODO findings stay visible. Path matching is exact on the
    string stored in the finding, with a fallback to the basename.
    """
    kept: list[dict] = []
    hidden = 0
    for f in findings:
        key = (f["rule"], f["path"])
        status = decisions.get(key)
        if status is None:
            # Try matching on the path as given and on its resolved form
            base = Path(f["path"]).name
            for (rid, fpath), st in decisions.items():
                if rid == f["rule"] and (fpath == f["path"] or fpath.endswith("/" + f["path"]) or fpath == base):
                    status = st
                    break
        if status == "ACCEPTED":
            hidden += 1
        else:
            kept.append(f)
    return kept, hidden

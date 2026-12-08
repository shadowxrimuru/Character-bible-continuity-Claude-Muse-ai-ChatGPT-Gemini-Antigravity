#!/usr/bin/env python3
"""Validate a Character Bible & Continuity ledger CSV.

Checks (see SKILL.md §4 and §6):
  1. All 14 required columns are present.
  2. No duplicate (part, shot) rows.
  3. story_day never goes backwards inside a part
     (Day N, then morning < afternoon < evening < night).
  4. timecode is mm:ss and never goes backwards inside a part.
  5. drift_status is one of ok / accepted / rejected / fixed.
  6. A row with drift_status=rejected must have a fix note.
  7. Every row has an approved_take (empty = shot not done).
  8. reference_used is filled (warning only).

Usage:
    python3 scripts/ledger_check.py <ledger.csv> [ledger2.csv ...]

Exit code 0 = no errors (warnings allowed), 1 = errors found.
Standard library only.
"""

import csv
import re
import sys
from collections import defaultdict

REQUIRED_COLUMNS = [
    "part", "shot", "timecode", "story_day", "character",
    "costume_state", "hair_state", "prop_state", "emotion",
    "camera_angle", "reference_used", "approved_take",
    "drift_notes", "drift_status",
]

VALID_DRIFT_STATUS = {"ok", "accepted", "rejected", "fixed"}

TIME_OF_DAY_ORDER = {
    "morning": 0, "afternoon": 1, "evening": 2, "night": 3,
}

TIMECODE_RE = re.compile(r"^(\d{2}):([0-5]\d)$")
STORY_DAY_RE = re.compile(r"^Day\s+(\d+)\s+(\w+)", re.IGNORECASE)


def parse_timecode(value, where, errors):
    """Return seconds since part start, or None (and record an error)."""
    m = TIMECODE_RE.match((value or "").strip())
    if not m:
        errors.append(f"{where}: bad timecode {value!r} (want mm:ss)")
        return None
    return int(m.group(1)) * 60 + int(m.group(2))


def parse_story_day(value, where, errors):
    """Return (day_number, time_of_day_rank), or None (and record error)."""
    m = STORY_DAY_RE.match((value or "").strip())
    if not m:
        errors.append(f"{where}: bad story_day {value!r} (want 'Day N morning|afternoon|evening|night')")
        return None
    tod = m.group(2).lower()
    if tod not in TIME_OF_DAY_ORDER:
        errors.append(f"{where}: unknown time of day {tod!r} in story_day {value!r}")
        return None
    return (int(m.group(1)), TIME_OF_DAY_ORDER[tod])


def check_file(path):
    """Return (errors, warnings) lists for one ledger CSV."""
    errors, warnings = [], []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames or []
            rows = list(reader)
    except FileNotFoundError:
        return [f"{path}: file not found"], []
    except UnicodeDecodeError:
        return [f"{path}: not valid UTF-8"], []

    missing = [c for c in REQUIRED_COLUMNS if c not in fieldnames]
    if missing:
        errors.append(f"{path}: missing columns: {', '.join(missing)}")
        return errors, warnings  # cannot check rows without columns
    extra = [c for c in fieldnames if c not in REQUIRED_COLUMNS]
    if extra:
        warnings.append(f"{path}: unexpected columns ignored: {', '.join(extra)}")

    if not rows:
        warnings.append(f"{path}: ledger has no rows")
        return errors, warnings

    seen_shots = set()
    last_by_part = defaultdict(lambda: {"story_day": None, "timecode": None})

    for i, row in enumerate(rows, start=2):  # line 1 is the header
        where = f"{path}:{i} ({row.get('part', '?')} {row.get('shot', '?')})"

        key = (row.get("part", ""), row.get("shot", ""))
        if key in seen_shots:
            errors.append(f"{where}: duplicate (part, shot) row")
        seen_shots.add(key)

        status = (row.get("drift_status") or "").strip()
        if status not in VALID_DRIFT_STATUS:
            errors.append(f"{where}: bad drift_status {status!r} (want ok/accepted/rejected/fixed)")
        elif status == "rejected" and not (row.get("drift_notes") or "").strip():
            errors.append(f"{where}: drift_status=rejected but drift_notes is empty (a rejected drift needs a fix note)")

        if not (row.get("approved_take") or "").strip():
            errors.append(f"{where}: approved_take is empty (shot is not done)")

        if not (row.get("reference_used") or "").strip():
            warnings.append(f"{where}: reference_used is empty")

        part = row.get("part", "")
        prev = last_by_part[part]

        sd = parse_story_day(row.get("story_day"), where, errors)
        if sd is not None:
            if prev["story_day"] is not None and sd < prev["story_day"]:
                errors.append(
                    f"{where}: story_day goes backwards "
                    f"({row.get('story_day')!r} after previous row in {part})"
                )
            prev["story_day"] = sd

        tc = parse_timecode(row.get("timecode"), where, errors)
        if tc is not None:
            if prev["timecode"] is not None and tc < prev["timecode"]:
                errors.append(f"{where}: timecode goes backwards inside {part}")
            prev["timecode"] = tc

    return errors, warnings


def main(argv):
    if len(argv) < 2:
        print("usage: ledger_check.py <ledger.csv> [ledger2.csv ...]", file=sys.stderr)
        return 2
    total_errors, total_warnings, total_rows = 0, 0, 0
    for path in argv[1:]:
        errors, warnings = check_file(path)
        for e in errors:
            print(f"ERROR: {e}")
        for w in warnings:
            print(f"WARN:  {w}")
        total_errors += len(errors)
        total_warnings += len(warnings)
        if not errors and not warnings:
            print(f"OK: {path}")
    print(f"{total_errors} error(s), {total_warnings} warning(s)")
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

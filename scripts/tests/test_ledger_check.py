"""Tests for ledger_check.py (Python standard library unittest only).

Run from the package root:
    python3 -m unittest discover -s scripts/tests -v
"""

import csv
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "ledger_check.py")
TEMPLATE_CSV = os.path.join(HERE, "..", "..", "templates", "LEDGER_TEMPLATE.csv")

HEADER = [
    "part", "shot", "timecode", "story_day", "character",
    "costume_state", "hair_state", "prop_state", "emotion",
    "camera_angle", "reference_used", "approved_take",
    "drift_notes", "drift_status",
]

GOOD_ROWS = [
    ["Part 1", "shot 01", "00:00", "Day 1 morning", "Agus",
     "clean", "neat", "parang clean", "calm", "wide",
     "pack #2", "take 1", "", "ok"],
    ["Part 1", "shot 02", "00:30", "Day 1 afternoon", "Agus",
     "left sleeve torn", "neat", "parang clean", "worried", "medium",
     "pack #2", "take 2", "", "ok"],
]


def run_checker(csv_path):
    proc = subprocess.run(
        [sys.executable, SCRIPT, csv_path],
        capture_output=True, text=True, timeout=30,
    )
    return proc.returncode, proc.stdout


def write_csv(rows, header=HEADER):
    tmp = tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, newline="", encoding="utf-8")
    writer = csv.writer(tmp)
    writer.writerow(header)
    writer.writerows(rows)
    tmp.close()
    return tmp.name


class TestLedgerCheck(unittest.TestCase):
    def test_template_csv_passes(self):
        code, out = run_checker(TEMPLATE_CSV)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s)", out)

    def test_good_ledger_passes(self):
        path = write_csv(GOOD_ROWS)
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 0, out)
        finally:
            os.unlink(path)

    def test_missing_column_fails(self):
        header = [c for c in HEADER if c != "drift_status"]
        path = write_csv(GOOD_ROWS, header=header)
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 1)
            self.assertIn("missing columns: drift_status", out)
        finally:
            os.unlink(path)

    def test_duplicate_shot_fails(self):
        rows = [GOOD_ROWS[0], GOOD_ROWS[0]]
        path = write_csv(rows)
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 1)
            self.assertIn("duplicate (part, shot)", out)
        finally:
            os.unlink(path)

    def test_rejected_without_note_fails(self):
        row = list(GOOD_ROWS[0])
        row[13] = "rejected"  # drift_status, no drift_notes
        path = write_csv([row])
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 1)
            self.assertIn("drift_status=rejected but drift_notes is empty", out)
        finally:
            os.unlink(path)

    def test_rejected_with_note_passes(self):
        row = list(GOOD_ROWS[0])
        row[12] = "Peci instead of caping; fixed to caping"
        row[13] = "fixed"
        path = write_csv([row])
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 0, out)
        finally:
            os.unlink(path)

    def test_story_day_backwards_fails(self):
        rows = [GOOD_ROWS[1], GOOD_ROWS[0]]  # afternoon then morning
        path = write_csv(rows)
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 1)
            self.assertIn("story_day goes backwards", out)
        finally:
            os.unlink(path)

    def test_bad_drift_status_fails(self):
        row = list(GOOD_ROWS[0])
        row[13] = "maybe"
        path = write_csv([row])
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 1)
            self.assertIn("bad drift_status", out)
        finally:
            os.unlink(path)

    def test_missing_approved_take_fails(self):
        row = list(GOOD_ROWS[0])
        row[11] = ""  # approved_take
        path = write_csv([row])
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 1)
            self.assertIn("approved_take is empty", out)
        finally:
            os.unlink(path)

    def test_bad_timecode_fails(self):
        row = list(GOOD_ROWS[0])
        row[2] = "0:00"  # not mm:ss
        path = write_csv([row])
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 1)
            self.assertIn("bad timecode", out)
        finally:
            os.unlink(path)

    def test_empty_reference_is_warning_only(self):
        row = list(GOOD_ROWS[0])
        row[10] = ""  # reference_used
        path = write_csv([row])
        try:
            code, out = run_checker(path)
            self.assertEqual(code, 0, out)
            self.assertIn("WARN", out)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()

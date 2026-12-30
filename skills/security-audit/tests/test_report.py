"""Exercise the report checker against the example that ships with the skill."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ReportTests(unittest.TestCase):
    def setUp(self):
        doc = (ROOT / "references/report.md").read_text(encoding="utf-8")
        self.report = json.loads(doc.split("```json", 1)[1].split("```", 1)[0])

    def check_report(self, expected_error=None):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.json"
            path.write_text(json.dumps(self.report), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/check_report.py"), str(path)],
                cwd=tmp, text=True, capture_output=True,
            )
        if expected_error is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(expected_error, result.stderr)

    def test_documented_example(self):
        self.check_report()

    def test_missing_records_do_not_decide_a_claim(self):
        claim = self.report["claims"][0]
        claim["evidence"] = []
        for status in ("supported", "contradicted", "unknown", "out_of_scope"):
            with self.subTest(status=status):
                claim["status"] = status
                self.check_report("evidence" if status in ("supported", "contradicted") else None)

    def test_duplicate_ids(self):
        self.report["claims"][1]["id"] = self.report["claims"][0]["id"]
        self.check_report("duplicates")

    def test_invalid_fields(self):
        claim = self.report["claims"][0]
        for field, invalid in (("status", "pass"), ("reason", " "), ("evidence", [""]), ("evidence", "file")):
            with self.subTest(field=field, value=invalid):
                original = claim[field]
                claim[field] = invalid
                self.check_report(field)
                claim[field] = original

    def test_empty_coverage(self):
        self.report["claims"] = []
        self.check_report("at least one claim")

"""Tests for the decision register, ignore list, lean mode, and score command."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "validators"))

from green_vibe import decisions as dec_mod
from green_vibe import report as report_mod
from green_vibe import rules as rules_mod
from green_vibe import audit as audit_mod


class TestDecisions(unittest.TestCase):
    def test_load_decisions_parses_accepted_and_todo(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write("# Header\n")
            f.write("NR-DATA-007  src/app.py  ACCEPTED  fixture\n")
            f.write("NR-BACK-001  src/app.py  TODO      dette\n")
            f.write("free prose line, ignored\n")
            f.write("NR-XXX  file  BADSTATUS  ignored\n")
            path = f.name
        try:
            d = dec_mod.load_decisions(Path(path))
            self.assertEqual(d[("NR-DATA-007", "src/app.py")], "ACCEPTED")
            self.assertEqual(d[("NR-BACK-001", "src/app.py")], "TODO")
            self.assertEqual(len(d), 2)
        finally:
            os.unlink(path)

    def test_load_decisions_missing_file(self):
        d = dec_mod.load_decisions(Path("/nonexistent/decisions.md"))
        self.assertEqual(d, {})

    def test_filter_findings_hides_accepted_only(self):
        decisions = {
            ("NR-A", "src/a.py"): "ACCEPTED",
            ("NR-B", "src/b.py"): "TODO",
        }
        findings = [
            {"rule": "NR-A", "path": "src/a.py", "line": 1},
            {"rule": "NR-B", "path": "src/b.py", "line": 2},
            {"rule": "NR-C", "path": "src/c.py", "line": 3},
        ]
        kept, hidden = dec_mod.filter_findings(findings, decisions)
        self.assertEqual(hidden, 1)
        self.assertEqual(len(kept), 2)
        self.assertNotIn(("NR-A", "src/a.py"), [(f["rule"], f["path"]) for f in kept])

    def test_filter_findings_matches_basename(self):
        decisions = {("NR-A", "a.py"): "ACCEPTED"}
        findings = [{"rule": "NR-A", "path": "src/sub/a.py", "line": 1}]
        kept, hidden = dec_mod.filter_findings(findings, decisions)
        self.assertEqual(hidden, 1)
        self.assertEqual(kept, [])


class TestIgnore(unittest.TestCase):
    def test_load_ignore_patterns(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("# comment\n")
            f.write("tests/fixtures/lang/\n")
            f.write("scripts/test-.*\\.sh$\n")
            path = f.name
        try:
            patterns = dec_mod.load_ignore_patterns(Path(path))
            self.assertEqual(len(patterns), 2)
            self.assertTrue(dec_mod.is_ignored("tests/fixtures/lang/rust_bad.rs", patterns))
            self.assertFalse(dec_mod.is_ignored("src/app.py", patterns))
            self.assertTrue(dec_mod.is_ignored("scripts/test-foo.sh", patterns))
        finally:
            os.unlink(path)

    def test_ignore_missing_file(self):
        patterns = dec_mod.load_ignore_patterns(Path("/nonexistent/ignore"))
        self.assertEqual(patterns, [])


class TestLeanMode(unittest.TestCase):
    def setUp(self):
        self._old = os.environ.get("GREEN_VIBE_LEAN")

    def tearDown(self):
        if self._old is None:
            os.environ.pop("GREEN_VIBE_LEAN", None)
        else:
            os.environ["GREEN_VIBE_LEAN"] = self._old

    def test_lean_off_by_default(self):
        os.environ.pop("GREEN_VIBE_LEAN", None)
        self.assertFalse(report_mod.lean_on("report"))
        self.assertFalse(report_mod.lean_on("audit"))

    def test_lean_report(self):
        os.environ["GREEN_VIBE_LEAN"] = "report"
        self.assertTrue(report_mod.lean_on("report"))
        self.assertFalse(report_mod.lean_on("audit"))

    def test_lean_all(self):
        os.environ["GREEN_VIBE_LEAN"] = "all"
        self.assertTrue(report_mod.lean_on("report"))
        self.assertTrue(report_mod.lean_on("audit"))

    def test_lean_one(self):
        os.environ["GREEN_VIBE_LEAN"] = "1"
        self.assertTrue(report_mod.lean_on("report"))

    def test_lean_comma_separated(self):
        os.environ["GREEN_VIBE_LEAN"] = "report, Audit"
        self.assertTrue(report_mod.lean_on("report"))
        self.assertTrue(report_mod.lean_on("audit"))

    def test_bilan_lean_summary(self):
        os.environ["GREEN_VIBE_LEAN"] = "report"
        results = [
            {"rule_id": "NR-A", "title": "A", "status": "verified", "evidence": [], "limitations": []},
            {"rule_id": "NR-B", "title": "B", "status": "failed", "evidence": ["x:1"], "limitations": []},
        ]
        out = report_mod.bilan(results, "test", "pedagogique")
        self.assertIn("mode économe", out)
        self.assertIn("2 règles", out)


class TestScore(unittest.TestCase):
    def test_score_on_fixture(self):
        """Score produces a density and weighted count on a known bad file."""
        root = Path(__file__).resolve().parents[2]
        rule_list = rules_mod.load_rules(root)
        by_id = {r["id"]: r for r in rule_list}
        fixture = root / "tests" / "fixtures" / "api_bad.py"
        findings = audit_mod.audit_files([str(fixture)], rule_list)
        self.assertGreater(len(findings), 0)
        # Weighted score should be positive
        weights = {"high": 3, "medium": 2, "low": 1}
        weighted = sum(weights.get(by_id[f["rule"]].get("priority", "low"), 1) for f in findings)
        self.assertGreater(weighted, 0)


class TestAuditWithIgnore(unittest.TestCase):
    def test_audit_files_respects_ignore_patterns(self):
        import re
        root = Path(__file__).resolve().parents[2]
        rule_list = rules_mod.load_rules(root)
        fixture_dir = root / "tests" / "fixtures"
        # Without ignore: finds something in lang/
        findings_all = audit_mod.audit_files([str(fixture_dir)], rule_list)
        lang_findings = [f for f in findings_all if "lang/" in f["path"]]
        self.assertGreater(len(lang_findings), 0)
        # With ignore: no lang/ findings
        patterns = [re.compile(r"lang/")]
        findings_filtered = audit_mod.audit_files(
            [str(fixture_dir)], rule_list, ignore_patterns=patterns
        )
        lang_filtered = [f for f in findings_filtered if "lang/" in f["path"]]
        self.assertEqual(len(lang_filtered), 0)


if __name__ == "__main__":
    unittest.main()

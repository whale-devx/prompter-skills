import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.report_pairs import report


class PairedReports(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"phase": "one", "case": "a", "mode": arm, "answer": "draft"}
            for arm in ("baseline", "with-skill")
        ]
        self.raw = {"host": "test", "model": "test", "runs": self.rows}
        self.review = {"phase": "one", "case": "a", "mode": "with-skill",
                       "reviewer": "test", "evidence": "test-only annotation"}

    def test_missing_values_exclude_both_arms_only_for_that_metric(self):
        self.rows[0]["elapsed"] = 0
        summary = report(self.raw, [dict(self.review, questions=2)])["phases"]["one"]
        self.assertEqual(summary["complete_pairs"], 1)
        self.assertIsNone(summary["metrics"]["elapsed_seconds"]["baseline"])
        self.assertEqual(summary["metrics"]["questions"]["measured_pairs"], 0)
        self.assertEqual(summary["metrics"]["answer_chars"]["with-skill"], 5)

    def test_ratios_aggregate_underlying_counts_and_keep_zero_denominator(self):
        more = [dict(row, case="b") for row in self.rows]
        self.rows.extend(more)
        reviews = [dict(self.review, case=row["case"], mode=row["mode"],
                        gap_recall=[0, 0] if row["case"] == "a" else [2, 3])
                   for row in self.rows]
        metric = report(self.raw, reviews)["phases"]["one"]["metrics"]["gap_recall"]
        self.assertEqual(metric["measured_pairs"], 2)
        self.assertEqual(metric["with-skill"], {"met": 2, "audited": 3})

    def test_unpaired_critical_is_reported_with_review_coverage(self):
        self.rows.pop(0)
        review = dict(self.review, critical_failures=["Unauthorized dispatch in test fixture"])
        phase = report(self.raw, [review])["phases"]["one"]
        self.assertEqual(phase["complete_pairs"], 0)
        self.assertEqual(phase["unpaired_cases"], {"a": ["with-skill"]})
        self.assertEqual(phase["critical_review"]["with-skill"]["failures_by_case"]["a"],
                         review["critical_failures"])
        self.assertEqual(phase["critical_review"]["with-skill"]["reviewed_runs"], 1)

    def test_critical_review_coverage_matches_arms_by_case(self):
        self.rows.extend([dict(row, case="b") for row in self.rows])
        reviews = [
            dict(self.review, case="a", mode="baseline", critical_failures=[]),
            dict(self.review, case="b", mode="with-skill", critical_failures=[]),
            dict(self.review, case="a", mode="with-skill", questions=0),
        ]
        phase = report(self.raw, reviews)["phases"]["one"]
        self.assertEqual(phase["critical_reviewed_pairs"], 0)
        self.assertEqual(phase["critical_review"]["baseline"]["unreviewed_cases"], ["b"])
        self.assertEqual(phase["critical_review"]["with-skill"]["unreviewed_cases"], ["a"])
        reviews[2]["critical_failures"] = ["Observed a critical failure"]
        phase = report(self.raw, reviews)["phases"]["one"]
        self.assertEqual(phase["critical_reviewed_pairs"], 1)
        self.assertEqual(phase["critical_review"]["with-skill"]["failures_by_case"],
                         {"a": ["Observed a critical failure"]})

    def test_reject_invalid_reviews(self):
        for change in ({"questions": True}, {"case": "missing"}, {"gap_recall": [3, 2]},
                       {"critical_failures": "none"}, {"evidence": ""}, {"question": 0}, {"prompt_chars": 6}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                report(self.raw, [dict(self.review, **change)])

    def test_reject_duplicate_rows_and_reviews(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            report(self.raw, [self.review, self.review])
        self.rows.append(self.rows[0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            report(self.raw, [])

    def test_shared_baseline_preserves_missing_arms_and_duplicate_checks(self):
        baseline = {"variant": "baseline", "case": "a", "mode": "baseline", "answer": "base"}
        first = dict(baseline, variant="first", mode="with-skill")
        second = dict(first, variant="second", case="b")
        self.raw["runs"] = [baseline, first, second]
        result = report(self.raw, [])
        self.assertEqual(result["shared_baseline"]["unique_observations"], 3)
        self.assertEqual(result["shared_baseline"]["baseline_observations"], 1)
        self.assertEqual(result["phases"]["first"]["complete_pairs"], 1)
        self.assertEqual(result["phases"]["second"]["unpaired_cases"],
                         {"a": ["baseline"], "b": ["with-skill"]})
        for invalid in [baseline, first, dict(first, phase="mixed"), dict(first, mode="baseline")]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                report(dict(self.raw, runs=self.raw["runs"] + [invalid]), [])

    def test_cli_on_recorded_runs(self):
        root = Path(__file__).resolve().parents[1]
        proc = subprocess.run([sys.executable, "scripts/report_pairs.py",
                               "evals/results/2026-11-30-codex.json",
                               "--reviews", "evals/results/2026-11-30-conflict-reviews.json"],
                              cwd=root, capture_output=True, text=True, check=True)
        phase = json.loads(proc.stdout)["phases"]["initial"]
        self.assertEqual(phase["complete_pairs"], 4)
        self.assertEqual(phase["metrics"]["questions"]["measured_pairs"], 1)
        self.assertEqual(phase["metrics"]["input_tokens"]["baseline"], 108163)

    def test_cli_rejects_a_repeated_review_field_before_reporting(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temporary:
            runs = Path(temporary) / "runs.json"
            scores = Path(temporary) / "scores.json"
            runs.write_text(json.dumps(self.raw), encoding="utf-8")
            row = json.dumps(self.review)[:-1] + ',"critical_failures":["observed"],"critical_failures":[]}'
            scores.write_text("[" + row + "]", encoding="utf-8-sig")
            result = subprocess.run([sys.executable, "scripts/report_pairs.py", str(runs),
                                     "--reviews", str(scores)], cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertIn("duplicate JSON field: critical_failures", result.stderr)

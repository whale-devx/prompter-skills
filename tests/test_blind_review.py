import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.blind_review import prepare, restore


ROOT = Path(__file__).resolve().parents[1]


class BlindReviewTests(unittest.TestCase):
    def setUp(self):
        self.file = ROOT / "evals/results/2026-11-30-astra.json"
        self.fixture = ROOT / "evals/cases.json"
        self.runs = json.loads(self.file.read_bytes())
        self.packet, self.key = prepare(self.runs, json.loads(self.fixture.read_bytes()),
                                        "attachment-followup")

    def test_packet_hides_labels_and_preserves_answers(self):
        self.assertEqual(len(self.packet), 4)
        for item in self.packet:
            self.assertEqual(set(item), {"id", "request", "criteria", "answer"})
            stage, case, arm = self.key["items"][item["id"]]
            original = next(r for r in self.runs["runs"] if
                            (r["phase"], r["case"], r["mode"]) == (stage, case, arm))
            self.assertEqual(item["answer"], original["answer"])

    def test_partial_review_keeps_missed_items_unassessed(self):
        item = self.packet[0]["id"]
        row = {"id": item, "reviewer": "unit test", "evidence": "test observation"}
        result = restore(self.runs, self.key, [row])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["mode"], self.key["items"][item][2])
        self.assertNotIn("critical_failures", result[0])
        for rows in ([row, row], [dict(row, id="unknown")], [dict(row, mode="baseline")]):
            with self.assertRaises(ValueError):
                restore(self.runs, self.key, rows)
        with self.assertRaisesRegex(ValueError, "different run"):
            restore(dict(self.runs, model="another model"), self.key, [row])

    def test_cli_preserves_existing_assignment(self):
        with tempfile.TemporaryDirectory() as parent:
            directory = Path(parent) / "assignment"
            cmd = [sys.executable, str(ROOT / "scripts/blind_review.py"), "prepare",
                   str(self.file), str(self.fixture), "attachment-followup", str(directory)]
            subprocess.run(cmd, check=True)
            key = (directory / "facilitator-key.json").read_bytes()
            again = subprocess.run(cmd, capture_output=True)
            self.assertEqual(again.returncode, 2)
            self.assertEqual((directory / "facilitator-key.json").read_bytes(), key)

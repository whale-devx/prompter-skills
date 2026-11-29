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

    def test_replayed_follow_up_uses_matching_history_and_criteria(self):
        runs = json.loads((ROOT / "evals/results/2026-11-30-database-handoff.json").read_bytes())
        fixtures = json.loads(self.fixture.read_bytes())
        fixture = next(c for c in fixtures if c["id"] == "research-01")
        packet, key = prepare(runs, fixtures, "database-handoff")
        by_arm = {r["mode"]: r for r in runs["runs"]}
        for item in packet:
            arm = key["items"][item["id"]][2]
            self.assertEqual(item["previous_answer"], by_arm[arm]["previous_answer"])
            self.assertEqual(item["request"], fixture["input"])
            self.assertEqual(item["follow_up"], fixture["follow_up"])
            self.assertEqual(item["criteria"], fixture["follow_up_criteria"])
            self.assertNotIn("mode", item)
        del runs["runs"][0]["previous_answer"]
        with self.assertRaisesRegex(ValueError, "differs between arms"):
            prepare(runs, fixtures, "database-handoff")

    def test_shared_baseline_packet_uses_only_requested_variant(self):
        runs = json.loads((ROOT / "evals/results/2026-11-30-direct-handoff.json").read_bytes())
        fixtures = json.loads((ROOT / "evals/2026-11-30-direct-handoff.json").read_bytes())
        packet, key = prepare(runs, fixtures, "minimal")
        self.assertEqual(len(packet), 6)
        for item in packet:
            phase, case, mode = key["items"][item["id"]]
            self.assertEqual(phase, "minimal")
            variant = "baseline" if mode == "baseline" else phase
            row = next(r for r in runs["runs"] if (r["case"], r["variant"]) == (case, variant))
            self.assertEqual(item["answer"], row["answer"])
        restored = restore(runs, key, [{"id": packet[0]["id"], "reviewer": "test",
                                       "evidence": "checked fixture"}])
        self.assertEqual(restored[0]["phase"], "minimal")

    def test_caption_packet_uses_the_request_seen_by_each_arm(self):
        runs = json.loads((ROOT / "evals/results/caption-editorial-choices.json").read_bytes())
        fixtures = json.loads((ROOT / "evals/caption-editorial-choices.json").read_bytes())
        for variant in ("previous", "candidate"):
            packet, key = prepare(runs, fixtures, variant)
            self.assertEqual(len(packet), 4)
            for item in packet:
                phase, case, arm = key["items"][item["id"]]
                observed_variant = "baseline" if arm == "baseline" else phase
                row = next(r for r in runs["runs"] if
                           (r["case"], r["variant"]) == (case, observed_variant))
                self.assertEqual((item["request"], item["answer"]), (row["input"], row["answer"]))
        fixtures[0]["input"] = fixtures[1]["input"]
        with self.assertRaisesRegex(ValueError, "fixture input differs"):
            prepare(runs, fixtures, "candidate")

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

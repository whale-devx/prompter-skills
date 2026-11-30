from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
ROOT = Path(__file__).resolve().parents[1]


class FixtureValidation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        for name in ("README.md", "LICENSE", "AGENTS.md", "ROADMAP.md"):
            shutil.copyfile(ROOT / name, self.repo / name)
        for name in ("skills", "docs", "scripts", "evals"):
            shutil.copytree(ROOT / name, self.repo / name)
        self.path = self.repo / "evals/cases.json"
        self.cases = json.loads(self.path.read_bytes())

    def reject(self, message):
        self.path.write_text(json.dumps(self.cases), encoding="utf8")
        run = subprocess.run([sys.executable, str(self.repo / "scripts/validate.py")], capture_output=True, text=True)
        self.assertEqual(run.returncode, 1, run.stdout)
        self.assertIn(message, run.stderr)

    def test_missing_packaged_license(self):
        (self.repo / "skills/prompter/LICENSE").unlink()
        self.reject("Missing skills/prompter/LICENSE")

    def test_changed_packaged_license(self):
        (self.repo / "skills/prompter/LICENSE").write_bytes(b"MIT")
        self.reject("Packaged LICENSE must match")

    def test_draft_coverage(self):
        self.cases = [case for case in self.cases if case["expected_status"] != "DRAFT"]
        self.reject("Missing core readiness/activation scenarios")

    def test_negative_control_must_skip_skill(self):
        case = next(case for case in self.cases if not case["should_trigger"])
        case["expected_status"] = "READY"
        self.reject("trigger expectation conflicts with expected_status")

    def test_positive_case_requires_behavior(self):
        case = next(case for case in self.cases if case["should_trigger"])
        case["expected_status"] = "NOT_TRIGGERED"
        self.reject("trigger expectation conflicts with expected_status")

    def test_follow_up_criteria_need_a_prompt(self):
        case = next(case for case in self.cases if "follow_up" in case)
        del case["follow_up"]
        self.reject("follow_up_criteria requires follow_up")

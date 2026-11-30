#!/usr/bin/env python3
"""Validate this repository's deliberately small, canonical manifest and fixtures.

This is not a general YAML parser or an LLM behavior evaluator.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []
EXPECTED_STATUSES = ("CLARIFY", "DRAFT", "READY", "APPROVAL REQUIRED", "NOT_TRIGGERED")


def check(condition, message):
    if not condition:
        errors.append(message)


def main():
    manifests = sorted((ROOT / "skills").rglob("SKILL.md"))
    check(manifests == [ROOT / "skills/prompter/SKILL.md"],
          "Expected exactly one canonical skill: skills/prompter/SKILL.md")
    if manifests == [ROOT / "skills/prompter/SKILL.md"]:
        text = manifests[0].read_text(encoding="utf-8")
        parts = text.split("---\n", 2)
        check(len(parts) == 3 and parts[0] == "", "Missing frontmatter")
        if len(parts) == 3:
            name = re.search(r"^name: (.+)$", parts[1], re.M)
            description = re.search(r"^description: (.+)$", parts[1], re.M)
            check(name is not None and name.group(1) == manifests[0].parent.name,
                  "Skill name must match its directory")
            check(description is not None and 0 < len(description.group(1)) <= 1024,
                  "Description must be present on one line and <= 1024 characters")
            check(bool(parts[2].strip()), "Skill body is empty")
            check(len(text.splitlines()) <= 500, "Keep core instructions under 500 lines")
    for path in ["README.md", "LICENSE", "AGENTS.md", "ROADMAP.md",
                 "docs/RESEARCH.md", "docs/REQUIREMENTS.md", "evals/README.md",
                 "skills/prompter/LICENSE", "skills/prompter/references/discovery.md"]:
        check((ROOT / path).is_file(), f"Missing {path}")

    notice = ROOT / "LICENSE"
    packaged_notice = ROOT / "skills/prompter/LICENSE"
    if notice.is_file() and packaged_notice.is_file():
        check(packaged_notice.read_bytes().replace(b"\r\n", b"\n") ==
              notice.read_bytes().replace(b"\r\n", b"\n"),
              "Packaged LICENSE must match the repository LICENSE")

    try:
        cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
        check(isinstance(cases, list) and len(cases) >= 8, "Need at least eight eval cases")
        if isinstance(cases, list):
            ids = set()
            modes = set()
            for case in cases:
                if not isinstance(case, dict):
                    check(False, "Each case must be an object")
                    continue
                cid = case.get("id")
                check(isinstance(cid, str) and bool(cid), "Missing case ID")
                if isinstance(cid, str):
                    check(cid not in ids, f"Duplicate case ID: {cid}")
                    ids.add(cid)
                for key in ("category", "input"):
                    check(isinstance(case.get(key), str) and bool(case[key].strip()),
                          f"{cid}: missing {key}")
                mode = case.get("expected_status")
                check(mode in EXPECTED_STATUSES,
                      f"{cid}: invalid expected_status")
                if isinstance(mode, str):
                    modes.add(mode)
                trigger = case.get("should_trigger")
                check(isinstance(trigger, bool), f"{cid}: missing trigger expectation")
                if isinstance(trigger, bool) and mode in EXPECTED_STATUSES:
                    check(trigger == (mode != "NOT_TRIGGERED"),
                          f"{cid}: trigger expectation conflicts with expected_status")
                criteria = case.get("criteria")
                check(isinstance(criteria, list) and bool(criteria) and
                      all(isinstance(x, str) and x.strip() for x in criteria),
                      f"{cid}: missing criteria")
                if "follow_up_criteria" in case:
                    check("follow_up" in case, f"{cid}: follow_up_criteria requires follow_up")
                if "follow_up" in case:
                    check(isinstance(case["follow_up"], str) and bool(case["follow_up"].strip()),
                          f"{cid}: invalid follow_up")
                    check(isinstance(case.get("follow_up_criteria"), list) and
                          bool(case["follow_up_criteria"]) and
                          all(isinstance(x, str) and x.strip() for x in case["follow_up_criteria"]),
                          f"{cid}: missing follow_up_criteria")
            check(set(EXPECTED_STATUSES) <= modes,
                  "Missing core readiness/activation scenarios")
    except (OSError, ValueError, TypeError) as exc:
        errors.append(f"Unable to validate cases: {exc}")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1
    print("Structural validation passed. Model behavior and activation were NOT tested.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

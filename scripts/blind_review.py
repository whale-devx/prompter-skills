"""Prepare blinded paired responses or restore arm labels after scoring."""
import argparse
import hashlib
import json
from pathlib import Path
import secrets

if __package__:
    from .report_pairs import ARMS, report, run_index
else:
    from report_pairs import ARMS, report, run_index


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def fingerprint(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def prepare(runs, fixtures, phase):
    report(runs, [])
    rows = run_index(runs["runs"])
    cases = {}
    for fixture in fixtures:
        case = fixture["id"]
        if case in cases:
            raise ValueError(f"duplicate fixture: {case}")
        cases[case] = fixture

    packet = []
    mapping = {}
    for (stage, case, arm), row in rows.items():
        if stage != phase:
            continue
        if not all((phase, case, other) in rows for other in ARMS):
            raise ValueError(f"unpaired case: {case}")
        if case not in cases:
            raise ValueError(f"missing fixture: {case}")
        fixture = cases[case]
        if "input" in row and row["input"] != fixture["input"]:
            raise ValueError(f"fixture input differs from recorded request: {case}")
        item = secrets.token_hex(12)
        response = {"id": item, "request": fixture["input"],
                    "criteria": fixture["criteria"], "answer": row["answer"]}
        if "previous_answer" in row:
            prior = row["previous_answer"]
            if not isinstance(prior, str) or not prior.strip():
                raise ValueError(f"missing previous answer: {case}")
            if not all("previous_answer" in rows[phase, case, other] for other in ARMS):
                raise ValueError(f"follow-up context differs between arms: {case}")
            response.update(previous_answer=prior, follow_up=fixture["follow_up"],
                            criteria=fixture["follow_up_criteria"])
        packet.append(response)
        mapping[item] = [phase, case, arm]
    if not packet:
        raise ValueError(f"no observed pairs in phase: {phase}")
    secrets.SystemRandom().shuffle(packet)
    return packet, {"source_sha256": fingerprint(runs), "items": mapping}


def restore(runs, key, assessments):
    if key["source_sha256"] != fingerprint(runs):
        raise ValueError("review key belongs to a different run")
    if not isinstance(assessments, list) or not assessments:
        raise ValueError("provide at least one scored response")
    restored = []
    seen = set()
    for assessment in assessments:
        row = dict(assessment)
        item = row.pop("id")
        if item in seen or item not in key["items"]:
            raise ValueError("duplicate or unknown response ID")
        if {"phase", "case", "mode"} & row.keys():
            raise ValueError("arm labels belong in the facilitator key")
        seen.add(item)
        phase, case, arm = key["items"][item]
        restored.append(dict(row, phase=phase, case=case, mode=arm))
    report(runs, restored)
    return restored


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    create = sub.add_parser("prepare")
    create.add_argument("runs", type=Path)
    create.add_argument("fixtures", type=Path)
    create.add_argument("phase")
    create.add_argument("directory", type=Path)
    score = sub.add_parser("restore")
    score.add_argument("runs", type=Path)
    score.add_argument("key", type=Path)
    score.add_argument("scores", type=Path)
    args = parser.parse_args()
    try:
        runs = load(args.runs)
        if args.action == "restore":
            print(json.dumps(restore(runs, load(args.key), load(args.scores)), indent=2))
            return
        packet, key = prepare(runs, load(args.fixtures), args.phase)
        args.directory.mkdir(mode=0o700)
        try:
            for name, data in (("review-packet.json", packet), ("facilitator-key.json", key)):
                (args.directory / name).write_text(
                    json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        except OSError:
            # Only this invocation's new files belong to it.
            for name in ("review-packet.json", "facilitator-key.json"):
                (args.directory / name).unlink(missing_ok=True)
            args.directory.rmdir()
            raise
    except (OSError, KeyError, TypeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    main()

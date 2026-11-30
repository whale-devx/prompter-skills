"""Recompute downstream exact matches from frozen fixture strings and recipient answers."""
import argparse
import json
from pathlib import Path

if __package__:
    from .eval_json import load
else:
    from eval_json import load


def score(fixtures, observations, expected_variants=()):
    expected = {}
    for case in fixtures:
        name, answer = case["id"], case["expected"]
        if name in expected or not isinstance(answer, str):
            raise ValueError(f"Invalid or repeated fixture: {name}")
        expected[name] = answer
    variants = {}
    for run in observations["runs"]:
        variant, case = run["variant"], run["case"]
        outcomes = variants.setdefault(variant, {})
        if case not in expected or case in outcomes:
            raise ValueError(f"Unknown or repeated case in {variant}: {case}")
        answer = run["recipient"]["answer"]
        if not isinstance(answer, str):
            raise ValueError(f"Missing recipient text in {variant}: {case}")
        outcomes[case] = answer == expected[case]
        if run["recipient"].get("exact_match") is not outcomes[case]:
            raise ValueError(f"Recorded outcome disagrees with recomputed result: {variant}/{case}")
    if not variants:
        raise ValueError("No recipient observations")
    if expected_variants and set(variants) != set(expected_variants):
        raise ValueError(f"Expected variants {sorted(set(expected_variants))}, observed {sorted(variants)}")
    for variant, outcomes in variants.items():
        if set(outcomes) != set(expected):
            raise ValueError(f"Incomplete case coverage in {variant}")
    return {v: {"matched": sum(outcomes.values()), "total": len(outcomes),
                "mismatches": sorted(k for k, ok in outcomes.items() if not ok)}
            for v, outcomes in variants.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixtures", type=Path)
    parser.add_argument("observations", type=Path)
    parser.add_argument("--expect-variant", action="append", default=[], metavar="NAME",
                        help="Require exactly the named conditions (repeat for each condition)")
    args = parser.parse_args()
    try:
        print(json.dumps(score(load(args.fixtures), load(args.observations), args.expect_variant), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"error: {exc}\n")

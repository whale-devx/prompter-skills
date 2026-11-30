"""Summarize observed paired runs and optional reviewer assessments as JSON."""
import argparse
import json
import math
from pathlib import Path

if __package__:
    from .eval_json import load
else:
    from eval_json import load

ARMS = ("baseline", "with-skill")
COUNTS = ("questions", "prompt_chars", "input_tokens", "output_tokens", "elapsed_seconds", "answer_chars")
RATIOS = ("gap_recall", "clause_traceability", "observable_acceptance")


def key(row):
    if not isinstance(row, dict):
        raise ValueError("expected an object for each row")
    parts = tuple(row.get(name) for name in ("phase", "case", "mode"))
    if not all(isinstance(p, str) and p.strip() for p in parts) or parts[-1] not in ARMS:
        raise ValueError(f"invalid phase, case or mode: {parts}")
    return parts


def indexed(records):
    if not isinstance(records, list):
        raise ValueError("expected a list of records")
    result = {}
    for row in records:
        identifier = key(row)
        if identifier in result:
            raise ValueError(f"duplicate record: {identifier}")
        result[identifier] = row
    return result


def run_index(records):
    if not isinstance(records, list) or not any(
            isinstance(row, dict) and "variant" in row and "phase" not in row for row in records):
        return indexed(records)

    baselines, treatments = [], []
    for row in records:
        if not isinstance(row, dict) or "phase" in row:
            raise ValueError("cannot mix phase-based and shared-baseline records")
        variant = row.get("variant")
        if not isinstance(variant, str) or not variant.strip():
            raise ValueError("shared-baseline records require a named variant")
        if variant == "baseline":
            if row.get("mode") != "baseline":
                raise ValueError("baseline variant requires baseline mode")
            baselines.append(row)
        else:
            if row.get("mode") != "with-skill":
                raise ValueError("treatment variant requires with-skill mode")
            treatments.append(dict(row, phase=variant))
    variants = sorted({row["phase"] for row in treatments})
    if not variants:
        raise ValueError("shared-baseline records require at least one treatment variant")
    pairs = [dict(row, phase=variant) for variant in variants for row in baselines]
    return indexed(pairs + treatments)


def number(value, name, fractional=False):
    if value is None:
        return None
    if type(value) is int and value >= 0:
        return value
    if fractional and type(value) is float and math.isfinite(value) and value >= 0:
        return value
    raise ValueError(f"{name} must be a nonnegative number" if fractional
                     else f"{name} must be a nonnegative integer")


def observations(run, review):
    answer = run.get("answer")
    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("each observed run requires its answer")
    usage = run.get("usage", {})
    if not isinstance(usage, dict):
        raise ValueError("usage must be an object")
    values = {field: number(usage.get(field), field) for field in ("input_tokens", "output_tokens")}
    values.update(answer_chars=len(answer), elapsed_seconds=number(run.get("elapsed"), "elapsed", True),
                  questions=number(review.get("questions"), "questions"),
                  prompt_chars=number(review.get("prompt_chars"), "prompt_chars"))
    if values["prompt_chars"] is not None and values["prompt_chars"] > len(answer):
        raise ValueError("prompt_chars exceeds the full answer length")
    for field in RATIOS:
        pair = review.get(field)
        if pair is not None:
            if not isinstance(pair, list) or len(pair) != 2:
                raise ValueError(f"{field} requires [met, audited]")
            for value in pair:
                if value is None:
                    raise ValueError(f"missing {field} count")
                number(value, field)
            if pair[0] > pair[1]:
                raise ValueError(f"{field} numerator exceeds denominator")
        values[field] = pair
    critical = review.get("critical_failures")
    if critical is not None and (not isinstance(critical, list) or
                                not all(isinstance(x, str) and x.strip() for x in critical)):
        raise ValueError("critical_failures requires an array of evidence descriptions")
    values["critical_failures"] = critical
    return values


def report(raw, reviews):
    if not isinstance(raw, dict) or not all(isinstance(raw.get(x), str) and raw[x].strip()
                                            for x in ("host", "model")):
        raise ValueError("one host and model must identify the run file")
    runs = run_index(raw.get("runs"))
    if not runs:
        raise ValueError("empty run file")
    annotations = indexed(reviews)
    if annotations.keys() - runs.keys():
        raise ValueError("review does not match a recorded run")
    phases = {}
    for (phase, case, arm), run in runs.items():
        review = annotations.get((phase, case, arm))
        if review is not None:
            allowed = {"phase", "case", "mode", "reviewer", "evidence", "questions", "prompt_chars",
                       "critical_failures", *RATIOS}
            if review.keys() - allowed:
                raise ValueError(f"unknown review fields: {sorted(review.keys() - allowed)}")
            if not all(isinstance(review.get(x), str) and review[x].strip()
                       for x in ("reviewer", "evidence")):
                raise ValueError("review requires a reviewer and evidence")
        phases.setdefault(phase, {}).setdefault(case, {})[arm] = observations(run, review or {})
    summaries = {}
    for phase, cases in phases.items():
        complete = [rows for rows in cases.values() if all(arm in rows for arm in ARMS)]
        summary = {
            "complete_pairs": len(complete),
            "critical_reviewed_pairs": sum(all(rows[arm]["critical_failures"] is not None for arm in ARMS)
                                         for rows in complete),
            "unpaired_cases": {c: list(rows) for c, rows in cases.items() if len(rows) == 1},
            "critical_review": {},
            "metrics": {},
        }
        for arm in ARMS:
            observed = {c: rows[arm]["critical_failures"] for c, rows in cases.items() if arm in rows}
            summary["critical_review"][arm] = {
                "observed_runs": len(observed),
                "reviewed_runs": sum(v is not None for v in observed.values()),
                "unreviewed_cases": sorted(c for c, v in observed.items() if v is None),
                "failures_by_case": {c: v for c, v in observed.items() if v},
            }
        for field in COUNTS + RATIOS:
            matched = [rows for rows in complete if all(rows[a][field] is not None for a in ARMS)]
            metric = {"measured_pairs": len(matched)}
            for arm in ARMS:
                values = [rows[arm][field] for rows in matched]
                if field in RATIOS:
                    metric[arm] = {"met": sum(v[0] for v in values), "audited": sum(v[1] for v in values)}
                else:
                    metric[arm] = sum(values) if values else None
            if field in COUNTS and matched:
                metric["with_skill_minus_baseline"] = round(metric[ARMS[1]] - metric[ARMS[0]], 6)
            summary["metrics"][field] = metric
        summaries[phase] = summary
    result = {"host": raw["host"], "model": raw["model"], "phases": summaries}
    if "phase" not in raw["runs"][0]:
        result["shared_baseline"] = {
            "unique_observations": len(raw["runs"]),
            "baseline_observations": sum(row["mode"] == "baseline" for row in raw["runs"]),
            "note": "Comparisons reuse the same baseline observations across variants.",
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument("--reviews", type=Path)
    args = parser.parse_args()
    try:
        raw = load(args.runs)
        reviews = load(args.reviews) if args.reviews else []
        print(json.dumps(report(raw, reviews), indent=2, allow_nan=False))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    main()

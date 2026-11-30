"""Load evaluation evidence without silently replacing repeated fields."""
import json


def unique_fields(pairs):
    fields = {}
    for name, value in pairs:
        if name in fields:
            raise ValueError(f"duplicate JSON field: {name}")
        fields[name] = value
    return fields


def load(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique_fields)

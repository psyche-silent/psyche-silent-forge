"""Bounded, deterministic planning for conditional payloads and exhaustive suites."""
import itertools
import math


def feasible_rows(op, names, values, maximum):
    exclusions = op.get("exclude", [])
    if not isinstance(exclusions, list):
        raise ValueError(f"{op['id']}: exclude must be a list")
    allowed = dict(zip(names, values))
    rules = []
    for rule in exclusions:
        if not isinstance(rule, dict) or not isinstance(rule.get("reason"), str) or not rule["reason"].strip():
            raise ValueError(f"{op['id']}: each exclusion needs a reason")
        match = rule.get("when")
        if not isinstance(match, dict) or not match or set(match) - set(names):
            raise ValueError(f"{op['id']}: invalid exclusion condition")
        for name, choices in match.items():
            if not isinstance(choices, list) or not choices or any(v not in allowed[name] for v in choices):
                raise ValueError(f"{op['id']}: invalid exclusion choices")
        rules.append([(names.index(k), v) for k, v in match.items()])
    if math.prod(map(len, values)) > maximum:
        raise ValueError(f"{op['id']}: conditional/exhaustive space exceeds {maximum}; split by payload branch")
    return [row for row in itertools.product(*values)
            if not any(all(row[i] in choices for i, choices in rule) for rule in rules)]


def row_pairs(row):
    return {(i, row[i], j, row[j]) for i, j in itertools.combinations(range(len(row)), 2)}

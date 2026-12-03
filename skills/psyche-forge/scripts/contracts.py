"""Validate ordered contract outcomes and reconcile UI actions with operations."""
import csv
import re
from pathlib import Path
from collections import defaultdict


def checked_rules(op, names, values):
    if "outcomes" not in op:
        return []
    rules = op["outcomes"]
    if not isinstance(rules, list) or not rules or not all(isinstance(r, dict) for r in rules):
        raise ValueError(f"{op['id']}: outcomes must be a nonempty ordered list")
    allowed = dict(zip(names, values))
    for pos, rule in enumerate(rules):
        match = rule.get("when")
        if not isinstance(match, dict) or set(match) - set(names):
            raise ValueError(f"{op['id']}: unknown outcome dimensions")
        if (not match) != (pos == len(rules) - 1):
            raise ValueError(f"{op['id']}: place exactly one fallback last")
        for key, options in match.items():
            if not isinstance(options, list) or not options or any(v not in allowed[key] for v in options):
                raise ValueError(f"{op['id']}: invalid choices for {key}")
        expected = rule.get("expected")
        if not isinstance(expected, dict) or any(
            not isinstance(expected.get(k), str) or not expected[k].strip()
            for k in ("result", "response", "effect", "ui")
        ):
            raise ValueError(f"{op['id']}: each outcome needs result, response, effect and ui")
    return rules


def expected_outcome(partitions, rules):
    for index, rule in enumerate(rules):
        if all(partitions[name] in choices for name, choices in rule["when"].items()):
            return index, rule["expected"]
    return None, "DEFINE_FROM_CONTRACT"


def reconcile(path, manifest, project=None):
    if not isinstance(manifest, dict) or not isinstance(manifest.get("operations"), list):
        raise ValueError("manifest must declare an operations list")
    operations = {}
    for op in manifest["operations"]:
        if not isinstance(op, dict):
            raise ValueError("each operation must be an object")
        oid = op["id"]
        consumers = op.get("consumers")
        if (not isinstance(oid, str) or not oid.strip() or oid in operations
                or not isinstance(consumers, list)
                or any(not isinstance(c, str) or not c.strip() for c in consumers)
                or len(consumers) != len(set(consumers))):
            raise ValueError("each operation needs a unique id and a list of distinct consumer action IDs")
        operations[oid] = op
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"route", "role", "state", "action_id", "handler_source", "network_operation",
                    "classification", "disposition", "expected_ui", "expected_server_effect"}
        if not required <= set(reader.fieldnames or ()):
            raise ValueError("missing inventory columns: " + ", ".join(sorted(required - set(reader.fieldnames or ()))))
        rows = list(reader)
    if not rows:
        raise ValueError("action inventory is empty")
    issues, observed, keys = [], defaultdict(set), set()
    root = Path(project).resolve(strict=True) if project is not None else None
    source_lengths = {}
    variants = defaultdict(set)
    for line, row in enumerate(rows, 2):
        row = {key: (value or "").strip() for key, value in row.items() if key is not None}
        aid, oid, kind = row["action_id"], row["network_operation"], row["disposition"]
        key = (row["route"], row["role"], row["state"], row.get("theme"), aid, oid)
        if root:
            pointer = re.fullmatch(r"(.+):([1-9][0-9]*)", row["handler_source"])
            if not pointer:
                issues.append(f"line {line}: use a project-relative handler_source path:line")
            else:
                rel = Path(pointer[1])
                target = (root / rel).resolve()
                if rel.is_absolute() or ".." in rel.parts or not target.is_relative_to(root):
                    issues.append(f"line {line}: source path leaves project")
                else:
                    if target not in source_lengths:
                        try:
                            if not target.is_file() or target.stat().st_size > 1048576:
                                raise ValueError("unreadable source")
                            source_lengths[target] = len(target.read_text(encoding="utf-8-sig").splitlines())
                        except (OSError, ValueError):
                            source_lengths[target] = 0
                    if int(pointer[2]) > source_lengths[target]:
                        issues.append(f"line {line}: handler source or line unavailable")
        if key in keys:
            issues.append(f"line {line}: duplicate action variant")
        keys.add(key)
        fields = required - {"network_operation"}
        if any(not row[k] for k in fields):
            issues.append(f"line {line}: incomplete action row")
        if row["classification"] not in {"observed", "inferred", "proposed"}:
            issues.append(f"line {line}: unknown classification")
        if kind == "server":
            if oid not in operations:
                issues.append(f"line {line}: missing or unknown operation")
            else:
                observed[oid].add(aid)
                variants[oid].add((aid, row["role"], row["state"]))
        elif kind == "local":
            if oid:
                issues.append(f"line {line}: local action has an operation")
        elif kind == "unresolved":
            issues.append(f"line {line}: unresolved action {aid}")
        else:
            issues.append(f"line {line}: unknown disposition")
    for oid, op in operations.items():
        declared = set(op["consumers"])
        if not declared and not str(op.get("internal_caller") or "").strip():
            issues.append(f"{oid}: no UI consumer or internal caller")
        required = op.get("required_variants", [])
        if not isinstance(required, list):
            raise ValueError(f"{oid}: required_variants must be an array")
        for variant in required:
            if not isinstance(variant, dict) or any(not isinstance(variant.get(k), str)
                    or not variant[k].strip() for k in ("action", "role", "state")):
                raise ValueError(f"{oid}: invalid required variant")
            key = (variant["action"], variant["role"], variant["state"])
            if key not in variants[oid]:
                issues.append(f"{oid}: missing required action/role/state {key}")
        for aid in sorted(observed[oid] - declared):
            issues.append(f"{oid}: add consumer {aid} to the manifest")
        for aid in sorted(declared - observed[oid]):
            issues.append(f"{oid}: missing inventory row for {aid}")
    return {"status": "MAPPING_INCOMPLETE" if issues else "DECLARED_MAPPINGS_COMPLETE",
            "action_variants": len(rows), "operations": len(operations), "issues": issues}

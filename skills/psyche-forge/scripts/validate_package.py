#!/usr/bin/env python3
"""Verify this repository's package contract without executing bundled applications."""
import json
import re
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[1]


def validate():
    errors = []
    entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    metadata = ""
    if entry.startswith("---\n") and "\n---\n" in entry[4:]:
        metadata = entry.split("\n---\n", 1)[0]
    name = re.search(r"^name: ([a-z0-9-]{1,64})$", metadata, re.M)
    description = re.search(r"^description: (.{1,1024})$", metadata, re.M)
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', metadata, re.M)
    if not name or name[1] != SKILL.name or not description or not version:
        errors.append("invalid skill name, description or semantic version")
    manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    controls = json.loads((SKILL / "assets/controls.json").read_text())
    if manifest.get("name") != SKILL.name or manifest.get("author", {}).get("name") != "psyche.silent":
        errors.append("plugin name or developer mismatch")
    if not version or manifest.get("version") != version[1] or controls.get("version") != version[1]:
        errors.append("release versions differ")
    for name, marker in [("README.md", "Version "), ("CHANGELOG.md", "## ")]:
        if version and marker + version[1] not in (ROOT / name).read_text():
            errors.append(f"release missing from {name}")
    for file in [ROOT / "LICENSE", SKILL / "assets/board-frontend/board.js"]:
        if not file.is_file():
            errors.append(f"missing {file.name}")
    for file in ROOT.rglob("*.md"):
        for href in re.findall(r"\]\(([^)\s]+)\)", file.read_text(encoding="utf-8")):
            if "://" in href or href.startswith("#"):
                continue
            dest = (file.parent / href.split("#", 1)[0]).resolve()
            if not dest.is_relative_to(ROOT) or not dest.exists():
                errors.append(f"broken link in {file.relative_to(ROOT)}: {href}")
    catalogue = controls["controls"]
    expected = [f"L{i:03}" for i in range(1, 521)] + [f"F{i:03}" for i in range(1, 41)]
    if [c["id"] for c in catalogue] != expected:
        errors.append("missing, reordered or duplicate controls")
    manual = (SKILL / "references/legacy-520.md").read_text()
    rows = re.findall(r"^- \*\*#(\d{3}) \[(P[012])\]\*\* (.+)$", manual, re.M)
    if rows != [(c["id"][1:], c["severity"], c["title"]) for c in catalogue[:520]]:
        errors.append("control catalogue differs from registry")
    for index in range(1, 21):
        matches = list((SKILL / "references").glob(f"{index:02}-*.md"))
        if len(matches) != 1 or f"references/{matches[0].name}" not in entry:
            errors.append(f"playbook {index} missing, duplicated or unreachable from entry")
    return errors


if __name__ == "__main__":
    try:
        errors = validate()
    except (ValueError, OSError, KeyError, IndexError, TypeError) as exc:
        errors = [f"invalid package: {exc}"]
    if errors:
        raise SystemExit("\n".join(errors))
    print("Package checks passed: versions, local links, 20 playbooks and 560 controls.")

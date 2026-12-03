import copy
import csv
import itertools
import json
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))
import forge
from contracts import reconcile
from discovery import inventory


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.manifest = forge.read(SKILL / "assets/endpoint-manifest.example.json")
        self.csv = SKILL / "assets/frontend-inventory.csv"
        self.project = SKILL / "assets/board-frontend"
        self.work = tempfile.TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.tmp = Path(self.work.name)

    def altered_csv(self, change):
        with self.csv.open() as f:
            reader = csv.DictReader(f)
            fields = reader.fieldnames
            rows = list(reader)
        path = self.tmp / "actions.csv"
        with path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fields)
            writer.writeheader()
            writer.writerows(change(rows))
        return path

    def test_original_pointers_and_maps(self):
        self.assertFalse(reconcile(self.csv, self.manifest, self.project)["issues"])

    def test_missing_guest_variant(self):
        path = self.altered_csv(lambda rows: [r for r in rows if (r["role"], r["action_id"]) != ("expired", "refresh-board")])
        self.assertTrue(any("missing required" in v for v in reconcile(path, self.manifest)["issues"]))

    def test_unresolved_action(self):
        path = self.altered_csv(lambda rows: [dict(r, disposition="unresolved") for r in rows])
        self.assertTrue(reconcile(path, self.manifest)["issues"])

    def test_missing_consumer(self):
        self.manifest["operations"][0]["consumers"].append("never-called")
        self.assertTrue(any("never-called" in v for v in reconcile(self.csv, self.manifest)["issues"]))

    def test_source_boundary(self):
        for pointer in ("../other:1", "absent.ts:1", "board.js:99999"):
            path = self.altered_csv(lambda rows: [dict(rows[0], handler_source=pointer), *rows[1:]])
            self.assertTrue(reconcile(path, self.manifest, self.project)["issues"])

    def test_duplicate_variant(self):
        path = self.altered_csv(lambda rows: [rows[0], *rows])
        self.assertTrue(reconcile(path, self.manifest)["issues"])

    def test_local_discovery_filters(self):
        (self.tmp / "app.tsx").write_text("const currentUser = useSession();\nfetch('/hidden-fixture');")
        (self.tmp / "external.ts").symlink_to(self.csv)
        (self.tmp / "node_modules").mkdir()
        (self.tmp / "node_modules/no.ts").write_text("fetch('ignored')")
        (self.tmp / ".env").write_text("local-fixture-only")
        report = inventory(self.tmp, limit=1)
        self.assertEqual(report["files_read"], 1)
        self.assertEqual(len(report["leads"]), 1)
        self.assertGreater(report["omitted_leads"], 0)
        self.assertTrue(report["gaps"])
        self.assertNotIn("hidden-fixture", json.dumps(report))

    def test_exhaustive_and_feasible_pairs(self):
        for op in self.manifest["operations"]:
            manifest = {"operations": [op]}
            dims = op["dimensions"]
            keys = [d["name"] for d in dims]
            tuples = itertools.product(*(d["values"] for d in dims))
            valid = [dict(zip(keys, v)) for v in tuples]
            def forbidden(row):
                return any(all(row[k] in vs for k, vs in rule["when"].items()) for rule in op.get("exclude", []))
            valid = [r for r in valid if not forbidden(r)]
            expected = {tuple(r[k] for k in keys) for r in valid}
            exhaustive = forge.plan(manifest, strategy="exhaustive")["operations"][0]["cases"]
            self.assertEqual(expected, {tuple(c["partitions"][k] for k in keys) for c in exhaustive})
            cases = forge.plan(manifest)["operations"][0]["cases"]
            self.assertTrue(all(not forbidden(c["partitions"]) for c in cases))
            for a, b in itertools.combinations(keys, 2):
                self.assertEqual({(r[a], r[b]) for r in valid},
                                 {(c["partitions"][a], c["partitions"][b]) for c in cases})
            self.assertTrue(all(isinstance(c["expected"], dict) for c in cases))

    def test_high_risk_survives_deduplication(self):
        op = self.manifest["operations"][0]
        op["high_risk"] = [{d["name"]: d["baseline"] for d in op["dimensions"]}]
        self.assertTrue(forge.plan({"operations": [op]})["operations"][0]["cases"][0]["high_risk"])

    def test_excluded_high_risk_fails(self):
        op = self.manifest["operations"][2]
        op["high_risk"][0]["body"] = "malformed"
        with self.assertRaisesRegex(ValueError, "excluded"):
            forge.plan({"operations": [op]})

    def test_shadowed_rule_needs_witness(self):
        op = self.manifest["operations"][0]
        op["outcomes"].insert(0, copy.deepcopy(op["outcomes"][0]))
        with self.assertRaisesRegex(ValueError, "witness"):
            forge.plan({"operations": [op]})

    def test_legacy_input_still_plans(self):
        for op in self.manifest["operations"]:
            del op["outcomes"]
        case = forge.plan(self.manifest)["operations"][0]["cases"][0]
        self.assertEqual(case["expected"], "DEFINE_FROM_CONTRACT")

    def test_local_auth_cannot_be_deferred_by_hand(self):
        ledger = forge.ledger("LOCAL")
        ledger.update(owner="fixture", scope="fixture")
        row = next(c for c in ledger["controls"] if c["id"] == "L089")
        row.update(status="DEFERRED", release_only=True, reason="fixture", next_action="recheck")
        self.assertIn("L089", forge.gate(ledger)["blocked"])

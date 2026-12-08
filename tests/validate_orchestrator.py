#!/usr/bin/env python3
"""Validate M1 policy schemas and deterministic routing fixtures."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
ORCH = ROOT / "orchestrator"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


class OrchestratorPolicyTests(unittest.TestCase):
    def validate_schema(self, data_path: Path, schema_path: Path):
        schema = load_json(schema_path)
        Draft202012Validator.check_schema(schema)
        errors = sorted(
            Draft202012Validator(schema).iter_errors(load_json(data_path)),
            key=lambda error: list(error.path),
        )
        self.assertEqual([], [error.message for error in errors])

    def test_all_policy_documents_match_schemas(self):
        pairs = [
            ("task-classification.json", "task-classification.schema.json"),
            ("skill-routing.json", "skill-routing.schema.json"),
            ("execution-policies.json", "execution-policies.schema.json"),
            ("evidence-policy.json", "evidence-policy.schema.json"),
        ]
        for data_name, schema_name in pairs:
            with self.subTest(policy=data_name):
                self.validate_schema(ORCH / data_name, ORCH / "schemas" / schema_name)

    def test_task_classes_are_unique_and_default_exists(self):
        policy = load_json(ORCH / "task-classification.json")
        ids = [item["id"] for item in policy["classes"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn(policy["defaultClass"], ids)

    def test_routing_references_known_skills_and_task_classes(self):
        routing = load_json(ORCH / "skill-routing.json")
        classification = load_json(ORCH / "task-classification.json")
        skill_ids = {item["id"] for item in routing["skills"]}
        task_ids = {item["id"] for item in classification["classes"]}
        for route in routing["routes"]:
            self.assertIn(route["taskClass"], task_ids)
            self.assertTrue(set(route["select"]).issubset(skill_ids))
            self.assertTrue(set(route["sequence"]).issubset(skill_ids))
            self.assertEqual(len(route["sequence"]), len(set(route["sequence"])))
        for rule in routing["compositionRules"]:
            self.assertTrue(set(rule["sequence"]).issubset(skill_ids))

    def test_routing_fixtures_match_expected_sequences(self):
        routing = load_json(ORCH / "skill-routing.json")
        fixtures = load_json(ROOT / "tests" / "orchestrator-routing-cases.json")
        routes = {item["taskClass"]: item for item in routing["routes"]}
        compositions = {
            "create_then_review": ["frontend-design", "impeccable"],
            "discover_then_implement": ["find-skills", "superpowers"],
            "engineering_with_new_ui": ["superpowers", "frontend-design"],
        }
        for case in fixtures["cases"]:
            with self.subTest(case=case["id"]):
                if "composition" in case:
                    actual = compositions[case["composition"]]
                else:
                    actual = routes[case["taskClass"]]["sequence"]
                self.assertEqual(case["expected"], actual)

    def test_context_route_is_explicitly_conditional(self):
        routing = load_json(ORCH / "skill-routing.json")
        route = next(item for item in routing["routes"] if item["taskClass"] == "project_context")
        self.assertIn("conditions", route)
        self.assertTrue(any("authorized" in condition.lower() for condition in route["conditions"]))

    def test_side_effect_classes_require_explicit_approval(self):
        policy = load_json(ORCH / "execution-policies.json")
        actions = {item["id"]: item for item in policy["actions"]}
        for action_id in (
            "modify_files", "install_or_update_software", "activate_hooks_or_plugins",
            "start_services_or_workers", "external_data_transfer", "publish_or_release",
            "delete_or_destructive_change",
        ):
            with self.subTest(action=action_id):
                self.assertIn("approval_required", actions[action_id]["approval"])

    def test_evidence_statuses_are_complete(self):
        policy = load_json(ORCH / "evidence-policy.json")
        self.assertEqual(
            {"PASS", "NEEDS_MORE_EVIDENCE", "FAILED", "BLOCKED"},
            set(policy["statuses"]),
        )
        self.assertEqual(set(policy["statuses"]), set(policy["statusMapping"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)

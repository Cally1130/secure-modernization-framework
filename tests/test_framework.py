import unittest
from modernize.policy import PolicyEngine, Principal, Resource
from modernize.audit import AuditTrail
from modernize.api import RecordService
from modernize.migration import plan_migration
from modernize.analysis import detect_auth_only_handlers
from modernize.ai import GovernedAssistant, DataPolicyViolation
from modernize.lifecycle import Check, release_gate
from modernize.ops import triage
from modernize.cli import demo


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.engine = PolicyEngine()
        self.resource = Resource("id", "clinic-a", "record")

    def test_deny_inactive(self):
        p = Principal("p", False, {"clinic-a": frozenset({"reader"})})
        self.assertFalse(self.engine.authorize(p, "read", self.resource).allowed)

    def test_deny_cross_tenant(self):
        p = Principal("p", True, {"clinic-b": frozenset({"editor"})})
        self.assertFalse(self.engine.authorize(p, "read", self.resource).allowed)

    def test_deny_wrong_role(self):
        p = Principal("p", True, {"clinic-a": frozenset({"reader"})})
        self.assertFalse(self.engine.authorize(p, "write", self.resource).allowed)
        self.assertTrue(self.engine.authorize(p, "read", self.resource).allowed)

    def test_api_audits_and_hides_fields(self):
        log = AuditTrail()
        svc = RecordService({"x": {"tenant": "clinic-a", "title": "ok", "secret": "never"},
                             "y": {"tenant": "clinic-b", "title": "no"}}, self.engine, log)
        p = Principal("p", True, {"clinic-a": frozenset({"reader"})})
        self.assertEqual(svc.read(p, "x").title, "ok")
        self.assertIsNone(svc.read(p, "y"))
        self.assertEqual([e.allowed for e in log.events], [True, False])
        self.assertNotIn("secret", svc.read(p, "x").__dict__)


class MigrationTests(unittest.TestCase):
    def test_merge_person_preserve_tenants(self):
        data = [dict(person_key="p", tenant="a", role="reader", legacy_account_id="1"),
                dict(person_key="p", tenant="b", role="editor", legacy_account_id="2")]
        result = plan_migration(data)
        self.assertEqual(result["persistent_identities"], 1)
        self.assertEqual(len(result["accounts"][0]["tenants"]), 2)
        self.assertTrue(result["ready_to_apply"])

    def test_bad_data_blocks_plan(self):
        result = plan_migration([dict(person_key="", tenant="x", role="reader", legacy_account_id="1")])
        self.assertFalse(result["ready_to_apply"])


class ToolTests(unittest.TestCase):
    def test_auth_only_detection(self):
        bad = "def read():\n    if is_authenticated():\n        return fetch()\n"
        good = "def read():\n    if is_authenticated() and authorize():\n        return fetch()\n"
        self.assertEqual(len(detect_auth_only_handlers(bad)), 1)
        self.assertEqual(len(detect_auth_only_handlers(good)), 0)

    def test_reject_secrets(self):
        with self.assertRaises(DataPolicyViolation):
            GovernedAssistant().review("api_key = 'abc123'")

    def test_human_gate(self):
        suggestion = GovernedAssistant().review("def f(): return 1")
        self.assertFalse(suggestion.approved)
        self.assertTrue(GovernedAssistant.approve(suggestion, reviewer="reviewer").approved)

    def test_release_fail_closed(self):
        result = release_gate([Check("unit", True)], {"unit", "security"})
        self.assertFalse(result["release_allowed"])
        self.assertEqual(result["missing"], ["security"])

    def test_ops_redaction(self):
        findings = triage(["403 denied for person@example.org bearer SECRET-TOKEN"])
        self.assertEqual(findings[0].owner, "security")
        self.assertNotIn("person@example.org", findings[0].summary)
        self.assertNotIn("SECRET-TOKEN", findings[0].summary)

    def test_demo(self):
        output = demo()
        self.assertIsNotNone(output["authorized_read"])
        self.assertIsNone(output["unauthorized_read"])
        self.assertFalse(output["release_gate"]["release_allowed"])
        self.assertGreater(len(output["review_findings"]), 0)


if __name__ == "__main__":
    unittest.main()

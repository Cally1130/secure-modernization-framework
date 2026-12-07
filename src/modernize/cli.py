"""Command-line demonstrations and artifact generation for a synthetic institution."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
from .policy import Principal, PolicyEngine
from .audit import AuditTrail
from .api import RecordService
from .migration import plan_migration
from .analysis import detect_auth_only_handlers
from .ai import GovernedAssistant
from .lifecycle import Check, release_gate
from .ops import triage


def demo() -> dict:
    trail = AuditTrail()
    svc = RecordService({"r1": {"tenant": "clinic-north", "title": "Demo request", "private": "not exposed"},
                         "r2": {"tenant": "agency-south", "title": "Demo application"}},
                        PolicyEngine(), trail)
    user = Principal("synthetic-user", True, {"clinic-north": frozenset({"reader"})})
    allowed = svc.read(user, "r1")
    denied = svc.read(user, "r2")
    code = Path(__file__).resolve().parents[2] / "examples" / "vulnerable_example.py"
    sample = code.read_text(encoding="utf-8") if code.exists() else "def x():\n if is_authenticated(): return read_record()"
    return {"authorized_read": asdict(allowed) if allowed else None,
            "unauthorized_read": denied, "audit": [asdict(e) for e in trail.events],
            "audit_coverage": trail.coverage({"read"}),
            "review_findings": detect_auth_only_handlers(sample),
            "offline_assistant": asdict(GovernedAssistant().review(sample)),
            "migration_plan": plan_migration([{"person_key": "synthetic-user", "tenant": "clinic-north", "role": "reader", "legacy_account_id": "old-1"},
                                              {"person_key": "synthetic-user", "tenant": "agency-south", "role": "editor", "legacy_account_id": "old-2"}]),
            "release_gate": release_gate([Check("tests", True), Check("security_review", True), Check("human_approval", False)],
                                          {"tests", "security_review", "human_approval"}),
            "ops_triage": [asdict(i) for i in triage(["403 authorization denied for clinic-north", "503 service timeout"])],
            "mode": "synthetic_offline_reference"}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Governance-first modernization reference CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="Run synthetic end-to-end reference example")
    scan = sub.add_parser("scan", help="Review Python source for a narrow auth-only heuristic")
    scan.add_argument("file", help="Local source file")
    mig = sub.add_parser("migration-plan", help="Create a non-mutating plan from synthetic JSON rows")
    mig.add_argument("file")
    op = sub.add_parser("triage", help="Classify local synthetic log lines")
    op.add_argument("file")
    args = parser.parse_args(argv)
    if args.command == "demo":
        data = demo()
    elif args.command == "scan":
        data = {"findings": detect_auth_only_handlers(Path(args.file).read_text(encoding="utf-8"))}
    elif args.command == "migration-plan":
        data = plan_migration(json.loads(Path(args.file).read_text(encoding="utf-8")))
    else:
        data = [asdict(i) for i in triage(Path(args.file).read_text(encoding="utf-8").splitlines())]
    print(json.dumps(data, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

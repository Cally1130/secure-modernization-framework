"""Deterministic, idempotent migration planning for synthetic institution records."""
from collections import defaultdict
from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class MigrationIssue:
    person_key: str
    field: str
    detail: str


def plan_migration(rows: list[dict]) -> dict:
    """Institution supplies its own canonical person key; no UC Davis identifiers required.

    Each input: {person_key, tenant, role, legacy_account_id}. Refuse missing IDs.
    This creates a plan only; it never mutates actual institutional databases.
    """
    people = defaultdict(lambda: defaultdict(set))
    issues: list[MigrationIssue] = []
    seen_legacy_ids: set[str] = set()
    for i, row in enumerate(rows):
        key = str(row.get("person_key", "")).strip()
        tenant = str(row.get("tenant", "")).strip()
        role = str(row.get("role", "")).strip()
        legacy_id = str(row.get("legacy_account_id", "")).strip()
        if not all((key, tenant, role, legacy_id)):
            issues.append(MigrationIssue(key or f"row_{i}", "required_fields", "missing value"))
            continue
        if legacy_id in seen_legacy_ids:
            issues.append(MigrationIssue(key, "legacy_account_id", "duplicate identifier"))
            continue
        seen_legacy_ids.add(legacy_id)
        people[key][tenant].add(role)
    accounts = [{"person_key": key, "tenants": [
        {"tenant": tenant, "roles": sorted(roles)}
        for tenant, roles in sorted(tenants.items())]}
        for key, tenants in sorted(people.items())]
    return {"legacy_rows": len(rows), "persistent_identities": len(accounts),
            "accounts": accounts, "issues": [asdict(i) for i in issues],
            "ready_to_apply": not issues}

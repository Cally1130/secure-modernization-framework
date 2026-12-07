"""Deliberately minimal DTO-based API handler; scope checked on every record read."""
from dataclasses import dataclass
from .policy import PolicyEngine, Principal, Resource
from .audit import AuditTrail


@dataclass(frozen=True)
class RecordDTO:
    id: str
    title: str
    tenant: str


class RecordService:
    def __init__(self, records: dict[str, dict], policy: PolicyEngine, audit: AuditTrail):
        self._records = records
        self.policy = policy
        self.audit = audit

    def read(self, principal: Principal, record_id: str) -> RecordDTO | None:
        item = self._records.get(record_id)
        if item is None:
            self.audit.record(actor=principal.subject, tenant="unknown", action="read",
                              resource_id=record_id, allowed=False, reason="not_found")
            return None
        resource = Resource(record_id, item["tenant"], "record")
        decision = self.policy.authorize(principal, "read", resource)
        self.audit.record(actor=principal.subject, tenant=item["tenant"], action="read",
                          resource_id=record_id, allowed=decision.allowed, reason=decision.reason)
        if not decision.allowed:
            return None
        # Explicit DTO allowlist: never serialize persistence entities or private fields.
        return RecordDTO(id=record_id, title=item["title"], tenant=item["tenant"])

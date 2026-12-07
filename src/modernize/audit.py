"""Structured redacted audit events; production backends should be tamper-resistant."""
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
import json


@dataclass(frozen=True)
class AuditEvent:
    timestamp: str
    actor: str
    tenant: str
    action: str
    resource_id: str
    allowed: bool
    reason: str


class AuditTrail:
    def __init__(self, path: str | Path | None = None):
        self.path = Path(path) if path else None
        self.events: list[AuditEvent] = []

    def record(self, *, actor: str, tenant: str, action: str,
               resource_id: str, allowed: bool, reason: str) -> AuditEvent:
        event = AuditEvent(datetime.now(timezone.utc).isoformat(), actor, tenant,
                           action, resource_id, allowed, reason)
        self.events.append(event)
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(asdict(event), sort_keys=True) + "\n")
        return event

    def coverage(self, required: set[str]) -> dict:
        observed = {e.action for e in self.events}
        return {"required": sorted(required), "observed": sorted(observed),
                "missing": sorted(required - observed),
                "complete": required <= observed}

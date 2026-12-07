"""Deny-by-default, record-scoped authorization with organization adapter boundary."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Principal:
    subject: str
    active: bool
    memberships: dict[str, frozenset[str]] = field(default_factory=dict)


@dataclass(frozen=True)
class Resource:
    resource_id: str
    tenant: str
    kind: str


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


class PolicyEngine:
    """Replace membership population with a trusted IAM/CRM adapter in each institution."""

    def __init__(self, permissions: dict[str, set[str]] | None = None):
        self.permissions = permissions or {
            "reader": {"read"}, "editor": {"read", "write"}, "auditor": {"audit"}
        }

    def authorize(self, principal: Principal, action: str, resource: Resource) -> Decision:
        if not principal.active:
            return Decision(False, "inactive_identity")
        if not principal.subject or not resource.tenant or not resource.resource_id:
            return Decision(False, "invalid_identity_or_resource")
        roles = principal.memberships.get(resource.tenant, frozenset())
        if not roles:
            return Decision(False, "no_tenant_membership")
        if not any(action in self.permissions.get(role, set()) for role in roles):
            return Decision(False, "insufficient_role")
        return Decision(True, "tenant_scoped_role_match")

# Architecture and adaptation guide

```text
Institution Identity Adapter (supply verified active identities + tenant roles)
                 |
             PolicyEngine --deny by default--> RecordService --> allowlisted DTO
                 |                            |
                 +----------------------------+--> AuditTrail / institutional sink adapter

Legacy person + tenant records --> migration planner (non-mutating, deterministic)
Local code --> governed offline review --> human approval --> tests --> release gate
Logs --> redacted specialist triage --> human incident responder
```

## How to adapt to a broader setting

- Hospital: `tenant` = clinic or organizational unit; user roles from the hospital IAM service. Never insert protected health information into demo tools.
- University: `tenant` = department; identity/role adapter from approved campus SSO/IAM. No UC Davis identifiers or integrations are included.
- Municipal agency: `tenant` = agency or program; use agency RBAC and retention requirements.
- Nonprofit: `tenant` = branch; map to existing identity-provider claims.

## Deployment requirements not supplied by this demonstration

OIDC/SAML verification; authenticated server endpoint; real tenant/row-level filtering; encryption and retention; access-control tests at the database boundary; tamper-resistant audit sink; secret manager; threat model; SBOM/dependency pinning; independent security review; disaster recovery; documented institutional governance approvals. The sample is **not** HIPAA-ready or production certified.

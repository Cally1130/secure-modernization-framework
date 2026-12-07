# Secure Modernization Framework (SMF)

**An original, institution-neutral reference project** for governance-first modernization, loosely informed by architectural research themes in Exhibits 9–12 and the proposed endeavor (Exhibit 7). It is **not** copied from UC Davis, not a direct implementation of the four paper models, not a clinical application, and not production-ready.

## What works today

- **Portable authorization**: deny-by-default, record- and tenant-scoped permissions; synthetic identity and role adapters.
- **Persistent identities / legacy consolidation**: deterministic non-mutating plan for merging old accounts under a stable person key while retaining memberships.
- **Audit visibility**: structured events and explicit coverage checker.
- **Data boundaries**: DTO allowlist rather than exposing persistence entities.
- **AI-assisted development concept**: offline code-analysis finding of a real-world *class* of mistake (authentication without authorization); reviewer approval gate and provider interface.
- **Lifecycle controls**: required validation gates and GitHub Actions CI.
- **Operations**: specialist incident routing and redacted bounded summaries.

## Quick start (Python 3.10+; no external runtime dependencies)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -e .
modernize demo
python -m unittest discover -s tests -v
```

## CLI workflows

```bash
modernize scan examples/vulnerable_example.py
modernize migration-plan examples/migration.json
modernize triage examples/operations.log
```

`demo` prints JSON with allowed and denied reads, audit events, offline review findings, migration plan, a blocked release because human approval is missing, and an operations triage report. All data are synthetic. No AI provider or credentials needed.

## Scope and relationship to publications

| Theme | Reference code | Paper relationship |
|---|---|---|
| Context-aware code assistance | `analysis.py`, `ai.py` | Exhibit 9: *conceptual only*, no LLM/CodeBERT model |
| Automated lifecycle validation | `lifecycle.py`, CI | Exhibit 10: conceptual subset, no full MLOps platform |
| Layered modular architecture | `api.py`, `policy.py`, `migration.py` | Exhibit 11: architectural analogy only |
| Operational triage | `ops.py` | Exhibit 12: deterministic analogue, not multi-agent AOI |

See [traceability](docs/RESEARCH_MAPPING.md), [architecture](docs/ARCHITECTURE.md), [security](docs/SECURITY.md) and [evaluation protocol](docs/EVALUATION.md).

## Adaptation to other organizations

The code defines generic `person_key`, `tenant`, `role`, `action`, `resource_id` identifiers; it has **no dependency on any institutional IAM/CRM, AuditLog, data model, or internal regulation**. Swap approved identity/audit/log adapters, define organization-specific role policies, test security and data classifications, and obtain necessary approvals. Do not ingest real clinical or employee data into this demonstration.

## Important limits

This is a runnable **research/engineering scaffold**, not a secure finished platform. It does not implement trained LLM models, proprietary AI endpoints, low-code visual authoring, operational AI agents, or actual integrations with commercial vulnerability scanners. Real use requires security architecture review and validated policy mappings. Do not present this new repository as pre-existing work or proof of NIW eligibility at any earlier date.

## License

MIT. Newly authored source and synthetic sample data only.

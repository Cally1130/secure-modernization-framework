# Research-to-reference-system traceability

This is a new, original *reference implementation* of broad architectural ideas, not a replication of the original experimental research models, not a deployment at UC Davis, and not evidence of third-party adoption. Original titles and descriptions are summarized from the petition's Exhibits 9–12. Full papers and implementation rights have not been independently verified.

| Exhibit | Described research | Implemented here | Not claimed |
|---|---|---|---|
| 9 | Hybrid LLM + CodeBERT context-aware code completion | `analysis.py` auth-only static heuristic; `ai.py` provider boundary and human approval | No CodeBERT, GPT-3.5 model, trained hybrid system, or research performance reproduction |
| 10 | LLM-assisted IDE, automated pipelines, data validation, monitoring | `lifecycle.py` explicit check gates, CI tests, `ai.py` reviewed suggestions | No MLOps feature store, drift detector, retraining, LLM IDE, or operational deployment |
| 11 | Five-layer low-code AI platform and modular hardware/software integration | Small decoupled modules for policy, API/DTO, migration, audit, ops | No low-code UI, real hardware, defect detection model, or reported study outcomes |
| 12 | Multi-agent AI operations with context compression, dynamic scheduling, and hierarchical memory | `ops.py` deterministic specialist routing, severity ordering and bounded/redacted summaries | No LLM agent orchestration, dynamic task scheduling algorithm, or measured MTTR improvement |

Additional independent endeavor objectives from Exhibit 7: centralized roles, audit intelligence, governed workflow and lifecycle, and legacy modernization. Their generic architectural counterparts appear in `policy.py`, `audit.py`, `migration.py`, `api.py`, `lifecycle.py`.

## Evidence distinction

A public commit timestamp proves that repository content existed by that date, **not** that it existed at the NIW filing date, had independent users, complied with institutional policy, or achieved clinical/organizational outcomes. Record demonstrations and evaluation results as they actually occur.

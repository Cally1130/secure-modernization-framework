# Repeatable evaluation protocol

All baseline claims require evidence. Do not substitute the UC Davis project metrics as results of this framework.

1. **Access isolation:** set up a user authorized for tenant A and records under tenants A/B; verify every read/write for tenant B is denied and audited.
2. **Identity deduplication:** feed synthetic duplicate records with stable person keys; check merged identity count, preserved tenant memberships, and exceptions requiring review.
3. **Audit traceability:** define required event types, execute a test matrix, and compare recorded events with expected events. Number of observed event types alone is insufficient.
4. **AI assistance:** on a labeled synthetic set, report finding precision, recall, human reviewer decisions, and false-positive rate. Heuristic results are not research-model results.
5. **Release controls:** simulate each required test failing; verify release gate denies. External Veracode scans require user-provided permitted CI integration.
6. **Operations:** record synthetic incident categories and triage time; do not claim an MTTR benefit without controlled comparison.
7. **Portability:** repeat with at least two independently authored adapters and configurations; record modifications and outcomes.

Store the run date, commit ID, dataset description, environment, test outcomes, and independent reviewer feedback in new reports. Never invent deployment or adoption metrics.

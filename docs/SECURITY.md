# Security and data boundaries

- Default offline: no external AI SDK, telemetry, proprietary source, personal identifiers, or external API keys.
- `GovernedAssistant` rejects simplistic secret patterns but cannot guarantee detection; use approved organizational DLP/secret scanners and manual review.
- `detect_auth_only_handlers` is a narrow demonstration heuristic with false positives/negatives. It cannot replace SAST/DAST, Veracode, penetration tests, or a threat model.
- `PolicyEngine` makes authorization decisions only on trusted identity memberships supplied to it. Real integrations MUST verify signed identity claims, membership freshness, and server-side scope.
- Audit events may themselves be sensitive. Use institution-approved encrypted, immutable, access-controlled sinks in production.
- The provided sample avoids network connectivity and institutional systems. No claim is made that it satisfies UC Davis regulations or other particular regulatory mandates.
- Any employer work artifacts require written permission prior to public disclosure. This repository contains newly authored synthetic examples only.

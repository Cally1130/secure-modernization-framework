"""Small deterministic operations-triage pattern inspired by specialist-agent design.

Not the AOI algorithm, LLM context compression, or dynamic agent scheduling from Exhibit 12.
"""
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Incident:
    category: str
    severity: int
    summary: str
    owner: str


def triage(log_lines: list[str]) -> list[Incident]:
    results = []
    for line in log_lines:
        # Redact email-looking strings and bearer tokens before compacting context.
        clean = re.sub(r"[\w.+-]+@[\w.-]+", "[REDACTED_EMAIL]", line)
        clean = re.sub(r"(?i)bearer\s+[^\s]+", "Bearer [REDACTED]", clean)
        if "403" in clean or "authorization" in clean.lower():
            results.append(Incident("access", 3, clean[:160], "security"))
        elif "timeout" in clean.lower() or "503" in clean:
            results.append(Incident("availability", 2, clean[:160], "operations"))
        elif "error" in clean.lower():
            results.append(Incident("general", 1, clean[:160], "developer"))
    return sorted(results, key=lambda x: -x.severity)

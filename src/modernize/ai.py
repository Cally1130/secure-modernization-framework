"""Governed AI-assistance interface; offline provider, human approval and redaction gates."""
from dataclasses import dataclass
import re

SENSITIVE = [re.compile(r"(?i)(?:api[_-]?key|password|secret|token)\s*[:=]\s*['\"]?[^\s'\"]+"),
             re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")]


class DataPolicyViolation(ValueError):
    pass


@dataclass(frozen=True)
class Suggestion:
    summary: str
    approved: bool = False


class OfflineReviewer:
    """No network requests or AI inference. Swap adapter only after a data review."""
    def suggest(self, code: str) -> Suggestion:
        from .analysis import detect_auth_only_handlers
        findings = detect_auth_only_handlers(code)
        if findings:
            return Suggestion("Review authorization beyond login for each tenant-scoped resource")
        return Suggestion("No supported heuristic finding; manual review is still required")


class GovernedAssistant:
    def __init__(self, provider=None):
        self.provider = provider or OfflineReviewer()

    def review(self, source: str) -> Suggestion:
        if any(pattern.search(source) for pattern in SENSITIVE):
            raise DataPolicyViolation("Potential secret in input; review locally and redact")
        return self.provider.suggest(source)

    @staticmethod
    def approve(suggestion: Suggestion, *, reviewer: str) -> Suggestion:
        if not reviewer.strip():
            raise ValueError("Named human reviewer required")
        return Suggestion(suggestion.summary, approved=True)

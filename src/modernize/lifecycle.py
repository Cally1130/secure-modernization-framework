"""Pluggable verification gate: deny release when any required check fails."""
from dataclasses import dataclass
from collections.abc import Callable


@dataclass(frozen=True)
class Check:
    name: str
    passed: bool
    detail: str = ""


def release_gate(checks: list[Check], required: set[str]) -> dict:
    by_name = {c.name: c for c in checks}
    missing = sorted(required - by_name.keys())
    failed = sorted(name for name in required if name in by_name and not by_name[name].passed)
    return {"release_allowed": not (missing or failed), "missing": missing,
            "failed": failed, "checked": sorted(by_name)}


def run_checks(checks: dict[str, Callable[[], bool]]) -> list[Check]:
    results = []
    for name, fn in checks.items():
        try:
            results.append(Check(name, bool(fn())))
        except Exception as exc:
            results.append(Check(name, False, f"exception: {type(exc).__name__}"))
    return results

"""Offline AST-based analysis demonstrating an authorization vulnerability pattern.

This intentionally narrow heuristic is *not* a complete security scanner.
It targets Python examples and produces review findings, not proven exploits.
"""
import ast
from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class Finding:
    function: str
    line: int
    rule: str
    message: str


def detect_auth_only_handlers(code: str) -> list[dict]:
    root = ast.parse(code)
    results = []
    for node in ast.walk(root):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        called = set()
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                func = child.func
                if isinstance(func, ast.Name):
                    called.add(func.id)
                elif isinstance(func, ast.Attribute):
                    called.add(func.attr)
        if "is_authenticated" in called and "authorize" not in called:
            results.append(asdict(Finding(node.name, node.lineno, "AUTH_ONLY",
                "Authentication found without an explicit authorize() call; review tenant scope.")))
    return results

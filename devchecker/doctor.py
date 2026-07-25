"""`devchecker --doctor`: rule-based analysis of the environment.

Looks for common broken combos (e.g. PHP without Composer, Node without npm)
and produces a simple health score alongside plain-language recommendations.
"""

from __future__ import annotations

from dataclasses import dataclass

from devchecker.checker import ToolResult


@dataclass
class DoctorFinding:
    severity: str  # "warning" | "info"
    message: str


# Each rule: (condition-tool-key, required-tool-key, message-if-broken)
_COMBO_RULES: list[tuple[str, str, str]] = [
    ("php", "composer", "PHP is installed but Composer is missing — most PHP/Laravel projects need it."),
    ("nodejs", "npm", "Node.js is installed but npm is missing — check your Node.js install."),
    ("docker", "docker-compose", "Docker is installed but Docker Compose is missing — many projects rely on it."),
    ("rust", "cargo", "Rust is installed but Cargo is missing — check your Rust install."),
    ("ruby", "gem", "Ruby is installed but RubyGems is missing — check your Ruby install."),
]


def _find(results: list[ToolResult], key: str) -> ToolResult | None:
    for r in results:
        if r.key == key:
            return r
    return None


def run_doctor(results: list[ToolResult]) -> tuple[int, list[DoctorFinding]]:
    """Returns (health_score 0-100, findings)."""
    findings: list[DoctorFinding] = []

    for present_key, required_key, message in _COMBO_RULES:
        present = _find(results, present_key)
        required = _find(results, required_key)
        if present and present.installed and required and not required.installed:
            findings.append(DoctorFinding("warning", message))

    required_tools = [r for r in results if r.required]
    missing_required = [r for r in required_tools if not r.installed]
    for tool in missing_required:
        findings.append(
            DoctorFinding("warning", f"{tool.name} is not installed but is commonly needed.")
        )

    total = len(results)
    installed = sum(1 for r in results if r.installed)
    base_score = round((installed / total) * 100) if total else 0
    # Penalize broken combos a bit more heavily than plain "missing optional tool".
    penalty = min(30, len(findings) * 5)
    score = max(0, base_score - penalty // 2) if findings else base_score

    if not findings:
        findings.append(DoctorFinding("info", "No broken tool combinations detected."))

    return score, findings

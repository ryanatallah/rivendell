"""Shared validation-report primitives used by both the program validator
(validate.py) and the layout-geometry validator (layout.py).

Severity model: errors fail the build (non-zero exit); warnings surface but
pass (design-intent drift is expected during iteration)."""

from __future__ import annotations

from dataclasses import dataclass, field

from rich.console import Console

_ICONS = {"ok": "[green]✓[/]", "warn": "[yellow]![/]", "error": "[red]✗[/]"}


@dataclass
class Finding:
    severity: str  # "error" | "warn" | "ok"
    check: str
    message: str


@dataclass
class ValidationReport:
    subject: str
    findings: list[Finding] = field(default_factory=list)

    def add(self, severity: str, check: str, message: str) -> None:
        self.findings.append(Finding(severity, check, message))

    def extend(self, findings: list[Finding]) -> None:
        self.findings.extend(findings)

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "error"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "warn"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def print(
        self, console: Console, *, title: str = "validate", pass_note: str = "all checks clean"
    ) -> None:
        console.rule(f"[bold]{title}[/] {self.subject}")
        for f in self.findings:
            console.print(f"{_ICONS.get(f.severity, '?')} [dim]{f.check}[/] — {f.message}")
        console.print()
        if self.ok and not self.warnings:
            console.print(f"[bold green]PASS[/] — {pass_note}.")
        elif self.ok:
            console.print(
                f"[bold yellow]PASS with {len(self.warnings)} warning(s)[/] — "
                f"{pass_note}; review warnings above."
            )
        else:
            console.print(
                f"[bold red]FAIL[/] — {len(self.errors)} error(s), {len(self.warnings)} warning(s)."
            )

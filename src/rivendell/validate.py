"""Program-conformance validation: does the structured data hang together and
match the spec's stated intent?

Two layers:
  1. Schema validation (in loader.py) — types, required fields, no stray keys.
  2. Conformance checks (here) — cross-file invariants and spec intent:
       - every room sits on a declared level
       - per-level room areas reconcile to the level area target (tolerance)
       - total conditioned GFA lands in the constraints envelope
       - bedroom count and bath tally match §1B / §13
       - adjacency references resolve to a known room or a known exterior

Errors fail the build (exit 1); warnings are surfaced but pass (design-intent
drift is expected this early). This is the "test suite" for a house.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from rich.console import Console

from .loader import Project, ProjectLoadError, load_project

# Area reconciliation: warn when a level's summed room area drifts past this
# fraction of the level's stated target. Design-intent, so a warning not an error.
AREA_TOLERANCE = 0.05

# Spec-stated expectations to check against.
EXPECTED_BEDROOMS = 4  # §1B [CONFIRMED] 4 total
EXPECTED_FULL_BATHS = 4  # §13
EXPECTED_HALF_BATHS = 1  # §13 (powder)

# Non-room targets an adjacency may legitimately reference.
ALLOWED_EXTERNALS = {
    "loggia",
    "garden",
    "backyard",
    "walkout",
    "light well",
    "light wells",
    "garage",
    "breezeway",
    "driveway",
    "outdoors",
    "exterior",
    "street",
    "powerwall",
}


@dataclass
class Finding:
    severity: str  # "error" | "warn" | "ok"
    check: str
    message: str


@dataclass
class ValidationReport:
    project: str
    findings: list[Finding] = field(default_factory=list)

    def add(self, severity: str, check: str, message: str) -> None:
        self.findings.append(Finding(severity, check, message))

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "error"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "warn"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def print(self, console: Console) -> None:
        icons = {"ok": "[green]✓[/]", "warn": "[yellow]![/]", "error": "[red]✗[/]"}
        console.rule(f"[bold]validate[/] {self.project}")
        for f in self.findings:
            console.print(f"{icons.get(f.severity, '?')} [dim]{f.check}[/] — {f.message}")
        console.print()
        if self.ok and not self.warnings:
            console.print(
                "[bold green]PASS[/] — program-level checks clean "
                "(schema, counts, area reconciliation)."
            )
        elif self.ok:
            console.print(
                f"[bold yellow]PASS with {len(self.warnings)} warning(s)[/] — "
                "program-level checks clean; review drift above."
            )
        else:
            console.print(
                f"[bold red]FAIL[/] — {len(self.errors)} error(s), {len(self.warnings)} warning(s)."
            )


def _check_levels(report: ValidationReport, proj: Project) -> None:
    level_names = proj.levels.names
    bad = sorted({r.level for r in proj.program.rooms if r.level not in level_names})
    if bad:
        report.add(
            "error",
            "level-integrity",
            f"rooms reference undeclared level(s): {bad}; declared: {sorted(level_names)}",
        )
    else:
        report.add(
            "ok", "level-integrity", f"all rooms sit on declared levels {sorted(level_names)}"
        )


def _drift_finding(check: str, label: str, value: float, target: float | None) -> Finding:
    """One area-vs-target comparison. Distinguishes an unspecified target (None)
    from an explicit 0 target (which can't be a denominator) — `if not target`
    would silently conflate the two."""
    summary = f"{label} Σ {value:,.0f} SF vs target"
    if target is None:
        return Finding("warn", check, f"{label}: no area target to check against")
    if target == 0:
        return Finding("ok" if value == 0 else "warn", check, f"{summary} 0 SF")
    drift = (value - target) / target
    sev = "warn" if abs(drift) > AREA_TOLERANCE else "ok"
    return Finding(sev, check, f"{summary} {target:,.0f} SF ({drift:+.1%})")


def _check_areas(report: ValidationReport, proj: Project) -> None:
    for lvl in proj.levels.levels:
        rooms_sum = proj.program.level_target_sf(lvl.name)
        f = _drift_finding(
            "area-reconcile", f"{lvl.name}: rooms", rooms_sum, lvl.conditioned_area_target_sf
        )
        report.findings.append(f)

    # Whole-house GFA against the constraints envelope (a hard range) + soft target.
    total = proj.program.total_target_sf
    c = proj.constraints
    if c.gfa_range_sf:
        lo, hi = c.gfa_range_sf
        sev = "ok" if lo <= total <= hi else "warn"
        report.add(
            sev,
            "gfa-envelope",
            f"total program Σ {total:,.0f} SF vs envelope {lo:,.0f}–{hi:,.0f} SF",
        )
    if c.conditioned_gfa_target_sf is not None:
        report.findings.append(
            _drift_finding("gfa-target", "total program", total, c.conditioned_gfa_target_sf)
        )


def _check_counts(report: ValidationReport, proj: Project) -> None:
    beds = proj.program.bedroom_count
    report.add(
        "ok" if beds == EXPECTED_BEDROOMS else "warn",
        "bedroom-count",
        f"{beds} bedrooms (spec §1B confirms {EXPECTED_BEDROOMS})",
    )
    full = proj.program.full_bath_count
    half = proj.program.half_bath_count
    ok = full == EXPECTED_FULL_BATHS and half == EXPECTED_HALF_BATHS
    report.add(
        "ok" if ok else "warn",
        "bath-tally",
        f"{full} full + {half} half (spec §13 expects "
        f"{EXPECTED_FULL_BATHS} full + {EXPECTED_HALF_BATHS} half = 4.5)",
    )


def _check_names(report: ValidationReport, proj: Project) -> None:
    names = proj.program.names()
    dupes = sorted(n for n, c in Counter(names).items() if c > 1)
    if dupes:
        report.add("error", "name-uniqueness", f"duplicate room names: {dupes}")
    else:
        report.add("ok", "name-uniqueness", f"{len(names)} room names unique")

    known = {n.lower() for n in names} | ALLOWED_EXTERNALS
    unresolved: list[str] = []
    for r in proj.program.rooms:
        for adj in r.adjacencies:
            if adj.lower() not in known:
                unresolved.append(f"{r.name} → '{adj}'")
    if unresolved:
        report.add(
            "warn",
            "adjacency-resolve",
            "adjacency targets not matching a room or known exterior: " + "; ".join(unresolved),
        )
    else:
        report.add("ok", "adjacency-resolve", "all adjacency references resolve")


def validate_project(path: Path) -> ValidationReport:
    """Load + schema-validate + conformance-check the project at `path`."""
    report = ValidationReport(project=path.name)
    try:
        proj = load_project(path)
    except ProjectLoadError as exc:
        report.add("error", "schema", str(exc))
        return report

    report.add("ok", "schema", "all 5 spec files load and validate against the schema")
    _check_levels(report, proj)
    _check_areas(report, proj)
    _check_counts(report, proj)
    _check_names(report, proj)
    return report

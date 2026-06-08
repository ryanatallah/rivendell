"""Load a layout, build shapely geometry, and validate placement against the program.

Geometry invariants (the "tests" for a floor plan):
  - every program room is placed exactly once; no layout room is unknown to the program
  - layout level names match the project's levels
  - rooms on a level do not overlap (hard error)
  - rooms fit inside that level's envelope (hard error)
  - each placed room's area is within tolerance of its program target (warn)
  - envelope coverage is reported (gaps = walls + unmodeled circulation; warn if large)
"""

from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import ValidationError
from shapely.geometry import box as shp_box
from shapely.geometry.base import BaseGeometry
from shapely.ops import unary_union

from .loader import Project, ProjectLoadError
from .report import ValidationReport
from .schema.layout_models import Box, Layout, LayoutRoom, LevelLayout

# A placed room may drift further from its target than the program tolerance —
# hand-authored rectangles are coarse. Overlap epsilon guards float noise.
AREA_TOLERANCE = 0.10
OVERLAP_EPS_SF = 0.01
# Warn if modeled rooms cover less than this fraction of the envelope (big gaps
# usually mean a room was forgotten, not just wall thickness).
MIN_COVERAGE = 0.80

LAYOUT_PASS_NOTE = "layout geometry is buildable (no overlaps, all rooms placed within envelope)"


# --- geometry helpers ---------------------------------------------------------


def _boxes_polygon(boxes: list[Box]) -> BaseGeometry:
    return unary_union([shp_box(b.x, b.y, b.x + b.w, b.y + b.h) for b in boxes])


def room_polygon(room: LayoutRoom) -> BaseGeometry:
    return _boxes_polygon(room.boxes)


def envelope_polygon(level: LevelLayout) -> BaseGeometry:
    return _boxes_polygon(level.envelope)


def room_area(room: LayoutRoom) -> float:
    return room_polygon(room).area


# --- loading ------------------------------------------------------------------


def load_layout(variant_dir: Path) -> Layout:
    """Load + schema-validate `<variant_dir>/layout.yaml`."""
    path = variant_dir / "layout.yaml"
    if not path.is_file():
        raise ProjectLoadError(f"missing layout: {path}")
    raw = yaml.safe_load(path.read_text())
    if not isinstance(raw, dict):
        raise ProjectLoadError(f"{path} must be a YAML mapping")
    try:
        return Layout.model_validate(raw)
    except ValidationError as exc:
        raise ProjectLoadError(f"{path.name} failed schema validation:\n{exc}") from exc


# --- validation ---------------------------------------------------------------


def _check_membership(report: ValidationReport, proj: Project, layout: Layout) -> None:
    """Layout levels ⊆ project levels; placed rooms == program rooms, per level."""
    project_levels = proj.levels.names
    layout_levels = {lvl.level for lvl in layout.levels}
    unknown_levels = sorted(layout_levels - project_levels)
    if unknown_levels:
        report.add("error", "layout-levels", f"layout references unknown levels: {unknown_levels}")
    else:
        report.add(
            "ok", "layout-levels", f"layout levels ⊆ project levels {sorted(project_levels)}"
        )

    program_by_level: dict[str, set[str]] = {}
    for r in proj.program.rooms:
        program_by_level.setdefault(r.level, set()).add(r.name)

    for lvl in layout.levels:
        want = program_by_level.get(lvl.level, set())
        have = {rm.name for rm in lvl.rooms}
        missing = sorted(want - have)
        extra = sorted(have - want)
        if missing:
            report.add("error", "rooms-placed", f"{lvl.level}: program rooms not placed: {missing}")
        if extra:
            report.add(
                "error", "rooms-placed", f"{lvl.level}: layout rooms not in program: {extra}"
            )
        if not missing and not extra:
            report.add("ok", "rooms-placed", f"{lvl.level}: all {len(want)} program rooms placed")


def _check_geometry(report: ValidationReport, proj: Project, layout: Layout) -> None:
    target_by_name = {r.name: r.target_sf for r in proj.program.rooms}

    for lvl in layout.levels:
        env = envelope_polygon(lvl)
        polys = {rm.name: room_polygon(rm) for rm in lvl.rooms}

        # Overlaps (every unordered pair once).
        names = list(polys)
        overlaps: list[str] = []
        for i, a in enumerate(names):
            for b in names[i + 1 :]:
                inter = polys[a].intersection(polys[b]).area
                if inter > OVERLAP_EPS_SF:
                    overlaps.append(f"{a}∩{b}={inter:,.0f} SF")
        if overlaps:
            report.add("error", "overlaps", f"{lvl.level}: room overlaps: {'; '.join(overlaps)}")
        else:
            report.add("ok", "overlaps", f"{lvl.level}: no room overlaps")

        # Rooms outside the envelope.
        outside = []
        for name, poly in polys.items():
            spill = poly.difference(env).area
            if spill > OVERLAP_EPS_SF:
                outside.append(f"{name} ({spill:,.0f} SF out)")
        if outside:
            report.add(
                "error", "envelope-fit", f"{lvl.level}: rooms spill outside envelope: {outside}"
            )
        else:
            report.add("ok", "envelope-fit", f"{lvl.level}: all rooms inside envelope")

        # Per-room placed-area vs program target (warn-level drift).
        drifted = []
        for name, poly in polys.items():
            target = target_by_name.get(name)
            if not target:
                continue
            drift = (poly.area - target) / target
            if abs(drift) > AREA_TOLERANCE:
                drifted.append(f"{name} {poly.area:,.0f}/{target:,.0f} SF ({drift:+.0%})")
        if drifted:
            report.add(
                "warn", "room-area", f"{lvl.level}: placed area off target: {'; '.join(drifted)}"
            )
        else:
            report.add(
                "ok",
                "room-area",
                f"{lvl.level}: placed areas within {AREA_TOLERANCE:.0%} of target",
            )

        # Envelope coverage.
        covered = unary_union(list(polys.values())).area if polys else 0.0
        ratio = covered / env.area if env.area else 0.0
        report.add(
            "ok" if ratio >= MIN_COVERAGE else "warn",
            "coverage",
            f"{lvl.level}: rooms cover {ratio:.0%} of the {env.area:,.0f} SF envelope",
        )


def validate_layout(proj: Project, layout: Layout) -> ValidationReport:
    """Validate a layout's geometry against the program. Returns a report."""
    report = ValidationReport(subject=f"{layout.project}/{layout.variant}")
    _check_membership(report, proj, layout)
    # Geometry checks only make sense once membership/levels are sane; still run
    # them (they iterate over whatever is placed) so authors see every issue at once.
    _check_geometry(report, proj, layout)
    return report

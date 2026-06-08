"""Area schedule + program-conformance report (pandas → CSV + Markdown).

Joins the program (target areas) with the layout (placed areas) into one
diffable table, plus a per-level conformance summary.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .layout import room_area
from .loader import Project
from .schema.layout_models import Layout


def build_schedule(proj: Project, layout: Layout | None = None) -> pd.DataFrame:
    """One row per program room: target vs placed area (placed only if a layout is given)."""
    placed: dict[str, float] = {}
    if layout is not None:
        for lvl in layout.levels:
            for rm in lvl.rooms:
                placed[rm.name] = room_area(rm)

    rows = []
    for r in proj.program.rooms:
        target = r.target_sf or 0.0
        p = placed.get(r.name)
        rows.append(
            {
                "level": r.level,
                "room": r.name,
                "type": r.type.value,
                "bath_kind": r.bath_kind.value if r.bath_kind else "",
                "daylight": r.daylight.value,
                "priority": r.priority.value,
                "target_sf": round(target, 1),
                "placed_sf": round(p, 1) if p is not None else None,
                "delta_sf": round(p - target, 1) if p is not None else None,
            }
        )
    df = pd.DataFrame(rows)
    # Stable level ordering matching the spec.
    order = {lvl.name: i for i, lvl in enumerate(proj.levels.levels)}
    df["_lvl"] = df["level"].map(lambda x: order.get(x, 99))
    df = df.sort_values(["_lvl", "room"]).drop(columns="_lvl").reset_index(drop=True)
    return df


def _conformance_md(proj: Project, df: pd.DataFrame, has_layout: bool) -> str:
    lines = [f"# Area schedule — {proj.name}", ""]
    lines.append(
        "| Level | Target SF | Program Σ SF" + (" | Placed Σ SF" if has_layout else "") + " |"
    )
    lines.append("|---|---:|---:" + ("|---:" if has_layout else "") + "|")
    for lvl in proj.levels.levels:
        sub = df[df["level"] == lvl.name]
        target = lvl.conditioned_area_target_sf or 0
        prog = sub["target_sf"].sum()
        row = f"| {lvl.name} | {target:,.0f} | {prog:,.0f}"
        if has_layout:
            row += f" | {sub['placed_sf'].fillna(0).sum():,.0f}"
        lines.append(row + " |")
    grand_prog = df["target_sf"].sum()
    total_row = f"| **Total** | {proj.levels.total_target_sf:,.0f} | **{grand_prog:,.0f}**"
    if has_layout:
        total_row += f" | **{df['placed_sf'].fillna(0).sum():,.0f}**"
    lines.append(total_row + " |")
    lines += [
        "",
        f"Rooms: {len(df)}  ·  Bedrooms: {proj.program.bedroom_count}  ·  "
        f"Baths: {proj.program.full_bath_count} full + {proj.program.half_bath_count} half",
        "",
    ]
    return "\n".join(lines)


def write_schedule(proj: Project, layout: Layout | None, out_dir: Path) -> tuple[Path, Path]:
    """Write `schedule.csv` + `schedule.md` into out_dir. Returns (csv, md)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    df = build_schedule(proj, layout)
    csv_path = out_dir / "schedule.csv"
    md_path = out_dir / "schedule.md"
    df.to_csv(csv_path, index=False)
    md_path.write_text(_conformance_md(proj, df, has_layout=layout is not None))
    return csv_path, md_path

"""Render a layout to per-level SVG floor plans (vector, diffable, opens in any browser).

One SVG per level: color-coded rooms (by program RoomType), name + placed-area
labels, door/window openings, stair/elevator features, overall dimension strings,
a north arrow, and a legend. Model is in feet (y = north/up); SVG y is flipped.
"""

from __future__ import annotations

from pathlib import Path

import svgwrite

from .loader import Project
from .schema.layout_models import Layout, LevelLayout
from .schema.models import RoomType

SCALE = 12.0  # pixels per foot
MARGIN = 70  # px around the drawing (room for dimensions + title)

# Soft fills per room category.
ROOM_FILL: dict[RoomType, str] = {
    RoomType.sleeping: "#cfe3f7",
    RoomType.bath: "#bfe6e0",
    RoomType.kitchen: "#ffd9a8",
    RoomType.dining: "#fdeeb3",
    RoomType.living: "#cfe9c8",
    RoomType.office: "#ddd0f0",
    RoomType.utility: "#e0e0e0",
    RoomType.mechanical: "#c9c9c9",
    RoomType.shelter: "#f3c0bd",
    RoomType.storage: "#ead9bf",
    RoomType.circulation: "#eeeeee",
    RoomType.outdoor: "#d8efd2",
    RoomType.other: "#e8eef2",
}
WALL = "#333333"
OPENING_COLOR = {"door": "#8a5a2b", "french_door": "#8a5a2b", "window": "#2b6f8a"}


class _Transform:
    """Model feet -> SVG pixels, flipping y so north (+y) points up."""

    def __init__(self, minx: float, miny: float, maxx: float, maxy: float):
        self.minx, self.miny, self.maxy = minx, miny, maxy
        self.width = (maxx - minx) * SCALE + 2 * MARGIN
        self.height = (maxy - miny) * SCALE + 2 * MARGIN

    def x(self, x: float) -> float:
        return MARGIN + (x - self.minx) * SCALE

    def y(self, y: float) -> float:
        return MARGIN + (self.maxy - y) * SCALE  # flip


def _level_bounds(level: LevelLayout) -> tuple[float, float, float, float]:
    xs0 = [b.x for b in level.envelope]
    ys0 = [b.y for b in level.envelope]
    xs1 = [b.x + b.w for b in level.envelope]
    ys1 = [b.y + b.h for b in level.envelope]
    return min(xs0), min(ys0), max(xs1), max(ys1)


def _room_centroid(room) -> tuple[float, float]:
    if room.label_at is not None:
        return tuple(room.label_at)  # type: ignore[return-value]
    # Area-weighted centroid of the boxes.
    a = sum(b.area for b in room.boxes)
    cx = sum((b.x + b.w / 2) * b.area for b in room.boxes) / a
    cy = sum((b.y + b.h / 2) * b.area for b in room.boxes) / a
    return cx, cy


def render_level(level: LevelLayout, proj: Project, out_path: Path) -> Path:
    type_by_name = {r.name: r.type for r in proj.program.rooms}
    minx, miny, maxx, maxy = _level_bounds(level)
    t = _Transform(minx, miny, maxx, maxy)
    dwg = svgwrite.Drawing(str(out_path), size=(t.width, t.height), profile="full")
    dwg.add(dwg.rect(insert=(0, 0), size=(t.width, t.height), fill="white"))

    # Envelope outline (thick).
    for b in level.envelope:
        dwg.add(
            dwg.rect(
                insert=(t.x(b.x), t.y(b.y + b.h)),
                size=(b.w * SCALE, b.h * SCALE),
                fill="none",
                stroke=WALL,
                stroke_width=3,
            )
        )

    # Rooms.
    for room in level.rooms:
        fill = ROOM_FILL.get(type_by_name.get(room.name, RoomType.other), ROOM_FILL[RoomType.other])
        area = sum(b.area for b in room.boxes)
        for b in room.boxes:
            dwg.add(
                dwg.rect(
                    insert=(t.x(b.x), t.y(b.y + b.h)),
                    size=(b.w * SCALE, b.h * SCALE),
                    fill=fill,
                    stroke=WALL,
                    stroke_width=1.2,
                )
            )
        cx, cy = _room_centroid(room)
        g = dwg.g(text_anchor="middle", font_family="Helvetica, Arial, sans-serif")
        g.add(dwg.text(room.name, insert=(t.x(cx), t.y(cy) - 2), font_size=10, font_weight="bold"))
        g.add(dwg.text(f"{area:,.0f} SF", insert=(t.x(cx), t.y(cy) + 11), font_size=9, fill="#555"))
        dwg.add(g)

    # Stairs / elevator features.
    for feat in level.features:
        for b in feat.boxes:
            dwg.add(
                dwg.rect(
                    insert=(t.x(b.x), t.y(b.y + b.h)),
                    size=(b.w * SCALE, b.h * SCALE),
                    fill="none",
                    stroke="#777",
                    stroke_width=1,
                    stroke_dasharray="4,3",
                )
            )
        if feat.label:
            b = feat.boxes[0]
            dwg.add(
                dwg.text(
                    feat.label,
                    insert=(t.x(b.x + b.w / 2), t.y(b.y + b.h / 2)),
                    font_size=8,
                    fill="#777",
                    text_anchor="middle",
                    font_family="Helvetica, Arial, sans-serif",
                )
            )

    # Openings: a colored segment over the wall.
    for op in level.openings:
        ox, oy = op.at
        color = OPENING_COLOR.get(op.kind.value, "#2b6f8a")
        half = op.width_ft / 2
        if op.orientation.value == "h":
            p1, p2 = (t.x(ox - half), t.y(oy)), (t.x(ox + half), t.y(oy))
        else:
            p1, p2 = (t.x(ox), t.y(oy - half)), (t.x(ox), t.y(oy + half))
        dwg.add(dwg.line(start=p1, end=p2, stroke=color, stroke_width=3))

    _draw_dimensions(dwg, t, minx, miny, maxx, maxy)
    _draw_north(dwg, t)
    dwg.add(
        dwg.text(
            f"{proj.name} — {level.level} level",
            insert=(MARGIN, 28),
            font_size=15,
            font_weight="bold",
            font_family="Helvetica, Arial, sans-serif",
        )
    )
    dwg.save()
    return out_path


def _draw_dimensions(dwg, t: _Transform, minx, miny, maxx, maxy) -> None:
    width_ft, height_ft = maxx - minx, maxy - miny
    y = t.y(miny) + 24
    dwg.add(dwg.line(start=(t.x(minx), y), end=(t.x(maxx), y), stroke="#999", stroke_width=1))
    dwg.add(
        dwg.text(
            f"{width_ft:g} ft",
            insert=((t.x(minx) + t.x(maxx)) / 2, y + 14),
            font_size=10,
            fill="#666",
            text_anchor="middle",
            font_family="Helvetica, Arial, sans-serif",
        )
    )
    x = t.x(minx) - 24
    dwg.add(dwg.line(start=(x, t.y(maxy)), end=(x, t.y(miny)), stroke="#999", stroke_width=1))
    dwg.add(
        dwg.text(
            f"{height_ft:g} ft",
            insert=(x - 6, (t.y(maxy) + t.y(miny)) / 2),
            font_size=10,
            fill="#666",
            text_anchor="middle",
            transform=f"rotate(-90 {x - 6} {(t.y(maxy) + t.y(miny)) / 2})",
            font_family="Helvetica, Arial, sans-serif",
        )
    )


def _draw_north(dwg, t: _Transform) -> None:
    cx, cy = t.width - 34, 40
    dwg.add(dwg.line(start=(cx, cy + 16), end=(cx, cy - 16), stroke="#333", stroke_width=2))
    dwg.add(dwg.polygon(points=[(cx, cy - 20), (cx - 5, cy - 8), (cx + 5, cy - 8)], fill="#333"))
    dwg.add(
        dwg.text(
            "N",
            insert=(cx, cy - 24),
            font_size=11,
            font_weight="bold",
            text_anchor="middle",
            font_family="Helvetica, Arial, sans-serif",
        )
    )


def render_plans(proj: Project, layout: Layout, out_dir: Path) -> list[Path]:
    """Render every level to `out_dir/plan-<level>.svg`. Returns written paths."""
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for level in layout.levels:
        dest = out_dir / f"plan-{level.level.lower()}.svg"
        written.append(render_level(level, proj, dest))
    return written

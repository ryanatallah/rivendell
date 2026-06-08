"""Layout schema — the VARIANT-specific 'where' (program is the 'what').

A layout places each program room as a rectilinear footprint on a per-level
coordinate grid in FEET (origin bottom-left, +x right, +y = north/up by default).
A room footprint is a union of axis-aligned boxes: one box = a rectangle, several
= a rectilinear L/T/U shape. This covers ~all residential massing for the MVP and
maps cleanly onto shapely polygons and (later) IFC wall derivation.

Lives at `projects/<project>/variants/<id>/layout.yaml`. Loaded separately from
the canonical spec (it is not one of schema.FILE_MODELS).
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import Field, model_validator

from .models import Strict


class OpeningKind(StrEnum):
    door = "door"
    window = "window"
    french_door = "french_door"


class Orientation(StrEnum):
    """Which way a wall runs. h = wall runs along x (opening faces ±y);
    v = wall runs along y (opening faces ±x)."""

    h = "h"
    v = "v"


class Box(Strict):
    """An axis-aligned rectangle in feet; (x, y) is the bottom-left corner."""

    x: float
    y: float
    w: float = Field(gt=0, description="Width along +x (feet).")
    h: float = Field(gt=0, description="Depth along +y (feet).")

    @property
    def area(self) -> float:
        return self.w * self.h


class LayoutRoom(Strict):
    """Placement of one program room. `name` MUST match a program Room.name."""

    name: str
    boxes: list[Box] = Field(min_length=1, description="Union of boxes = the room footprint.")
    label_at: tuple[float, float] | None = Field(
        default=None, description="Optional [x,y] for the label; defaults to footprint centroid."
    )


class Opening(Strict):
    """A door/window centered at `at` on a wall of the given orientation."""

    kind: OpeningKind
    at: tuple[float, float]
    width_ft: float = Field(gt=0)
    orientation: Orientation
    label: str | None = None


class Feature(Strict):
    """A non-room footprint to draw (stair, spiral stair, elevator)."""

    kind: str = Field(description="stair | spiral-stair | elevator")
    boxes: list[Box] = Field(min_length=1)
    label: str | None = None


class LevelLayout(Strict):
    """All footprints on one level. `level` MUST match a Level.name."""

    level: str
    envelope: list[Box] = Field(
        min_length=1, description="Building outline for this level; rooms must fit inside."
    )
    rooms: list[LayoutRoom] = Field(default_factory=list)
    openings: list[Opening] = Field(default_factory=list)
    features: list[Feature] = Field(default_factory=list)


class Layout(Strict):
    project: str
    variant: str
    units: str = Field(default="feet", description="Internal geometry units (feet).")
    north_deg: float = Field(
        default=0.0, description="Clockwise rotation of north from +y; 0 = north is up."
    )
    levels: list[LevelLayout] = Field(min_length=1)

    @model_validator(mode="after")
    def _unique_level_names(self) -> Layout:
        names = [lvl.level for lvl in self.levels]
        if len(names) != len(set(names)):
            raise ValueError(f"duplicate level layouts: {names}")
        if self.units != "feet":
            raise ValueError("only 'feet' units are supported (IFC export converts to meters)")
        return self

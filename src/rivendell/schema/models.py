"""Pydantic models for the canonical house spec (the data model behind the YAML).

These mirror `custom-home-build-spec-3.md`:
  - Level / Levels          ← §2  (massing, levels, heights, area strategy)
  - Site                    ← §3  (site, location, Palo Alto regulatory)
  - Constraints + Performance ← §2 / §3 / §17 (envelope limits + numeric targets)
  - Materials               ← §15 (healthy rules, palette, flooring)
  - Room / Program          ← §4  (room & space program)

`extra="forbid"` everywhere: an unknown YAML key is an error, so typos and
drift in the hand-extracted data get caught at load time rather than silently
ignored.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field, model_validator


class Strict(BaseModel):
    """Base: forbid unknown keys so spec-extraction typos surface immediately."""

    model_config = ConfigDict(extra="forbid")


# --- Enumerations -------------------------------------------------------------


class Priority(StrEnum):
    """§0.3 priority tags. M=must-have, S=should-have, C=could-have."""

    M = "M"
    S = "S"
    C = "C"


class Daylight(StrEnum):
    """Daylight requirement (DL) per the §4 program tables."""

    high = "high"
    medium = "medium"
    low = "low"
    none = "none"
    optional = "optional"


class RoomType(StrEnum):
    """Coarse room category — drives plan color-coding and schedule grouping later."""

    sleeping = "sleeping"
    bath = "bath"
    living = "living"
    dining = "dining"
    kitchen = "kitchen"
    office = "office"
    utility = "utility"
    mechanical = "mechanical"
    shelter = "shelter"
    storage = "storage"
    circulation = "circulation"
    outdoor = "outdoor"
    other = "other"


class BathKind(StrEnum):
    """Full vs. half (powder) bath — drives the §13 tally. Set on every type=bath room."""

    full = "full"
    half = "half"


# --- Levels (§2) --------------------------------------------------------------


class Level(Strict):
    name: str = Field(description="Canonical level name, e.g. 'Basement', 'Main', 'Upper'.")
    role: str
    floor_to_floor_ft: float = Field(gt=0)
    clear_ceiling_ft: float | None = Field(default=None, gt=0)
    conditioned_area_target_sf: float | None = Field(default=None, ge=0)
    elevation_ft: float = Field(
        description="Finished-floor elevation in feet, Main level = 0.0 datum (derived from "
        "stacked floor-to-floor heights)."
    )
    below_grade: bool = False
    daylight_strategy: str | None = None


class Levels(Strict):
    datum: str = Field(
        default="Main finished floor = 0.0 ft",
        description="What elevation 0.0 refers to.",
    )
    levels: list[Level]

    @model_validator(mode="after")
    def _unique_names(self) -> Levels:
        names = [lvl.name for lvl in self.levels]
        if len(names) != len(set(names)):
            raise ValueError(f"duplicate level names: {names}")
        return self

    @property
    def names(self) -> set[str]:
        return {lvl.name for lvl in self.levels}

    @property
    def total_target_sf(self) -> float:
        return sum(lvl.conditioned_area_target_sf or 0 for lvl in self.levels)


# --- Site (§3) ----------------------------------------------------------------


class Site(Strict):
    location: str
    jurisdiction: str
    zoning: str
    climate_zone: str = Field(description="e.g. 'CA Climate Zone 4'.")
    iecc_zone: str | None = Field(default=None, description="e.g. '3C'.")
    seismic_design_category: str | None = None
    water_source: str
    codes: list[str] = Field(default_factory=list)
    site_criteria: list[str] = Field(default_factory=list)
    regulatory_notes: list[str] = Field(default_factory=list)
    open_questions: list[str] = Field(default_factory=list)


# --- Constraints + Performance (§2 / §3 / §17) --------------------------------


class Performance(Strict):
    """§17 — turn goals into numbers. Free-form target strings; the validator and
    later phases can parse the ones they need."""

    airtightness: str | None = None
    insulation: str | None = None
    windows: str | None = None
    indoor_humidity: str | None = None
    ventilation: str | None = None
    radon: str | None = None
    emf_bedrooms: str | None = None
    acoustics: str | None = None
    lighting: str | None = None
    energy: str | None = None
    water: str | None = None


class Constraints(Strict):
    max_height_ft: float | None = Field(default=None, gt=0)
    stories_above_grade: int | None = Field(default=None, ge=0)
    basement_levels: int | None = Field(default=None, ge=0)
    conditioned_gfa_target_sf: float | None = Field(default=None, ge=0)
    gfa_range_sf: list[float] | None = Field(
        default=None, description="[min, max] conditioned GFA envelope."
    )
    above_grade_area_target_sf: float | None = Field(default=None, ge=0)
    far_max: float | None = Field(default=None, description="null = pending lot selection.")
    lot_coverage_max_pct: float | None = None
    daylight_plane: str | None = None
    setbacks: str | None = None
    excludes_from_gfa: list[str] = Field(default_factory=list)
    performance: Performance | None = None
    notes: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _gfa_range_shape(self) -> Constraints:
        if self.gfa_range_sf is not None and len(self.gfa_range_sf) != 2:
            raise ValueError("gfa_range_sf must be [min, max].")
        if self.gfa_range_sf and self.gfa_range_sf[0] > self.gfa_range_sf[1]:
            raise ValueError("gfa_range_sf min must be <= max.")
        return self


# --- Materials (§15) ----------------------------------------------------------


class FlooringAssignment(Strict):
    area: str
    floor: str


class WallType(Strict):
    """Minimal assembly info used later by the IFC builder; from §6/§9/§15/§17."""

    name: str
    thickness_in: float | None = Field(default=None, gt=0)
    assembly: str
    fire_rating: str | None = None
    acoustic_stc: int | None = None
    healthy_flags: list[str] = Field(default_factory=list)


class Materials(Strict):
    healthy_rules: list[str] = Field(default_factory=list)
    palette: list[str] = Field(default_factory=list)
    flooring: list[FlooringAssignment] = Field(default_factory=list)
    wall_types: list[WallType] = Field(default_factory=list)


# --- Program (§4) -------------------------------------------------------------


class Room(Strict):
    name: str = Field(description="Canonical name per §1C glossary.")
    level: str = Field(description="Must match a Level.name.")
    type: RoomType
    bath_kind: BathKind | None = Field(
        default=None,
        description="full | half — required when type=bath; drives the §13 bath tally.",
    )
    qty: int = Field(default=1, ge=1)
    target_sf: float | None = Field(default=None, ge=0)
    area_is_approx: bool = Field(
        default=False, description="True for the '~250 SF' circulation roll-ups."
    )
    clear_height_ft: float | None = Field(default=None, gt=0)
    clear_height_note: str | None = Field(
        default=None, description="For non-numeric heights, e.g. 'open ~20\\'' or 'vaulted'."
    )
    daylight: Daylight = Daylight.optional
    exposures: int | None = Field(
        default=None, ge=1, description="Required window exposures, e.g. primary bedroom = 2."
    )
    priority: Priority = Priority.M
    adjacencies: list[str] = Field(
        default_factory=list,
        description="Canonical room names or externals (loggia, garden, walkout).",
    )
    notes: str | None = None
    source: str | None = Field(default=None, description="Spec provenance, e.g. '§4 Basement'.")

    @model_validator(mode="after")
    def _bath_kind_consistency(self) -> Room:
        if self.type is RoomType.bath and self.bath_kind is None:
            raise ValueError(f"room '{self.name}' is type=bath and must set bath_kind (full|half)")
        if self.type is not RoomType.bath and self.bath_kind is not None:
            raise ValueError(f"room '{self.name}' sets bath_kind but type is not bath")
        return self


class Program(Strict):
    rooms: list[Room]

    # --- roll-ups used by validation, schedules, and `info` ---

    @property
    def total_target_sf(self) -> float:
        return sum((r.target_sf or 0) * r.qty for r in self.rooms)

    def by_level(self) -> dict[str, list[Room]]:
        out: dict[str, list[Room]] = {}
        for r in self.rooms:
            out.setdefault(r.level, []).append(r)
        return out

    def level_target_sf(self, level: str) -> float:
        return sum((r.target_sf or 0) * r.qty for r in self.rooms if r.level == level)

    @property
    def bedroom_count(self) -> int:
        # A bedroom is any sleeping-type room — derived from the structured type,
        # not a name substring (so 'Primary suite' / 'Nursery' count correctly).
        return sum(r.qty for r in self.rooms if r.type is RoomType.sleeping)

    @property
    def full_bath_count(self) -> int:
        return sum(r.qty for r in self.rooms if r.bath_kind is BathKind.full)

    @property
    def half_bath_count(self) -> int:
        return sum(r.qty for r in self.rooms if r.bath_kind is BathKind.half)

    def names(self) -> list[str]:
        return [r.name for r in self.rooms]

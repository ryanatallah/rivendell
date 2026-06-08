"""Spec schema: pydantic models + JSON Schema emission.

Each top-level spec file maps to one model:
    levels.yaml      -> Levels
    site.yaml        -> Site
    constraints.yaml -> Constraints
    materials.yaml   -> Materials
    program.yaml     -> Program
"""

from __future__ import annotations

import json
from pathlib import Path

from .models import (
    BathKind,
    Constraints,
    Daylight,
    FlooringAssignment,
    Level,
    Levels,
    Materials,
    Performance,
    Priority,
    Program,
    Room,
    RoomType,
    Site,
    WallType,
)

__all__ = [
    "BathKind",
    "Constraints",
    "Daylight",
    "FlooringAssignment",
    "Level",
    "Levels",
    "Materials",
    "Performance",
    "Priority",
    "Program",
    "Room",
    "RoomType",
    "Site",
    "WallType",
    "FILE_MODELS",
    "emit_json_schemas",
]

# Canonical mapping: project YAML filename -> model. Single source of truth for
# `load_project` (and thus validation) and the JSON-Schema emitter — add a spec
# file here and both pick it up.
FILE_MODELS: dict[str, type] = {
    "levels": Levels,
    "site": Site,
    "constraints": Constraints,
    "materials": Materials,
    "program": Program,
}


def emit_json_schemas(out_dir: Path) -> list[Path]:
    """Write `<name>.schema.json` for every spec model into out_dir. Returns paths."""
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name, model in FILE_MODELS.items():
        schema = model.model_json_schema()
        dest = out_dir / f"{name}.schema.json"
        dest.write_text(json.dumps(schema, indent=2) + "\n")
        written.append(dest)
    return written

"""Load a project's YAML files into validated models and aggregate into a Project."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml
from pydantic import ValidationError
from rich.console import Console
from rich.table import Table

from .schema import FILE_MODELS, Constraints, Levels, Materials, Program, Site


class ProjectLoadError(Exception):
    """Raised when a project file is missing or fails schema validation."""


def _load_yaml(path: Path) -> dict:
    if not path.is_file():
        raise ProjectLoadError(f"missing required file: {path}")
    data = yaml.safe_load(path.read_text())
    if data is None:
        raise ProjectLoadError(f"empty file: {path}")
    if not isinstance(data, dict):
        raise ProjectLoadError(f"{path} must be a YAML mapping, got {type(data).__name__}")
    return data


def _parse(model: type, path: Path):
    raw = _load_yaml(path)
    try:
        return model.model_validate(raw)
    except ValidationError as exc:
        raise ProjectLoadError(f"{path.name} failed schema validation:\n{exc}") from exc


@dataclass
class Project:
    """A fully-loaded, schema-valid project (program/site/constraints/materials/levels)."""

    name: str
    path: Path
    levels: Levels
    site: Site
    constraints: Constraints
    materials: Materials
    program: Program

    def print_summary(self, console: Console) -> None:
        console.rule(f"[bold]{self.name}[/]  ({self.path})")

        lvl_table = Table(title="Levels (§2)", show_edge=False, pad_edge=False)
        for col in ("Level", "Role", "F2F ft", "Clear ft", "Target SF", "Σ Rooms SF"):
            lvl_table.add_column(col)
        for lvl in self.levels.levels:
            lvl_table.add_row(
                lvl.name,
                lvl.role,
                f"{lvl.floor_to_floor_ft:g}",
                f"{lvl.clear_ceiling_ft:g}" if lvl.clear_ceiling_ft else "—",
                f"{lvl.conditioned_area_target_sf:,.0f}" if lvl.conditioned_area_target_sf else "—",
                f"{self.program.level_target_sf(lvl.name):,.0f}",
            )
        lvl_table.add_row(
            "[bold]Total[/]",
            "",
            "",
            "",
            f"[bold]{self.levels.total_target_sf:,.0f}[/]",
            f"[bold]{self.program.total_target_sf:,.0f}[/]",
        )
        console.print(lvl_table)

        console.print(
            f"\nRooms: [bold]{len(self.program.rooms)}[/]   "
            f"Bedrooms: [bold]{self.program.bedroom_count}[/]   "
            f"Baths: [bold]{self.program.full_bath_count}[/] full + "
            f"[bold]{self.program.half_bath_count}[/] half\n"
        )


def load_project(path: Path) -> Project:
    """Load and schema-validate every YAML file for the project at `path`.

    The filename→model mapping is `schema.FILE_MODELS` (the single source of
    truth), so the loader and the JSON-Schema emitter can never desync. Its keys
    are exactly the `Project` field names.
    """
    parsed = {name: _parse(model, path / f"{name}.yaml") for name, model in FILE_MODELS.items()}
    return Project(name=path.name, path=path, **parsed)

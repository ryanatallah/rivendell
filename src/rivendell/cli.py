"""rivendell command surface (Typer).

Implemented now (Phase 1):
  validate   validate a project's program + data against the schema
  schema     emit JSON Schema for every spec model
  info       summarize a loaded project (levels, area roll-up, room counts)

Stubbed (later phases) — they parse args and explain what they'll do, so the
command surface is stable while the compilers are built:
  plan / watch         Phase 2 — 2D floor plans + schedule, hot reload
  ifc / glb / build    Phase 3-4 — IFC4 + GLB + 3D viewer
  new-variant / compare / handoff   Phase 5 / 7
"""

from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console

from . import __version__

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="Treat a house like code: compile a structured spec into plans, schedules, IFC and 3D.",
)
console = Console()

# Default location for project data, relative to repo root / CWD.
PROJECTS_DIR = Path("projects")


def _project_path(project: str) -> Path:
    path = PROJECTS_DIR / project
    if not path.is_dir():
        # Allow passing an explicit path too.
        alt = Path(project)
        if alt.is_dir():
            return alt
        raise typer.BadParameter(
            f"project '{project}' not found under {PROJECTS_DIR}/ (and is not a directory)."
        )
    return path


@app.command()
def version() -> None:
    """Print the rivendell version."""
    console.print(f"rivendell {__version__}")


@app.command()
def validate(
    project: str = typer.Argument("custom-home", help="Project folder under projects/."),
) -> None:
    """Validate a project's program + site + constraints + materials against the schema.

    Loads every YAML file, checks it against the pydantic models, then runs
    program-level conformance checks (area reconciliation, bedroom/bath counts,
    canonical-name integrity). Exits non-zero if any error is found.
    """
    from .validate import PROGRAM_PASS_NOTE, validate_project

    path = _project_path(project)
    report = validate_project(path)
    report.print(console, title="validate", pass_note=PROGRAM_PASS_NOTE)
    raise typer.Exit(code=0 if report.ok else 1)


@app.command()
def info(
    project: str = typer.Argument("custom-home", help="Project folder under projects/."),
) -> None:
    """Summarize a loaded project: levels, target areas, room counts, bath/bedroom tally."""
    from .loader import load_project

    path = _project_path(project)
    proj = load_project(path)
    proj.print_summary(console)


@app.command()
def schema(
    out_dir: Path = typer.Option(
        Path("schema"), "--out", "-o", help="Directory to write JSON Schema files into."
    ),
) -> None:
    """Emit JSON Schema for every spec model (program, site, constraints, materials, levels)."""
    from .schema import emit_json_schemas

    written = emit_json_schemas(out_dir)
    for p in written:
        console.print(f"[green]wrote[/] {p}")


# --- Stubs for later phases ---------------------------------------------------


def _not_yet(phase: str, what: str) -> None:
    console.print(f"[yellow]not yet implemented[/] — {what} lands in [bold]{phase}[/].")
    console.print("The schema + `validate` are live now; the compiler is the next milestone.")
    raise typer.Exit(code=2)


def _do_plan(project: str, variant: str) -> bool:
    """Load project + layout, validate geometry, render SVG plans + schedule.

    Always renders (so geometry errors are visible in the SVG) and returns
    report.ok. Raises ProjectLoadError if a file is missing or schema-invalid.
    """
    from .layout import LAYOUT_PASS_NOTE, load_layout, validate_layout
    from .loader import load_project
    from .plan2d import render_plans
    from .schedule import write_schedule

    proj_path = _project_path(project)
    variant_dir = proj_path / "variants" / variant
    proj = load_project(proj_path)
    layout = load_layout(variant_dir)

    report = validate_layout(proj, layout)
    out_dir = variant_dir / "out"
    svgs = render_plans(proj, layout, out_dir)
    csv_path, _md_path = write_schedule(proj, layout, out_dir)

    report.print(console, title="plan", pass_note=LAYOUT_PASS_NOTE)
    for p in svgs:
        console.print(f"[green]plan[/]   {p}")
    console.print(f"[green]sched[/]  {csv_path}")
    return report.ok


@app.command()
def plan(
    project: str = typer.Argument("custom-home"),
    variant: str = typer.Argument("baseline"),
) -> None:
    """Render 2D floor plans (SVG) + area schedule for a layout variant, validating geometry."""
    from .loader import ProjectLoadError

    try:
        ok = _do_plan(project, variant)
    except ProjectLoadError as exc:
        console.print(f"[red]error:[/] {exc}")
        raise typer.Exit(code=1) from None
    raise typer.Exit(code=0 if ok else 1)


@app.command()
def watch(
    project: str = typer.Argument("custom-home"),
    variant: str = typer.Argument("baseline"),
) -> None:
    """Re-render plans on every layout.yaml save (hot reload)."""
    from watchfiles import watch as watch_files

    from .loader import ProjectLoadError

    variant_dir = _project_path(project) / "variants" / variant
    layout_file = variant_dir / "layout.yaml"

    def rebuild() -> None:
        try:
            _do_plan(project, variant)
        except ProjectLoadError as exc:
            console.print(f"[red]error:[/] {exc}")

    console.print(f"[bold]watching[/] {layout_file} — Ctrl-C to stop")
    rebuild()
    # Filter to layout.yaml only so our own writes into out/ don't retrigger.
    try:
        for _ in watch_files(variant_dir, watch_filter=lambda _c, p: p.endswith("layout.yaml")):
            console.print("[dim]— change detected, rebuilding —[/]")
            rebuild()
    except KeyboardInterrupt:
        console.print("stopped.")


@app.command()
def ifc(
    project: str = typer.Argument("custom-home"), variant: str = typer.Argument("baseline")
) -> None:
    """(Phase 3) Compile a layout to valid IFC4."""
    _not_yet("Phase 3", "IFC4 generation (needs the `ifc` extra: `make sync-ifc`)")


@app.command()
def glb(
    project: str = typer.Argument("custom-home"), variant: str = typer.Argument("baseline")
) -> None:
    """(Phase 4) Export IFC to GLB for the 3D web viewer."""
    _not_yet("Phase 4", "IFC→GLB export")


@app.command()
def build(
    project: str = typer.Argument("custom-home"), variant: str = typer.Argument("baseline")
) -> None:
    """(Phase 3-4) Full build: plans + schedule + IFC + GLB."""
    _not_yet("Phase 3-4", "the full compile pipeline")


@app.command(name="new-variant")
def new_variant(
    project: str = typer.Argument("custom-home"),
    variant: str = typer.Argument(..., help="New variant id to create."),
) -> None:
    """(Phase 5) Fork a new layout variant."""
    _not_yet("Phase 5", "variant forking")


@app.command()
def compare(
    project: str = typer.Argument("custom-home"),
    a: str = typer.Argument(..., help="First variant id."),
    b: str = typer.Argument(..., help="Second variant id."),
) -> None:
    """(Phase 5) Side-by-side plans + schedule diff for two variants."""
    _not_yet("Phase 5", "variant comparison")


@app.command()
def handoff(
    project: str = typer.Argument("custom-home"), variant: str = typer.Argument("baseline")
) -> None:
    """(Phase 7) Bundle an architect-ready handoff package."""
    _not_yet("Phase 7", "architect handoff export")


if __name__ == "__main__":
    app()

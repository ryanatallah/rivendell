# rivendell

Treat a house like code. A compiler that turns a **structured custom-home spec**
into floor plans, schedules, IFC, and 3D — in a fast iteration loop.

```
                         ┌─→  2D floor plans (SVG) + area schedule + validation   ← INNER LOOP (<1s)
Structured YAML  ──────►─┤
(canonical, in Git)      └─→  IFC4 ──→ GLB ──→ 3D web viewer / Blender renders     ← OUTER LOOP (seconds)
```

The canonical source of truth is the YAML under `projects/<name>/`. Everything
else (plans, IFC, GLB) is a **compile target** regenerated from it. See
[IMPLEMENTATION-PLAN.md](IMPLEMENTATION-PLAN.md) for the full design and phasing,
and [bim-ifc-pipeline-spec.md](bim-ifc-pipeline-spec.md) for the pipeline spec.

## Status

- ✅ **Phase 0 — Scaffolding:** `uv` project, Typer CLI, Makefile, tests.
- ✅ **Phase 1 — Spec → structured data:** `custom-home-build-spec-3.md` extracted into
  a validated YAML data model (`projects/custom-home/`); `rivendell validate` works.
- ⬜ **Phase 2 — Fast 2D loop** (next): `layout.yaml` + SVG plan renderer + schedule + hot reload.
- ⬜ **Phase 3+ —** IFC4 generation, GLB, 3D viewer, variants, sun studies, handoff.

## Quickstart

```bash
make sync                 # install the env (inner-loop deps only; fast)
make validate             # validate the custom-home program against the schema
make info  PROJECT=custom-home   # roll-up: levels, areas, room/bath counts
make schema               # emit JSON Schema for every spec model
make test                 # run the golden tests
```

Or drive the CLI directly:

```bash
uv run rivendell --help
uv run rivendell validate custom-home
uv run rivendell info custom-home
```

`make sync-ifc` adds the IfcOpenShell extra when IFC generation lands (Phase 3).

## Project data model (`projects/custom-home/`)

| File | Spec source | Model |
|---|---|---|
| `levels.yaml` | §2 massing/levels/heights | `Levels` |
| `site.yaml` | §3 site + Palo Alto regulatory | `Site` |
| `constraints.yaml` | §2/§3/§17 envelope + perf targets | `Constraints` |
| `materials.yaml` | §15 healthy rules, palette, flooring | `Materials` |
| `program.yaml` | §4 room & space program | `Program` |
| `design-intent.md` | §1A/§1B north star | (prose) |

`layout.yaml` (where rooms physically go) is **variant-specific** and arrives in
Phase 2 under `variants/<id>/`.

## Repo layout

```
src/rivendell/        # cli, schema (pydantic models), loader, validate, units
projects/custom-home/ # the canonical YAML data model + design intent
tests/                # golden + validation tests
viewer/               # 3D web viewer stub (Phase 4)
```

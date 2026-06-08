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
- ✅ **Phase 2 — Fast 2D loop:** `layout.yaml` schema, shapely geometry validation
  (overlaps / envelope-fit / area / coverage), SVG floor-plan renderer, area schedule
  (CSV + Markdown), and `watch` hot reload. A `baseline` variant is hand-authored.
- ⬜ **Phase 3+ —** IFC4 generation, GLB, 3D viewer, variants UX, sun studies, handoff.

## Quickstart

```bash
make sync                 # install the env (inner-loop deps only; fast)
make validate             # validate the custom-home program against the schema
make info  PROJECT=custom-home   # roll-up: levels, areas, room/bath counts
make plan                 # validate geometry + render SVG plans + schedule (baseline)
make watch                # re-render on every layout.yaml save (hot reload)
make test                 # run the test suite
```

Or drive the CLI directly:

```bash
uv run rivendell validate custom-home          # program conformance
uv run rivendell plan custom-home baseline     # 2D plans + schedule + geometry checks
uv run rivendell watch custom-home baseline    # edit layout.yaml -> live re-render
```

Outputs land in `projects/custom-home/variants/baseline/out/` (SVG plans +
`schedule.csv`/`.md`). `make sync-ifc` adds IfcOpenShell when IFC lands (Phase 3).

## The fast loop

```
edit variants/<id>/layout.yaml  ──►  rivendell plan  ──►  SVG plans + schedule + validation  (<1s)
        ▲                                                                    │
        └──────────────────  iterate (rivendell watch auto-rebuilds)  ◄──────┘
```

Rooms are placed as unions of axis-aligned boxes (feet). The validator enforces
the geometry invariants — no overlaps, every program room placed inside the
envelope — so iteration stays buildable.

## Project data model (`projects/custom-home/`)

| File | Spec source | Model |
|---|---|---|
| `levels.yaml` | §2 massing/levels/heights | `Levels` |
| `site.yaml` | §3 site + Palo Alto regulatory | `Site` |
| `constraints.yaml` | §2/§3/§17 envelope + perf targets | `Constraints` |
| `materials.yaml` | §15 healthy rules, palette, flooring | `Materials` |
| `program.yaml` | §4 room & space program | `Program` |
| `design-intent.md` | §1A/§1B north star | (prose) |

`layout.yaml` (where rooms physically go) is **variant-specific**, under
`projects/custom-home/variants/<id>/` — see `baseline/`.

## Repo layout

```
src/rivendell/
  cli.py            # command surface (validate, info, schema, plan, watch, …)
  schema/           # pydantic models — spec (models.py) + layout (layout_models.py)
  loader.py         # load + schema-validate the canonical spec
  validate.py       # program conformance (counts, area reconciliation, adjacency)
  layout.py         # shapely geometry + layout-vs-program validation
  plan2d.py         # layout -> SVG floor plans
  schedule.py       # area schedule + conformance report (CSV/Markdown)
  report.py         # shared validation-report primitives
projects/custom-home/  # canonical YAML data + design intent + variants/<id>/layout.yaml
tests/                 # schema, program-validation, and layout-geometry tests
viewer/                # 3D web viewer stub (Phase 4)
```

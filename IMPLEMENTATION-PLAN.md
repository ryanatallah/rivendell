# Implementation Plan — rivendell

*From `custom-home-build-spec-3.md` → floor plans + 3D models in a fast iteration loop. Companion to `bim-ifc-pipeline-spec.md`. Draft June 2026.*

---

## 0. The core architectural decision

**Iterate in a structured 2D layout; treat IFC and 3D as compile targets.**

IFC is the right *canonical interchange* format (keep it — it's open, semantic, architect-consumable). But IFC is verbose and slow to regenerate, so it is a poor *iteration medium*. If every "make the primary suite bigger" round-trips through IFC→3D, the loop is too slow to experiment in.

So the system is a **compiler with two output paths from one source of truth:**

```
                         ┌─→  2D floor plans (SVG) + area schedule + validation   ← INNER LOOP (<1s)
Structured YAML  ──────►─┤
(canonical, in Git)      └─→  IFC4 ──→ GLB ──→ 3D web viewer / Blender renders     ← OUTER LOOP (seconds)
```

- **Inner loop** (sub-second, pure Python): where 95% of design experimentation happens — move/resize rooms, fix circulation, tune areas. Instant visual feedback as 2D plans.
- **Outer loop** (seconds): compile to valid IFC, export GLB, view massing in 3D; Blender for renders/sun studies; the architect-handoff path.

This directly serves the "fast iteration loop so I can experiment and change things easily" goal while honoring the spec's "IFC as canonical building format."

---

## 1. The key data split: **program** vs. **layout**

The hard, creative part of going spec→model is *layout* (where rooms physically go). We separate two concerns so iteration is cheap and big moves are clean:

1. **Program** — *what* the house needs (variant-independent):
   - `program.yaml` — rooms per level: target area, clear ceiling height, daylight requirement, adjacencies, priority (M/S/C).
   - `site.yaml` — lot size, orientation, climate, code jurisdiction (Palo Alto R-1), setbacks.
   - `constraints.yaml` — max SF, FAR, lot coverage, height/daylight-plane, privacy.
   - `materials.yaml` — wall types & finishes (thickness, material, fire rating, healthy-home flags).
   - `levels.yaml` — floor-to-floor heights, level elevations.
   - `design-intent.md` — the north star narrative.
   - **Extracted directly from `custom-home-build-spec-3.md`** — §2 (levels/heights), §4 (the per-floor room table), §3 (site/code), §15 (materials). The home spec was written with a clean room table per floor precisely so this extraction is near-mechanical.

2. **Layout** — *where* (variant-specific): `variants/<id>/layout.yaml` places each room as a **rectilinear footprint** (rectangle or rectilinear polygon) on a per-level coordinate grid (feet), plus door/window openings on wall segments, stair/elevator footprints, and the exterior envelope.

The compiler **validates layout against program** every build (areas within tolerance, all rooms placed, adjacencies satisfied, no overlaps/gaps, fits site/FAR/height). A layout that passes is "buildable." Claude iterates on `layout.yaml`; a new program or new layout = a new variant folder.

---

## 2. Recommended toolchain

| Concern | Choice | Why |
|---|---|---|
| Runtime | **Python 3.12 + `uv`** | IfcOpenShell is Python; `uv` is fast, Mac-native, reproducible lockfile |
| BIM / IFC | **IfcOpenShell** (IFC4) | Open, vendor-neutral, scriptable; the spec's pick; has a validator |
| 2D geometry | **shapely** | Polygon ops — overlap/gap/adjacency checks, wall derivation from room boundaries |
| 2D plan render | **svgwrite** → SVG (matplotlib fallback) | Vector, text-based, **diffable**, opens instantly in browser/Preview |
| 3D export | **IfcConvert** / IfcOpenShell geometry iterator → **GLB** | Standard IFC→glTF path |
| 3D view (fast loop) | **web-ifc / @thatopen/components** local viewer, hot reload | In-browser, instant; best for the loop |
| Renders / sun studies | **Blender + Bonsai** (BlenderBIM) | Mac-native, Python-scriptable, imports IFC; Palo Alto sun studies |
| Schedules / data | **pandas** → CSV/Markdown | Area schedules, program-conformance report |
| Validation | `ifcopenshell.validate` + custom checker | Geometry invariants + spec conformance + IFC validity |
| Orchestration | **Typer** CLI (`rivendell …`) + Makefile; `watchexec`/`entr` | One command surface; file-watch hot reload |
| Manual editing (secondary) | SketchUp Pro / Snaptrude | Per spec — hand-tweaks, round-trip via IFC; canonical stays YAML |

**Units:** store internal geometry in **feet** (US residential ergonomics, matches the home spec); convert to **meters on IFC export** (IFC uses SI). Documented and centralized in one conversion point.

---

## 3. Repository structure

```
rivendell/
  custom-home-build-spec-3.md        # prose brief — source of design intent
  bim-ifc-pipeline-spec.md
  IMPLEMENTATION-PLAN.md
  pyproject.toml  uv.lock  Makefile
  src/rivendell/
    cli.py          # plan | ifc | glb | build | watch | validate | new-variant | compare | handoff
    schema/         # pydantic models + emitted JSON Schema (program, layout, site, …)
    program.py      # load + validate program
    layout.py       # load + validate layout; shapely geometry; wall derivation
    plan2d.py       # layout → SVG floor plans (rooms, labels, areas, dims, doors/windows, north arrow)
    ifc_build.py    # layout → IFC4 (storeys, spaces, walls, slabs, doors, windows, materials, psets)
    glb.py          # IFC → GLB
    schedule.py     # area schedule + program-conformance report
    validate.py     # geometry + spec conformance + IFC validation
    sun.py          # (Phase 6) Blender sun-study driver
  projects/
    custom-home/
      program.yaml  site.yaml  constraints.yaml  materials.yaml  levels.yaml
      design-intent.md
      variants/
        baseline/   layout.yaml  rationale.md  out/{plan-*.svg, model.ifc, model.glb, schedule.csv, report.md}
        courtyard/  …
  viewer/           # tiny static web-ifc/GLB viewer with hot reload
  tests/            # golden tests: schema, geometry invariants, IFC validity
```

Generated artifacts live in `out/`. Recommend committing **SVG plans + schedules** (small, diffable — "diffable houses") and gitignoring **GLB/large binaries**.

---

## 4. The fast iteration loop (mechanics)

1. You or Claude: *"make the primary suite bigger / move the office near the entry."*
2. Claude edits `variants/<id>/layout.yaml` (small, readable).
3. `rivendell plan <variant>` → SVG plans + schedule + validation in **<1s**.
4. `rivendell watch <variant>` auto-rebuilds on save; SVGs **live-reload** in the browser.
5. Happy with it → `rivendell build <variant>` → IFC + GLB; view in 3D.
6. Validation runs every build: overlaps, area drift, FAR/height/setback violations are flagged → iteration stays *buildable*.
7. Variants are folders; `rivendell compare A B` → side-by-side plans + schedule diff. Git diffs `layout.yaml` so every design move is reviewable.

This is the "treat a house like code" loop: edit text → compile → review → iterate, with validation as the test suite.

---

## 5. Phased milestones

Sequenced so you get a *usable fast loop early*, while still hitting the spec's "valid IFC" first milestone quickly. Estimates are rough relative sizing, not commitments.

**Phase 0 — Scaffolding** *(~½ day)*
`uv` project, deps, repo skeleton, Typer CLI stub, Makefile, test harness, viewer stub.
✅ Done when: `rivendell --help` runs; `make` targets exist; CI/tests green.

**Phase 1 — Spec → structured data** *(~½–1 day)*
Pydantic + JSON Schema for all spec files; extract `custom-home-build-spec-3.md` (§2/§3/§4/§15) into `projects/custom-home/*.yaml`.
✅ Done when: the home spec is machine-readable, versioned, and `rivendell validate` passes on the program.

**Phase 2 — Fast 2D loop** *(~1–2 days)* ← **the MVP that delivers daily value**
`layout.yaml` schema; shapely loader + wall derivation; SVG plan renderer (labels, areas, dimensions, openings, north arrow); area schedule + conformance report; geometry validator (overlap/gap/coverage); `plan` + `watch` with hot reload. Hand-author a `baseline` layout from the room table.
✅ Done when: editing YAML produces instant floor plans + schedule; the experimentation loop is live.

**Phase 3 — IFC generation** *(~1–2 days)* ← **the spec's "first milestone"**
IfcOpenShell builder: project/site/building/storeys, `IfcSpace` per room (area, name), `IfcWallStandardCase` from walls, `IfcSlab` floors, `IfcDoor`/`IfcWindow` in openings, materials + **property sets carrying healthy-home metadata** (VOC-free, EMF, fire rating, etc.), feet→m. `ifcopenshell.validate` clean.
✅ Done when: `rivendell ifc baseline` → valid IFC4 that opens in any IFC viewer.

**Phase 4 — 3D visualization** *(~1 day)*
IFC→GLB; local web viewer with hot reload; optional Blender/Bonsai import for renders.
✅ Done when: `rivendell glb` → 3D massing in the browser; outer loop complete.

**Phase 5 — Variants & iteration UX** *(~1–2 days)*
`new-variant` (fork program/layout), `compare` (side-by-side plans + schedule diff + rationale), a variant index page. Document the Claude-driven edit workflow.
✅ Done when: generate/compare A/B/C concepts quickly.

**Phase 6 — Constraint reasoning + sun studies** *(stretch)*
Encode site/constraint checks (FAR, lot coverage, daylight plane, setbacks, max height) as validators with pass/fail + tradeoff hints; Blender sun studies for Palo Alto (lat/long + orientation from `site.yaml`).
✅ Done when: "does this fit Palo Alto R-1?" is answered automatically; solar/daylight visuals exist.

**Phase 7 — Architect handoff export** *(stretch)*
SVG→PDF plan sets, schedules, IFC, design-intent + site-assumptions, renders → a single handoff bundle.
✅ Done when: `rivendell handoff <variant>` produces an architect-ready package.

**Phase 8 — Assisted auto-layout** *(stretch, optional)*
Adjacency graph → rough placement (rectpack / OR-tools / slicing) → Claude refines. Only if you want to generate *hundreds* of concepts with less manual placement.

---

## 6. Decisions to confirm

1. **Layout authoring (MVP):** AI/hand-authored coordinates validated by code *(recommended — fastest to value)* vs. invest early in an auto-layout solver (Phase 8). → recommend the former.
2. **Geometry fidelity:** rectilinear footprints for MVP (covers ~all residential massing; spiral stair / curves as footprint placeholders) vs. full curved geometry now. → recommend rectilinear.
3. **3D viewer:** web-ifc (fast, hot-reload, in-browser — best for the loop) vs. Blender/Bonsai (rich renders, slower). → recommend web-ifc for the loop + Blender for final renders/sun.
4. **Commit generated artifacts?** Commit SVG plans + schedules (small, diffable); gitignore GLB/binaries. → recommend yes for SVG/schedules.
5. **Units:** internal feet, IFC meters. → confirm.
6. **Vertical alignment:** how strictly to enforce stacking across levels (plumbing stacks, bearing) — the home spec cares (cast-iron stacks, structure). → add a vertical-alignment validator in Phase 5/6.

---

## 7. Suggested first step

Phase 0 + 1 together: scaffold the repo and extract `custom-home-build-spec-3.md` into the YAML data model. That immediately makes the home spec machine-readable and lays the foundation for everything else. Then Phase 2 lights up the live 2D loop. Work on a branch; review the schema before the compiler is built.

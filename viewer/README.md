# viewer/ — 3D web viewer (Phase 4)

Placeholder for the in-browser **web-ifc / @thatopen/components** GLB viewer with
hot reload — the fast outer loop for inspecting massing in 3D.

Not built yet. Lands in **Phase 4** (after IFC generation in Phase 3). The decision
(per IMPLEMENTATION-PLAN.md §6) is **web-ifc first** for the loop, Blender/Bonsai
later for renders and sun studies.

When implemented this will be a tiny static page that loads
`projects/<name>/variants/<id>/out/model.glb` and live-reloads on rebuild.

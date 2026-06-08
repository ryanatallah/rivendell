"""rivendell — compile a structured custom-home spec into plans, schedules, IFC and 3D.

Source of truth is structured YAML (canonical, in Git). The package compiles it
along two paths:

    YAML ──► 2D floor plans (SVG) + area schedule + validation   (inner loop, <1s)
         └─► IFC4 ──► GLB ──► 3D viewer / Blender renders          (outer loop)

Phase 0/1 (this milestone): the schema + data model + `validate`. The 2D/IFC
compilers land in later phases.
"""

__version__ = "0.1.0"

# --- Units --------------------------------------------------------------------
# Internal geometry is stored in FEET (US residential ergonomics, matches the
# home spec). IFC uses SI, so we convert to METERS only at the IFC-export
# boundary. This is the single, centralized conversion point — never inline a
# magic 0.3048 anywhere else.
FEET_TO_METERS = 0.3048


def feet_to_meters(feet: float) -> float:
    """Convert a length in feet to meters (used only at the IFC-export boundary)."""
    return feet * FEET_TO_METERS

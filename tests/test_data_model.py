"""Golden tests: the hand-extracted custom-home spec loads and is schema-valid."""

import json

import pytest
from pydantic import ValidationError

from rivendell import FEET_TO_METERS, feet_to_meters
from rivendell.loader import load_project
from rivendell.schema import Room, emit_json_schemas


def test_custom_home_loads(custom_home_path):
    proj = load_project(custom_home_path)
    assert proj.name == "custom-home"
    assert {lvl.name for lvl in proj.levels.levels} == {"Basement", "Main", "Upper"}
    assert len(proj.program.rooms) == 27


def test_every_room_sits_on_a_declared_level(custom_home_path):
    proj = load_project(custom_home_path)
    level_names = proj.levels.names
    assert all(r.level in level_names for r in proj.program.rooms)


def test_bedroom_and_bath_tally(custom_home_path):
    proj = load_project(custom_home_path)
    assert proj.program.bedroom_count == 4  # §1B confirmed
    assert proj.program.full_bath_count == 4  # §13
    assert proj.program.half_bath_count == 1  # §13 (powder) -> 4.5 baths


def test_level_areas_reconcile_for_basement_and_main(custom_home_path):
    proj = load_project(custom_home_path)
    # Basement and Main are authored to hit their §2 targets exactly.
    assert proj.program.level_target_sf("Basement") == pytest.approx(1450)
    assert proj.program.level_target_sf("Main") == pytest.approx(1750)


def test_strict_schema_rejects_unknown_keys():
    with pytest.raises(ValidationError):
        Room.model_validate({"name": "x", "level": "Main", "type": "office", "bogus_field": 1})


def test_bath_room_requires_bath_kind():
    # A type=bath room with no bath_kind is invalid (would silently miscount otherwise).
    with pytest.raises(ValidationError):
        Room.model_validate({"name": "x", "level": "Main", "type": "bath"})


def test_non_bath_room_rejects_bath_kind():
    with pytest.raises(ValidationError):
        Room.model_validate({"name": "x", "level": "Main", "type": "office", "bath_kind": "full"})


def test_units_conversion():
    assert feet_to_meters(10) == pytest.approx(3.048)
    assert FEET_TO_METERS == pytest.approx(0.3048)


def test_json_schema_emission(tmp_path):
    written = emit_json_schemas(tmp_path)
    assert len(written) == 5
    for p in written:
        doc = json.loads(p.read_text())
        assert "properties" in doc or "$defs" in doc

    # The Program schema must actually describe the Room shape, not just be a
    # non-empty doc — guards against emitting the wrong/stub model.
    program = next(p for p in written if p.name == "program.schema.json")
    program_text = program.read_text()
    assert "rooms" in program_text
    assert "bath_kind" in program_text

"""Phase 2: layout geometry validation, rendering, and schedule."""

import pytest

from rivendell.layout import load_layout, room_area, validate_layout
from rivendell.loader import load_project
from rivendell.plan2d import render_plans
from rivendell.schedule import build_schedule
from rivendell.schema.layout_models import Box, Layout, LayoutRoom, LevelLayout


def _basement_layout(rooms: list[LayoutRoom], envelope_w: float = 50, envelope_h: float = 30):
    return Layout(
        project="custom-home",
        variant="t",
        levels=[
            LevelLayout(
                level="Basement",
                envelope=[Box(x=0, y=0, w=envelope_w, h=envelope_h)],
                rooms=rooms,
            )
        ],
    )


def test_baseline_layout_validates(custom_home_path):
    proj = load_project(custom_home_path)
    layout = load_layout(custom_home_path / "variants" / "baseline")
    report = validate_layout(proj, layout)
    assert report.ok, [f"{f.check}: {f.message}" for f in report.errors]


def test_room_area_is_union_not_sum():
    # Adjacent boxes -> 200; overlapping boxes -> union 150 (not 200).
    adjacent = LayoutRoom(name="x", boxes=[Box(x=0, y=0, w=10, h=10), Box(x=10, y=0, w=10, h=10)])
    assert room_area(adjacent) == pytest.approx(200)
    overlapping = LayoutRoom(name="x", boxes=[Box(x=0, y=0, w=10, h=10), Box(x=5, y=0, w=10, h=10)])
    assert room_area(overlapping) == pytest.approx(150)


def test_overlap_is_an_error(custom_home_path):
    proj = load_project(custom_home_path)
    bad = _basement_layout(
        [
            LayoutRoom(name="Gym / workout", boxes=[Box(x=0, y=0, w=20, h=16)]),
            LayoutRoom(name="Mechanical room", boxes=[Box(x=10, y=0, w=20, h=16)]),  # overlaps Gym
        ]
    )
    report = validate_layout(proj, bad)
    assert not report.ok
    assert any(f.check == "overlaps" and f.severity == "error" for f in report.findings)


def test_room_outside_envelope_is_an_error(custom_home_path):
    proj = load_project(custom_home_path)
    bad = _basement_layout(
        [LayoutRoom(name="Gym / workout", boxes=[Box(x=15, y=0, w=20, h=16)])],  # spills past x=20
        envelope_w=20,
        envelope_h=20,
    )
    report = validate_layout(proj, bad)
    assert any(f.check == "envelope-fit" and f.severity == "error" for f in report.findings)


def test_layout_room_not_in_program_is_an_error(custom_home_path):
    proj = load_project(custom_home_path)
    bad = _basement_layout([LayoutRoom(name="Ballroom", boxes=[Box(x=0, y=0, w=10, h=10)])])
    report = validate_layout(proj, bad)
    assert any(f.check == "rooms-placed" and "not in program" in f.message for f in report.findings)


def test_render_and_schedule(custom_home_path, tmp_path):
    proj = load_project(custom_home_path)
    layout = load_layout(custom_home_path / "variants" / "baseline")

    svgs = render_plans(proj, layout, tmp_path)
    assert len(svgs) == 3
    for p in svgs:
        assert p.exists() and p.read_text().startswith("<?xml")

    df = build_schedule(proj, layout)
    assert len(df) == 27
    assert df["placed_sf"].notna().all()  # every program room placed -> all have area

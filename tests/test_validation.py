"""Validator behavior: the custom-home program passes (no errors) but surfaces
the known Upper-level area drift as a warning. Plus negative-path coverage so a
regression that stops reporting errors can't pass silently."""

import pytest
from typer.testing import CliRunner

from rivendell.cli import app
from rivendell.loader import ProjectLoadError, _parse
from rivendell.schema import Levels
from rivendell.validate import validate_project


def test_validate_passes_with_no_errors(custom_home_path):
    report = validate_project(custom_home_path)
    assert report.ok, [f"{f.check}: {f.message}" for f in report.errors]


def test_schema_and_level_checks_are_ok(custom_home_path):
    report = validate_project(custom_home_path)
    by_check = {f.check: f for f in report.findings}
    assert by_check["schema"].severity == "ok"
    assert by_check["level-integrity"].severity == "ok"
    assert by_check["bedroom-count"].severity == "ok"
    assert by_check["bath-tally"].severity == "ok"
    assert by_check["name-uniqueness"].severity == "ok"
    assert by_check["adjacency-resolve"].severity == "ok"


def test_upper_area_drift_is_warned(custom_home_path):
    report = validate_project(custom_home_path)
    area_findings = [f for f in report.findings if f.check == "area-reconcile"]
    upper = next(f for f in area_findings if f.message.startswith("Upper"))
    assert upper.severity == "warn"  # ~1,680 vs 1,500 target
    # Basement and Main reconcile exactly.
    basement = next(f for f in area_findings if f.message.startswith("Basement"))
    main = next(f for f in area_findings if f.message.startswith("Main"))
    assert basement.severity == "ok"
    assert main.severity == "ok"


def test_empty_project_reports_a_schema_error(tmp_path):
    report = validate_project(tmp_path)
    assert not report.ok
    assert any(f.check == "schema" and f.severity == "error" for f in report.findings)


def test_cli_validate_exits_nonzero_on_broken_project(tmp_path):
    # The build relies on this non-zero exit for CI to fail; exercise it.
    result = CliRunner().invoke(app, ["validate", str(tmp_path)])
    assert result.exit_code == 1


def test_loader_rejects_unknown_yaml_key(tmp_path):
    # extra="forbid" must reject typo'd keys at the FILE level, not just on Room.
    bad = tmp_path / "levels.yaml"
    bad.write_text("levels: []\nbogus_key: 1\n")
    with pytest.raises(ProjectLoadError):
        _parse(Levels, bad)

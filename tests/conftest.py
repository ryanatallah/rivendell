from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
CUSTOM_HOME = REPO_ROOT / "projects" / "custom-home"


@pytest.fixture
def custom_home_path() -> Path:
    return CUSTOM_HOME

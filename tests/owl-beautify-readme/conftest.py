from pathlib import Path
import subprocess
import sys

import pytest

SKILL = Path(__file__).resolve().parents[2] / "skills" / "owl-beautify-readme"


@pytest.fixture
def run_script():
    def run(name, *args, env=None):
        return subprocess.run(
            [sys.executable, str(SKILL / "scripts" / name), *map(str, args)],
            capture_output=True, text=True, env=env,
        )
    return run

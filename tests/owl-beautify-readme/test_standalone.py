import json
import shutil
import subprocess
import sys

from PIL import Image
from conftest import SKILL


def test_skill_runs_after_copying_without_repo(tmp_path):
    installed = tmp_path / "installed"
    shutil.copytree(SKILL, installed)
    assert not (installed / "docs").exists()
    assert not (installed / "tests").exists()

    def run(name, *args):
        result = subprocess.run(
            [sys.executable, str(installed / "scripts" / name), *map(str, args)],
            cwd=tmp_path, capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stderr

    readme = tmp_path / "README.md"
    readme.write_text("A plain README.\n")
    run("audit_readme.py", readme)
    source = tmp_path / "source.png"
    Image.new("RGBA", (20, 20), "red").save(source)
    subject = tmp_path / "subject.png"
    run("prepare_subject.py", source, subject)
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20" viewBox="0 0 40 20"><rect width="40" height="20" fill="black"/><image id="hero-subject" width="20" height="20"/></svg>')
    run("compose_hero.py", layout, subject, tmp_path / "hero.png")
    motion = tmp_path / "motion.svg"
    motion.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20" viewBox="0 0 40 20"><rect width="40" height="20" fill="black"/><rect id="box" x="10" width="10" height="10" fill="white"/></svg>')
    spec = tmp_path / "motion.json"
    spec.write_text(json.dumps({"width": 40, "fps": 6, "duration": 1, "layers": [{"id": "box", "enter": {"start": 0, "end": 0.4, "from": [-4, 0]}, "exit": {"start": 0.7, "end": 0.99, "to": [-4, 0]}}]}))
    run("render_motion_gif.py", motion, tmp_path / "hero.gif", "--spec", spec)
    assert Image.open(tmp_path / "hero.png").size == (40, 20)
    assert Image.open(tmp_path / "hero.gif").n_frames > 1


def test_native_image_tool_is_used_without_external_skill():
    entry = (SKILL / "SKILL.md").read_text()
    hybrid = (SKILL / "references" / "hybrid-svg-production.md").read_text()
    assert "first use a text-to-image tool already available" in hybrid
    assert "Do not require a separately installed Skill" in entry
    for forbidden in ("OPENAI_API_KEY", "IMAGE_API_KEY", "generate_image.py"):
        assert forbidden not in entry
        assert forbidden not in hybrid

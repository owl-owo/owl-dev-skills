import json
from PIL import Image


def test_renders_moving_gif(tmp_path, run_script):
    svg = tmp_path / "hero.svg"
    svg.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="80" height="40" viewBox="0 0 80 40"><rect width="80" height="40" fill="#111"/><rect id="card" x="25" y="10" width="20" height="20" fill="#fff"/></svg>')
    spec = tmp_path / "motion.json"
    spec.write_text(json.dumps({"width": 80, "fps": 8, "duration": 1, "layers": [{"id": "card", "enter": {"start": 0, "end": 0.4, "from": [-8, 0]}, "exit": {"start": 0.7, "end": 0.99, "to": [-8, 0]}}]}))
    output = tmp_path / "hero.gif"
    result = run_script("render_motion_gif.py", svg, output, "--spec", spec)
    assert result.returncode == 0, result.stderr
    with Image.open(output) as image:
        assert image.size == (80, 40)
        assert image.n_frames > 1
        image.seek(0)
        first = image.convert("RGBA").tobytes()
        image.seek(3)
        assert image.convert("RGBA").tobytes() != first


def test_invalid_motion_spec_reports_error(tmp_path, run_script):
    svg = tmp_path / "hero.svg"
    svg.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20"/>')
    spec = tmp_path / "motion.json"
    spec.write_text('{"fps": 0}')
    result = run_script("render_motion_gif.py", svg, tmp_path / "hero.gif", "--spec", spec)
    assert result.returncode != 0
    assert "fps" in result.stderr

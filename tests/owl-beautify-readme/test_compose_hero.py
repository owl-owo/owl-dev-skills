import pytest
from PIL import Image


@pytest.mark.parametrize("extension", ["png", "webp"])
def test_subject_is_placed_in_svg_slot(tmp_path, run_script, extension):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20" viewBox="0 0 40 20"><rect width="40" height="20" fill="white"/><image id="hero-subject" x="20" y="0" width="20" height="20"/></svg>')
    subject = tmp_path / "subject.png"
    Image.new("RGB", (20, 20), "red").save(subject)
    out = tmp_path / f"hero.{extension}"
    result = run_script("compose_hero.py", layout, subject, out)
    assert result.returncode == 0, result.stderr
    image = Image.open(out).convert("RGB")
    assert image.size == (40, 20)
    assert image.getpixel((30, 10))[0] > 240
    assert image.getpixel((30, 10))[1] < 20
    assert image.getpixel((5, 10))[1] > 240
    assert 'hero-subject' in layout.read_text()


def test_missing_slot_is_reported(tmp_path, run_script):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
    subject = tmp_path / "subject.png"
    Image.new("RGB", (2, 2)).save(subject)
    result = run_script("compose_hero.py", layout, subject, tmp_path / "hero.png")
    assert result.returncode != 0
    assert "hero-subject" in result.stderr


def test_duplicate_slots_are_rejected(tmp_path, run_script):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg"><image id="hero-subject"/><image id="hero-subject"/></svg>')
    subject = tmp_path / "subject.png"
    Image.new("RGB", (2, 2)).save(subject)
    result = run_script("compose_hero.py", layout, subject, tmp_path / "hero.png")
    assert result.returncode != 0
    assert "exactly one" in result.stderr


@pytest.mark.parametrize("extension", ["png", "webp"])
def test_local_layout_image_and_subject_are_both_visible(tmp_path, run_script, extension):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="40" height="20"><image xlink:href="logo%20blue.png" width="20" height="20"/><image id="hero-subject" x="20" width="20" height="20"/></svg>')
    logo = tmp_path / "logo blue.png"
    subject = tmp_path / "subject.png"
    Image.new("RGB", (20, 20), "blue").save(logo)
    Image.new("RGB", (20, 20), "red").save(subject)
    output = tmp_path / f"hero.{extension}"
    originals = {file: file.read_bytes() for file in (layout, logo, subject)}
    result = run_script("compose_hero.py", layout, subject, output)
    assert result.returncode == 0, result.stderr
    image = Image.open(output).convert("RGB")
    left, right = image.getpixel((10, 10)), image.getpixel((30, 10))
    assert left[2] > 230 and left[0] < 25
    assert right[0] > 230 and right[2] < 25
    assert all(file.read_bytes() == content for file, content in originals.items())


def test_missing_local_image_preserves_existing_output(tmp_path, run_script):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"><image href="missing.png"/><image id="hero-subject"/></svg>')
    subject = tmp_path / "subject.png"
    Image.new("RGB", (2, 2)).save(subject)
    output = tmp_path / "hero.png"
    output.write_bytes(b"existing")
    result = run_script("compose_hero.py", layout, subject, output)
    assert result.returncode != 0
    assert "missing.png" in result.stderr
    assert output.read_bytes() == b"existing"


@pytest.mark.parametrize("target", ["subject", "symlink", "hardlink", "layout_image"])
def test_output_cannot_overwrite_input(tmp_path, run_script, target):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"><image href="logo.png"/><image id="hero-subject"/></svg>')
    subject = tmp_path / "subject.png"
    logo = tmp_path / "logo.png"
    Image.new("RGB", (2, 2), "red").save(subject)
    Image.new("RGB", (2, 2), "blue").save(logo)
    original_subject, original_logo = subject.read_bytes(), logo.read_bytes()
    output = subject if target == "subject" else tmp_path / "output.png"
    if target == "symlink":
        output.symlink_to(subject)
    elif target == "hardlink":
        import os
        os.link(subject, output)
    elif target == "layout_image":
        output = logo
    result = run_script("compose_hero.py", layout, subject, output)
    assert result.returncode != 0
    assert "input" in result.stderr
    assert subject.read_bytes() == original_subject
    assert logo.read_bytes() == original_logo


def test_remote_image_is_rejected(tmp_path, run_script):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"><image href="https://example.com/logo.png"/><image id="hero-subject"/></svg>')
    subject = tmp_path / "subject.png"
    Image.new("RGB", (2, 2)).save(subject)
    result = run_script("compose_hero.py", layout, subject, tmp_path / "hero.png")
    assert result.returncode != 0
    assert "unsupported image reference" in result.stderr


def test_write_failure_preserves_existing_output(tmp_path, monkeypatch):
    import importlib.util
    import sys
    from pathlib import Path
    from conftest import SKILL

    layout, subject, output = tmp_path / "layout.svg", tmp_path / "subject.png", tmp_path / "output.png"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"><image id="hero-subject" width="20" height="20"/></svg>')
    Image.new("RGB", (2, 2)).save(subject)
    output.write_bytes(b"existing output")
    spec = importlib.util.spec_from_file_location("compose_hero", SKILL / "scripts/compose_hero.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(sys, "argv", ["compose_hero.py", str(layout), str(subject), str(output)])
    def fail_replace(self, target):
        raise OSError("simulated write failure")
    monkeypatch.setattr(Path, "replace", fail_replace)
    with pytest.raises(SystemExit):
        module.main()
    assert output.read_bytes() == b"existing output"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["layout.svg", "output.png", "subject.png"]


def test_invalid_embedded_image_is_rejected(tmp_path, run_script):
    layout = tmp_path / "layout.svg"
    layout.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"><image href="data:image/png;base64,broken"/><image id="hero-subject"/></svg>')
    subject = tmp_path / "subject.png"
    Image.new("RGB", (2, 2)).save(subject)
    result = run_script("compose_hero.py", layout, subject, tmp_path / "hero.png")
    assert result.returncode != 0

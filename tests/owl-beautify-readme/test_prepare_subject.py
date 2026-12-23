from PIL import Image


def test_color_key_removes_background_and_preserves_subject(tmp_path, run_script):
    source = tmp_path / "input.png"
    target = tmp_path / "subject.png"
    image = Image.new("RGBA", (3, 1), (0, 255, 0, 255))
    image.putpixel((1, 0), (255, 0, 0, 120))
    image.save(source)
    result = run_script("prepare_subject.py", source, target, "--key", "#00ff00", "--tolerance", "0")
    assert result.returncode == 0, result.stderr
    subject = Image.open(target)
    assert subject.getpixel((0, 0))[3] == 0
    assert subject.getpixel((1, 0)) == (255, 0, 0, 120)
    assert subject.getpixel((2, 0))[3] == 0


def test_invalid_color_is_reported(tmp_path, run_script):
    source = tmp_path / "input.png"
    Image.new("RGB", (2, 2)).save(source)
    result = run_script("prepare_subject.py", source, tmp_path / "out.png", "--key", "wrong-color")
    assert result.returncode != 0


def test_input_and_output_cannot_be_same_file(tmp_path, run_script):
    source = tmp_path / "subject.png"
    Image.new("RGB", (2, 2), "red").save(source)
    original = source.read_bytes()
    for output in (source, tmp_path / "link.png", tmp_path / "hardlink.png"):
        if output.name == "link.png":
            output.symlink_to(source)
        elif output.name == "hardlink.png":
            import os
            os.link(source, output)
        result = run_script("prepare_subject.py", source, output)
        assert result.returncode != 0
        assert "input file" in result.stderr
        assert source.read_bytes() == original


def test_write_failure_preserves_existing_output(tmp_path, monkeypatch):
    import importlib.util
    import sys
    from pathlib import Path
    import pytest
    from conftest import SKILL

    source, output = tmp_path / "source.png", tmp_path / "output.png"
    Image.new("RGB", (2, 2)).save(source)
    output.write_bytes(b"existing output")
    spec = importlib.util.spec_from_file_location("prepare_subject", SKILL / "scripts/prepare_subject.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(sys, "argv", ["prepare_subject.py", str(source), str(output)])
    def fail_replace(self, target):
        raise OSError("simulated write failure")
    monkeypatch.setattr(Path, "replace", fail_replace)
    with pytest.raises(SystemExit):
        module.main()
    assert output.read_bytes() == b"existing output"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["output.png", "source.png"]

def test_valid_image_and_missing_image_are_reported(tmp_path, run_script):
    readme = tmp_path / "README.md"
    image = tmp_path / "hero.svg"
    image.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><title>Hero</title></svg>')
    readme.write_text("![Hero](hero.svg)\n")
    assert run_script("audit_readme.py", readme).returncode == 0
    image.unlink()
    result = run_script("audit_readme.py", readme)
    assert result.returncode == 1
    assert "missing image" in result.stdout


def test_missing_alt_and_unsafe_svg_are_reported(tmp_path, run_script):
    (tmp_path / "hero.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"><script/></svg>')
    readme = tmp_path / "README.md"
    readme.write_text('<img src="hero.svg">')
    result = run_script("audit_readme.py", readme)
    assert result.returncode == 1
    assert "alt" in result.stdout
    assert "viewBox" in result.stdout
    assert "script" in result.stdout

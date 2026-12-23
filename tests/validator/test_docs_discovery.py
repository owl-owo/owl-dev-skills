import importlib.util
from pathlib import Path


def test_human_docs_cannot_look_like_skill_entry(tmp_path):
    repo = tmp_path
    skill = repo / "skills" / "owl-example"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: owl-example\ndescription: Example\n---\n")
    (repo / "README.md").write_text("[example](./skills/owl-example/SKILL.md)\n")
    docs = repo / "docs" / "owl-example"
    docs.mkdir(parents=True)
    ambiguous = docs / "SKILL.md"
    ambiguous.write_text("# Translation\n")

    validator_path = Path(__file__).resolve().parents[2] / "scripts" / "validate.py"
    spec = importlib.util.spec_from_file_location("validate", validator_path)
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)

    errors = validator.validate_repo(repo)
    assert any("docs/owl-example/SKILL.md" in error for error in errors)

    ambiguous.rename(docs / "guide-zh.md")
    assert validator.validate_repo(repo) == []

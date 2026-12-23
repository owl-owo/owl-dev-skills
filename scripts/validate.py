"""0-Token static validator for the owl-dev-skills personal Agent Skills repo.

Zero third-party dependencies (Python 3 stdlib only).

Checks:
1. `skills/` exists and every non-hidden child directory contains `SKILL.md`
   (enforces flat 1-level layout compatible with CC Switch / Agent Skills spec).
2. Each `SKILL.md` has valid YAML frontmatter:
   - `name` matches lowercase hyphenated pattern (`^[a-z0-9]+(?:-[a-z0-9]+)*$`)
   - `name` starts with required `owl-` prefix
   - `name` matches its parent directory name
   - `description` is non-empty and <= 1024 chars
3. Relative Markdown links in runtime Markdown, the root README, and docs exist.
   Runtime Markdown does not link to the human reading copies under `docs/`.
4. Human-facing docs must not contain files named `SKILL.md`.
5. `README.md` skill index links (`./skills/<name>/SKILL.md`) are in strict
   2-way sync with actual directories under `skills/`.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REL_LINK_RE = re.compile(
    r"""\[[^\]]+\]\((?:<([^>\n]+)>|([^<>\s)]+))(?:\s+["'][^"'\n]*["'])?\)"""
)
NON_RELATIVE_LINK_RE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|/|#)")
README_SKILL_RE = re.compile(r"\(\./skills/([^/)\s]+)/SKILL\.md\)")
REQUIRED_PREFIX = "owl-"
MAX_DESCRIPTION_LEN = 1024


def parse_frontmatter(text: str) -> dict[str, str]:
    """Minimal stdlib YAML frontmatter parser supporting folded/literal scalars."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}

    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}

    result: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []

    def _flush() -> None:
        if current_key is not None:
            result[current_key] = " ".join(part.strip() for part in buf if part.strip())

    for line in lines[1:end_idx]:
        if line and not line[0].isspace() and ":" in line:
            _flush()
            key, _, val = line.partition(":")
            current_key = key.strip()
            cleaned = val.strip()
            if cleaned in {">", ">-", "|", "|-"}:
                buf = []
            else:
                buf = [cleaned.strip("\"'")]
        elif current_key is not None:
            buf.append(line.strip())
    _flush()
    return result


def _validate_skill_file(skill_file: Path, repo_root: Path) -> tuple[str, list[str]]:
    errors: list[str] = []
    rel = str(skill_file.relative_to(repo_root))
    text = skill_file.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)

    name = fm.get("name", "")
    desc = fm.get("description", "")

    if not name or not SKILL_NAME_RE.match(name):
        errors.append(f"{rel}: frontmatter 缺少合法小写连字符 name (got {name!r})")
    else:
        if not name.startswith(REQUIRED_PREFIX):
            errors.append(f"{rel}: name ({name!r}) 必须以统一前缀 {REQUIRED_PREFIX!r} 开头")
        if name != skill_file.parent.name:
            errors.append(
                f"{rel}: frontmatter name ({name!r}) 与目录名 ({skill_file.parent.name!r}) 不一致"
            )

    if not desc:
        errors.append(f"{rel}: frontmatter 缺少非空 description")
    elif len(desc) > MAX_DESCRIPTION_LEN:
        errors.append(f"{rel}: description 超过 {MAX_DESCRIPTION_LEN} 字符上限 ({len(desc)})")

    return name, errors


def _validate_links(file: Path, repo_root: Path, *, runtime: bool = False) -> list[str]:
    errors: list[str] = []
    rel = file.relative_to(repo_root)
    docs_dir = repo_root / "docs"
    for bracketed, bare in REL_LINK_RE.findall(file.read_text(encoding="utf-8")):
        link = bracketed or bare
        if NON_RELATIVE_LINK_RE.match(link):
            continue
        path = re.split(r"[?#]", link, maxsplit=1)[0]
        if not path:
            continue
        target = (file.parent / unquote(path)).resolve()
        if not target.exists():
            errors.append(f"{rel}: 相对路径链接不存在 -> {link}")
        elif runtime and (target == docs_dir or docs_dir in target.parents):
            errors.append(f"{rel}: Skill 运行时链接指向中文阅读文档 -> {link}")
    return errors


def validate_repo(repo_root: Path) -> list[str]:
    """Validate the entire skills repository and return a list of error messages."""
    errors: list[str] = []

    skills_dir = repo_root / "skills"
    actual_skill_dirs: set[str] = set()
    seen_names: set[str] = set()

    if not skills_dir.is_dir():
        errors.append("缺少根目录 skills/")
    else:
        children = sorted(
            p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(".")
        )
        if not children:
            errors.append("skills/ 下未发现任何 Skill 目录")

        for child in children:
            actual_skill_dirs.add(child.name)
            skill_file = child / "SKILL.md"
            if not skill_file.is_file():
                errors.append(
                    f"skills/{child.name}/ 缺少顶层 SKILL.md（CC Switch 要求 skills/<name>/SKILL.md 单层扁平）"
                )
                continue

            name, file_errors = _validate_skill_file(skill_file, repo_root)
            errors.extend(file_errors)
            for markdown_file in sorted(child.rglob("*.md")):
                errors.extend(_validate_links(markdown_file, repo_root, runtime=True))
            if name:
                if name in seen_names:
                    errors.append(f"skills/{child.name}/SKILL.md: 重复的 skill name {name!r}")
                else:
                    seen_names.add(name)

    readme_file = repo_root / "README.md"
    if not readme_file.is_file():
        errors.append("缺少根目录 README.md")
    else:
        readme_text = readme_file.read_text(encoding="utf-8")
        errors.extend(_validate_links(readme_file, repo_root))
        indexed_skills = set(README_SKILL_RE.findall(readme_text))
        missing_in_readme = sorted(actual_skill_dirs - indexed_skills)
        stale_in_readme = sorted(indexed_skills - actual_skill_dirs)
        if missing_in_readme:
            errors.append(
                f"README.md 索引表缺少以下 Skill 链接: {', '.join(missing_in_readme)}"
            )
        if stale_in_readme:
            errors.append(
                f"README.md 索引表存在无效/已删除的 Skill 链接: {', '.join(stale_in_readme)}"
            )

    for markdown_file in sorted((repo_root / "docs").rglob("*.md")):
        if markdown_file.name == "SKILL.md":
            errors.append(
                f"{markdown_file.relative_to(repo_root)}: 中文文档不能命名为 SKILL.md，避免被误识别为 Skill"
            )
        errors.extend(_validate_links(markdown_file, repo_root))
    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    errors = validate_repo(repo_root)
    if errors:
        print("[SKILLS-INVALID] 校验失败：", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    skills_count = len(
        [p for p in (repo_root / "skills").iterdir() if p.is_dir() and not p.name.startswith(".")]
    )
    print(f"[validate] OK: {skills_count} 个 owl-* Skill 及 README.md 双向索引校验通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

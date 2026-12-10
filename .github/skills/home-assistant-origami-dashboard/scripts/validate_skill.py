#!/usr/bin/env python3
"""Validate dashboard skill metadata, local Markdown links, and YAML examples."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[4]
SKILL_DIR = ROOT / ".github" / "skills" / "home-assistant-origami-dashboard"
SKILL_FILE = SKILL_DIR / "SKILL.md"
AGENT_FILE = ROOT / ".github" / "agents" / "home-assistant-dashboard.agent.md"
REQUIRED_AGENT_TOOLS = ["read", "search", "edit"]
REQUIRED_AGENT_SKILLS = ["home-assistant-origami-dashboard"]


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT)}: missing YAML frontmatter")

    _, frontmatter, body = text.split("---", 2)
    try:
        metadata = yaml.safe_load(frontmatter)
    except yaml.YAMLError as error:
        fail(f"{path.relative_to(ROOT)}: invalid frontmatter: {error}")
    if not isinstance(metadata, dict):
        fail(f"{path.relative_to(ROOT)}: frontmatter must be a mapping")
    for field in ("name", "description"):
        if not isinstance(metadata.get(field), str) or not metadata[field].strip():
            fail(f"{path.relative_to(ROOT)}: missing required {field!r}")
    return metadata, body


def validate_metadata() -> None:
    skill, _ = read_frontmatter(SKILL_FILE)
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill["name"]):
        fail(f"{SKILL_FILE.relative_to(ROOT)}: skill name must be lowercase kebab-case")
    if len(skill["name"]) > 64:
        fail(f"{SKILL_FILE.relative_to(ROOT)}: skill name exceeds 64 characters")

    agent, _ = read_frontmatter(AGENT_FILE)
    if agent.get("tools") != REQUIRED_AGENT_TOOLS:
        fail(
            f"{AGENT_FILE.relative_to(ROOT)}: expected tools "
            f"{REQUIRED_AGENT_TOOLS!r}, got {agent.get('tools')!r}"
        )
    if agent.get("strict-tools-list") is not True:
        fail(f"{AGENT_FILE.relative_to(ROOT)}: strict-tools-list must be true")
    if agent.get("skills") != REQUIRED_AGENT_SKILLS:
        fail(
            f"{AGENT_FILE.relative_to(ROOT)}: expected skills "
            f"{REQUIRED_AGENT_SKILLS!r}, got {agent.get('skills')!r}"
        )


def markdown_files() -> list[Path]:
    files = [ROOT / "README.md"]
    files.extend((ROOT / ".github" / "agents").glob("*.agent.md"))
    files.extend((ROOT / ".github" / "skills").rglob("*.md"))
    return [path for path in files if path.is_file()]


def validate_yaml_examples() -> int:
    count = 0
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"```yaml\s*(.*?)```", text, flags=re.DOTALL):
            count += 1
            try:
                yaml.safe_load(match.group(1))
            except yaml.YAMLError as error:
                line = text.count("\n", 0, match.start()) + 1
                fail(f"{path.relative_to(ROOT)}:{line}: invalid YAML example: {error}")
    if not count:
        fail("No fenced YAML examples found")
    return count


def markdown_anchors(text: str) -> set[str]:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    anchors = set(re.findall(r"<a\s+(?:name|id)=[\"']([^\"']+)", text, flags=re.I))
    used: dict[str, int] = {}
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, flags=re.M):
        title = re.sub(r"`([^`]*)`", r"\1", heading)
        title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)
        slug = re.sub(r"[^\w-]", "", re.sub(r"\s+", "-", title.lower()))
        occurrence = used.get(slug, 0)
        used[slug] = occurrence + 1
        anchors.add(slug if occurrence == 0 else f"{slug}-{occurrence}")
    return anchors


def validate_local_links() -> int:
    checked = 0
    link_pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")

    for source in markdown_files():
        text = source.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for raw_target in link_pattern.findall(text):
            target_text = raw_target.strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(target_text)
            if parsed.scheme or parsed.netloc:
                continue

            relative = unquote(parsed.path)
            target = (source.parent / relative).resolve() if relative else source.resolve()
            try:
                target.relative_to(ROOT.resolve())
            except ValueError:
                fail(f"{source.relative_to(ROOT)}: link escapes repository: {target_text}")
            if not target.exists():
                fail(f"{source.relative_to(ROOT)}: broken local link: {target_text}")
            if parsed.fragment and target.is_file() and target.suffix.lower() == ".md":
                fragment = unquote(parsed.fragment)
                if fragment not in markdown_anchors(target.read_text(encoding="utf-8")):
                    fail(
                        f"{source.relative_to(ROOT)}: missing anchor "
                        f"{fragment!r} in {target.relative_to(ROOT)}"
                    )
            checked += 1
    return checked


def main() -> None:
    validate_metadata()
    yaml_count = validate_yaml_examples()
    link_count = validate_local_links()
    print(
        "Validation passed: skill/agent frontmatter, "
        f"{yaml_count} YAML examples, and {link_count} local Markdown links."
    )


if __name__ == "__main__":
    main()

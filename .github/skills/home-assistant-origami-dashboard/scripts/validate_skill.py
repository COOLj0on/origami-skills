#!/usr/bin/env python3
"""Validate dashboard skill metadata, documentation links, and dashboard examples."""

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
MODULE_MATRIX = SKILL_DIR / "references" / "module-matrix.md"
EXAMPLE_MANIFEST = SKILL_DIR / "examples" / "manifest.yaml"
REQUIRED_AGENT_TOOLS = ["read", "search", "edit"]
REQUIRED_AGENT_SKILLS = ["home-assistant-origami-dashboard"]
ENTITY_ID = re.compile(r"^[a-z0-9_]+\.[a-z0-9_]+$")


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


def walk_dashboard(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk_dashboard(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_dashboard(child)


def validate_dashboard_examples() -> int:
    try:
        manifest = yaml.safe_load(EXAMPLE_MANIFEST.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        fail(f"{EXAMPLE_MANIFEST.relative_to(ROOT)}: invalid YAML: {error}")
    if not isinstance(manifest, dict) or not isinstance(manifest.get("examples"), list):
        fail(f"{EXAMPLE_MANIFEST.relative_to(ROOT)}: expected an examples list")

    matrix_text = MODULE_MATRIX.read_text(encoding="utf-8")
    known_modules = set(re.findall(r"`(origami_[a-z0-9_]+)`", matrix_text))
    seen_files: set[Path] = set()

    for entry in manifest["examples"]:
        if not isinstance(entry, dict):
            fail(f"{EXAMPLE_MANIFEST.relative_to(ROOT)}: each example must be a mapping")
        filename = entry.get("file")
        if not isinstance(filename, str):
            fail(f"{EXAMPLE_MANIFEST.relative_to(ROOT)}: example is missing a file path")

        example_path = (SKILL_DIR / filename).resolve()
        try:
            example_path.relative_to(SKILL_DIR.resolve())
        except ValueError:
            fail(f"{EXAMPLE_MANIFEST.relative_to(ROOT)}: example path escapes skill directory")
        if not example_path.is_file() or example_path.suffix.lower() not in {".yaml", ".yml"}:
            fail(f"{EXAMPLE_MANIFEST.relative_to(ROOT)}: missing YAML example {filename!r}")
        if example_path in seen_files:
            fail(f"{EXAMPLE_MANIFEST.relative_to(ROOT)}: duplicate example {filename!r}")
        seen_files.add(example_path)

        try:
            dashboard = yaml.safe_load(example_path.read_text(encoding="utf-8"))
        except yaml.YAMLError as error:
            fail(f"{example_path.relative_to(ROOT)}: invalid dashboard YAML: {error}")
        if (
            not isinstance(dashboard, dict)
            or not isinstance(dashboard.get("views"), list)
            or not dashboard["views"]
        ):
            fail(f"{example_path.relative_to(ROOT)}: expected a Lovelace dashboard with views")

        entities: set[str] = set()
        modules: set[str] = set()
        for view_index, view in enumerate(dashboard["views"], start=1):
            if not isinstance(view, dict):
                fail(f"{example_path.relative_to(ROOT)}: view {view_index} must be a mapping")
            if not isinstance(view.get("cards"), list) and not isinstance(view.get("sections"), list):
                fail(
                    f"{example_path.relative_to(ROOT)}: view {view_index} must define cards "
                    "or sections"
                )
            popup_hashes: list[str] = []
            navigation_hashes: set[str] = set()
            for node in walk_dashboard(view):
                for key in ("entity", "entity_id", "entities"):
                    value = node.get(key)
                    values = value if isinstance(value, list) else [value]
                    for entity_id in values:
                        if isinstance(entity_id, str) and ENTITY_ID.fullmatch(entity_id):
                            entities.add(entity_id)
                module_list = node.get("modules")
                if isinstance(module_list, list):
                    modules.update(module for module in module_list if isinstance(module, str))
                if node.get("card_type") == "pop-up":
                    popup_hash = node.get("hash")
                    if not isinstance(popup_hash, str) or not popup_hash.startswith("#"):
                        fail(
                            f"{example_path.relative_to(ROOT)}: view {view_index} "
                            "pop-up card must declare a hash"
                        )
                    popup_hashes.append(popup_hash)
                navigation_path = node.get("navigation_path")
                if isinstance(navigation_path, str) and navigation_path.startswith("#"):
                    navigation_hashes.add(navigation_path)

            if len(popup_hashes) != len(set(popup_hashes)):
                fail(f"{example_path.relative_to(ROOT)}: duplicate pop-up hash in view {view_index}")
            missing_popups = navigation_hashes - set(popup_hashes)
            if missing_popups:
                fail(
                    f"{example_path.relative_to(ROOT)}: view {view_index} navigation hash "
                    f"has no matching pop-up: {', '.join(sorted(missing_popups))}"
                )

        declared_entities = entry.get("entities")
        declared_modules = entry.get("modules")
        if not isinstance(declared_entities, list) or set(declared_entities) != entities:
            fail(
                f"{example_path.relative_to(ROOT)}: entity references do not match "
                f"the manifest (found {sorted(entities)!r})"
            )
        if not isinstance(declared_modules, list) or set(declared_modules) != modules:
            fail(
                f"{example_path.relative_to(ROOT)}: Origami modules do not match "
                f"the manifest (found {sorted(modules)!r})"
            )
        unknown_modules = modules - known_modules
        if unknown_modules:
            fail(
                f"{example_path.relative_to(ROOT)}: modules missing from the module "
                f"matrix: {', '.join(sorted(unknown_modules))}"
            )

    yaml_examples = {
        path.resolve()
        for path in (SKILL_DIR / "examples").glob("*.yaml")
        if path.name != EXAMPLE_MANIFEST.name
    }
    if seen_files != yaml_examples:
        unlisted = sorted(path.relative_to(ROOT).as_posix() for path in yaml_examples - seen_files)
        missing = sorted(path.relative_to(ROOT).as_posix() for path in seen_files - yaml_examples)
        fail(f"Dashboard example manifest is out of sync (unlisted={unlisted}, missing={missing})")
    return len(seen_files)


def main() -> None:
    validate_metadata()
    yaml_count = validate_yaml_examples()
    link_count = validate_local_links()
    dashboard_count = validate_dashboard_examples()
    print(
        "Validation passed: skill/agent frontmatter, "
        f"{yaml_count} Markdown YAML examples, {dashboard_count} complete dashboard "
        f"examples, and {link_count} local Markdown links. "
        "Entity/module manifests and pop-up navigation hashes are consistent."
    )


if __name__ == "__main__":
    main()

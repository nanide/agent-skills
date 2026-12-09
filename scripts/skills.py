#!/usr/bin/env python3
"""Validate the Nanide skill collection."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path, PurePath
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
PROVIDERS = ("codex", "cursor", "claude")
ENTRY_POINTS = ("mode", "goal", "audit", "help", "setup")
RETIRED_SKILLS = ("poteto-pr-description", "nanide-pr-description", "nanide-pr")


class Invalid(ValueError):
    pass


@dataclass(frozen=True)
class Collection:
    root: Path
    skill_names: frozenset[str]


def read_json(path: Path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError) as error:
        raise Invalid(f"{path}: {error}") from error


def frontmatter(path: Path):
    try:
        import yaml
    except ImportError as error:
        raise Invalid("Install the declared dependencies with python3 -m pip install -r requirements.txt") from error
    try:
        text = path.read_text()
        lines = text.splitlines()
        if not lines or lines[0] != "---":
            raise Invalid(f"{path}: missing YAML frontmatter")
        end = lines.index("---", 1)
        data = yaml.safe_load("\n".join(lines[1:end]))
    except (OSError, ValueError, yaml.YAMLError) as error:
        raise Invalid(f"{path}: invalid YAML frontmatter: {error}") from error
    if not isinstance(data, dict):
        raise Invalid(f"{path}: frontmatter must be a mapping")
    name = data.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise Invalid(f"{path}: name must be lowercase kebab-case")
    if not isinstance(data.get("description"), str) or not data["description"].strip():
        raise Invalid(f"{path}: description must be nonempty text")
    return data


def config(path: Path):
    data = read_json(path)
    if not isinstance(data, dict) or set(data) != {"default_model", "panel_size", "roles"}:
        raise Invalid(f"{path}: expected default_model, panel_size, and roles")
    if type(data["panel_size"]) is not int or data["panel_size"] < 1:
        raise Invalid(f"{path}: panel_size must be a positive integer")
    if data["default_model"] not in ("auto", "inherit-parent"):
        raise Invalid(f"{path}: default_model must be auto or inherit-parent")
    if not isinstance(data["roles"], dict):
        raise Invalid(f"{path}: roles must be an object")
    for role, choice in data["roles"].items():
        if not role.strip():
            raise Invalid(f"{path}: empty role name")
        choices = choice if isinstance(choice, list) else [choice]
        if not choices:
            raise Invalid(f"{path}: empty panel for {role}")
        for item in choices:
            if item in ("auto", "inherit-parent"):
                continue
            if not isinstance(item, dict) or not set(item) <= {"model", "reasoning_effort"}:
                raise Invalid(f"{path}: invalid model choice for {role}")
            if not isinstance(item.get("model"), str) or not item["model"].strip():
                raise Invalid(f"{path}: missing model for {role}")
            if "reasoning_effort" in item and item["reasoning_effort"] not in ("low", "medium", "high", "xhigh", "max", "ultra", "minimal", "none"):
                raise Invalid(f"{path}: invalid reasoning_effort for {role}")
    return data


def is_private_workspace_path(path: PurePath) -> bool:
    return ".nanide-skills" in path.parts or "/.nanide/plans/" in f"/{path.as_posix()}/"


def source_paths(directory: Path, pattern: str):
    for path in directory.glob(pattern):
        if not is_private_workspace_path(path.relative_to(directory)):
            yield path


def alias_directory(name: str) -> str:
    return f"skills/aliases/nanide-{name}"


def launchers(root: Path):
    for name in ENTRY_POINTS:
        canonical = root / "skills" / name / "SKILL.md"
        description = frontmatter(canonical)["description"]
        yield root / alias_directory(name) / "SKILL.md", (
            f"---\nname: nanide-{name}\ndescription: {json.dumps(description, ensure_ascii=False)}\n"
            "---\n\n"
            f"Open and follow [Nanide {name.title()}](../../{name}/SKILL.md) for the original request. "
            "Resolve relative paths from that file and pass its absolute path to delegates. "
            "If it cannot be opened, report the attempted path and error.\n"
        )


def generate_launchers(root: Path):
    for path, content in launchers(root):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)


def load_collection(root: Path) -> Collection:
    root = root.resolve()
    aliases = dict(launchers(root))
    for path, content in aliases.items():
        if not path.is_file() or path.read_text() != content:
            raise Invalid(f"{path}: missing or stale launcher. Run python3 scripts/skills.py generate-launchers")
    names = set()
    for path in sorted(source_paths(root / "skills", "**/SKILL.md")):
        if path in aliases:
            continue
        data = frontmatter(path)
        expected = Path("skills") / data["name"] / "SKILL.md"
        if path != root / expected:
            raise Invalid(f"{path}: canonical skill must be at {expected}")
        if data["name"] in ENTRY_POINTS:
            if data.get("user-invocable", True) is not True:
                raise Invalid(f"{path}: entry points must be user-invocable")
        elif data.get("user-invocable") is not False:
            raise Invalid(f"{path}: helpers require user-invocable: false")
        names.add(data["name"])
    if not names:
        raise Invalid(f"{root}: no skills found")
    config(root / "agent-config.json")
    for provider in PROVIDERS:
        for name in ("config.json", "config.local.json"):
            path = root / "providers" / provider / name
            if path.exists() or path.is_symlink():
                config(path)
    return Collection(root, frozenset(names))


def validate_skill_names(collection: Collection):
    mapping = read_json(collection.root / "skill-names.json")
    if not isinstance(mapping, dict) or not mapping:
        raise Invalid("skill-names.json: expected a source-to-public skill registry")
    kebab = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
    for source, public in mapping.items():
        if not isinstance(source, str) or not kebab.fullmatch(source) or not isinstance(public, str) or not kebab.fullmatch(public):
            raise Invalid("skill-names.json: source and public IDs must be lowercase kebab-case")
        if source in RETIRED_SKILLS or public in RETIRED_SKILLS or public in {"pr", "pr-description"}:
            raise Invalid(f"skill-names.json: retired skill is reference material, not a public skill: {source}")
        if public.startswith("nanide-") or public == "setup-nanide-skills":
            raise Invalid(f"skill-names.json: public ID must use the short canonical name: {public}")
    names = collection.skill_names
    if len(set(mapping.values())) != len(mapping) or set(mapping.values()) != names:
        raise Invalid("skill-names.json: public IDs must be unique and exactly cover discovered skill names")
    obsolete = (set(mapping) - names) | set(RETIRED_SKILLS) | {"setup-nanide-skills"}
    obsolete.update("nanide-" + name for name in names)
    identifiers = "|".join(re.escape(name) for name in sorted(obsolete, key=len, reverse=True))
    selector = re.compile(rf"\$(?:{identifiers})(?![\w-])")
    local_path = re.compile(rf"(?:(?:\.\./)+|(?<![\w/])skills/)(?:{identifiers})/|/(?:{identifiers})/(?:SKILL\.md|(?:references|scripts|agents)/)")
    from markdown_it import MarkdownIt
    parser = MarkdownIt()
    documents = [collection.root / "README.md"]
    for folder in ("skills", "docs", "prompts"):
        documents.extend(source_paths(collection.root / folder, "**/*"))
    for path in documents:
        if not path.is_file() or path.suffix not in {".md", ".yaml", ".sh", ".ts", ".mjs"} or any(part in {"node_modules", ".git"} for part in path.relative_to(collection.root).parts):
            continue
        text = path.read_text()
        selectable = text if path.suffix == ".yaml" else ""
        if path.suffix == ".md":
            selectable = "\n".join(token.content for token in parser.parse(text) if token.type == "inline" or token.type == "fence" and token.info.strip() in {"", "text", "md", "markdown"})
        local_text = re.sub(r"https?://[^\s)>]+", "", text)
        if local_path.search(local_text) or selector.search(selectable):
            raise Invalid(f"{path}: obsolete local skill selector or path")


def markdown_links(root: Path):
    try:
        from markdown_it import MarkdownIt
    except ImportError as error:
        raise Invalid("Install the declared dependencies with python3 -m pip install -r requirements.txt") from error
    parser = MarkdownIt()
    documents = []
    for folder, directories, files in os.walk(root):
        directories[:] = [name for name in directories if not name.startswith(".") and name != "node_modules"]
        documents.extend(Path(folder) / name for name in files if name.endswith(".md") and not name.startswith("."))

    if any((directory / ".git").exists() for directory in (root, *root.parents)):
        result = subprocess.run(["git", "ls-files", "-z", "--", "*.md"], cwd=root, capture_output=True)
        if result.returncode:
            raise Invalid(f"Cannot list tracked Markdown: {os.fsdecode(result.stderr).strip()}")
        for entry in result.stdout.split(b"\0"):
            relative = Path(os.fsdecode(entry))
            if not any(part.startswith(".") for part in relative.parts):
                continue
            if is_private_workspace_path(relative) or {".audit", ".venv", "node_modules"}.intersection(relative.parts):
                continue
            path = root / relative
            if path.is_file():
                documents.append(path)
    parsed = {p: parser.parse(p.read_text()) for p in documents}
    errors = []
    for path, tokens in parsed.items():
        for token in tokens:
            for child in token.children or []:
                href = child.attrGet("href") if child.type == "link_open" else child.attrGet("src") if child.type == "image" else None
                if not href:
                    continue
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
                if not target.exists():
                    errors.append(f"{path.relative_to(root)}: missing local link {href}")
                elif url.fragment and target.suffix.lower() == ".md":
                    target_tokens = parsed.get(target) or parser.parse(target.read_text())
                    slugs = set()
                    counts = {}
                    for i, heading in enumerate(target_tokens):
                        if heading.type == "heading_open":
                            title = target_tokens[i + 1].content
                            title = re.sub(r"<[^>]+>", "", title).lower()
                            slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
                            n = counts.get(slug, 0)
                            counts[slug] = n + 1
                            slugs.add(f"{slug}-{n}" if n else slug)
                    slugs.update(re.findall(r'(?:id|name)=[\"\']([^\"\']+)[\"\']', target.read_text()))
                    if unquote(url.fragment) not in slugs:
                        errors.append(f"{path.relative_to(root)}: missing anchor {href}")
    return errors


def provider_boundaries(root: Path):
    errors = []
    provider_terms = re.compile(
        r"\b(?:codex|claude|openai|anthropic)\b|\.cursor\b"
        r"|\b(?:request_user_input(?:_async)?|AskUserQuestion|EnterPlanMode|ExitPlanMode)\b"
        r"|\b(?:TaskList|TaskGet|TaskCreate|TaskUpdate|CLAUDE_CODE_TASK_LIST_ID)\b"
        r"|\b(?:TodoWrite|todo_read|todo_write|updateTodosToolCall|update_plan)\b"
        r"|\b(?:mcp__codex_app__)?(?:list_attachments|create_attachment|open_in_codex)\b",
        re.IGNORECASE,
    )
    for directory in ("skills", "prompts"):
        for path in source_paths(root / directory, "**/*"):
            if path.is_symlink() or not path.is_file() or path.suffix not in {".md", ".yaml", ".json", ".sh", ".py", ".mjs", ".ts"}:
                continue
            relative = path.relative_to(root)
            if "node_modules" in relative.parts:
                continue
            if directory == "skills" and relative.parts[-2:] == ("agents", "openai.yaml"):
                errors.append(f"{relative}: provider metadata belongs in providers/")
                continue
            text = re.sub(r"https?://[^\s)>]+", "", path.read_text())
            # Adapter links identify their destination without prescribing provider behavior.
            text = re.sub(r"(?:\.\./)*providers/[^\s)`]+", "", text)
            if provider_terms.search(text) or path.suffix == ".md" and re.search(r"\bCursor\b", text):
                errors.append(f"{relative}: provider-specific instructions belong in providers/")
    return errors


def validate_entry_points(provider: str, native: dict, entry: dict | None = None) -> list[str]:
    if provider == "claude" and isinstance(native, dict) and {"skills", "commands"}.intersection(native):
        raise Invalid(".claude-plugin/plugin.json: declare only marketplace skills for discovery")
    if isinstance(entry, dict) and "commands" in entry:
        raise Invalid(f"{provider}: unexpected marketplace commands")
    manifest = entry if provider == "claude" else native
    if provider == "cursor":
        if isinstance(native, dict) and "commands" in native:
            raise Invalid("cursor: register the public aliases as skills")
        expected = ["./" + alias_directory(name) for name in ENTRY_POINTS]
    else:
        expected = [f"./skills/{name}" for name in ENTRY_POINTS]
    if not isinstance(manifest, dict) or manifest.get("skills") != expected:
        raise Invalid(f"{provider}: expected skills {expected}")
    return expected


def validate(collection: Collection):
    root = collection.root
    errors = markdown_links(root) + provider_boundaries(root)
    if (root / "plugin.json").exists():
        raise Invalid("Remove portable plugin.json to enable native discovery")
    try:
        from jsonschema import Draft202012Validator
    except ImportError as error:
        raise Invalid("Install the declared dependencies with python3 -m pip install -r requirements.txt") from error
    schema = read_json(root / "scripts/plugin.schema.json")
    validator = Draft202012Validator(schema)
    for provider in PROVIDERS:
        path = root / f".{provider}-plugin/plugin.json"
        manifest = read_json(path)
        errors.extend(f"{path}: {error.message}" for error in validator.iter_errors(manifest))
        if not isinstance(manifest, dict) or manifest.get("name") != "nanide" or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", str(manifest.get("version", ""))):
            errors.append(f"{path}: expected nanide identity and semantic version")
        entry = None
        if provider == "claude":
            marketplace = read_json(path.with_name("marketplace.json"))
            entries = marketplace.get("plugins") if isinstance(marketplace, dict) else None
            if not isinstance(entries, list) or len(entries) != 1:
                raise Invalid("claude: expected one marketplace entry")
            entry = entries[0]
        validate_entry_points(provider, manifest, entry)
    provenance = read_json(root / "upstream.json")
    if not isinstance(provenance, dict) or not isinstance(provenance.get("source"), str) or not provenance["source"].startswith("https://") or not re.fullmatch(r"[a-f0-9]{40}", provenance.get("commit", "")):
        errors.append("upstream.json: source URL and pinned upstream commit are required")
    validate_skill_names(collection)
    required = ("skills/mode/SKILL.md", "skills/mode/scripts/check-plan.mjs", "skills/mode/references/pr-titles.md", "skills/mode/references/pr-descriptions.md", "skills/mode/references/pr-metadata.md")
    for name in required:
        if not (root / name).is_file():
            errors.append(f"Missing required reference {name}")
    if errors:
        raise Invalid("\n".join(errors))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "generate-launchers"))
    args = parser.parse_args(argv)
    try:
        if args.command == "generate-launchers":
            generate_launchers(ROOT)
            return 0
        collection = load_collection(ROOT)
        validate(collection)
    except (Invalid, OSError, KeyError, TypeError) as error:
        print(str(error), file=sys.stderr)
        return 1
    print(f"Validated {len(collection.skill_names)} skills in {collection.root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

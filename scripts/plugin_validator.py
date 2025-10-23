#!/usr/bin/env python3
"""Lightweight validator for Claude Code plugin scaffolds.

Usage:
    python scripts/plugin_validator.py path/to/plugin-directory

Checks performed:
- Directory exists and contains `.claude-plugin/plugin.json`.
- Manifest has required fields (name, description, version, author/name).
- Manifest references (commands/skills/hooks) point to existing files.
- Hooks configuration references shell scripts that exist.
- MCP configuration points to resolvable scripts/binaries.
- Optional directories (`commands/`, `agents/`, `skills/`, `hooks/`, `mcp/`) warn if empty.
- Marketplace stub references the plugin by name.
- README.md contains installation instructions.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Iterable

REQUIRED_MANIFEST_KEYS = {"name", "description", "version", "author"}


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"❌ Invalid JSON in {path}: {exc}")


def validate_manifest(plugin_dir: Path) -> dict:
    manifest_path = plugin_dir / ".claude-plugin" / "plugin.json"
    if not manifest_path.exists():
        raise SystemExit("❌ Missing .claude-plugin/plugin.json")

    manifest = load_json(manifest_path)
    missing = REQUIRED_MANIFEST_KEYS - manifest.keys()
    if missing:
        raise SystemExit(f"❌ Missing required manifest keys: {', '.join(sorted(missing))}")

    author = manifest["author"]
    if not isinstance(author, dict) or "name" not in author or not author["name"]:
        raise SystemExit("❌ Manifest author section must include a non-empty 'name'")

    return manifest


def warn_if_empty(dir_path: Path, label: str) -> None:
    if dir_path.exists() and not any(dir_path.iterdir()):
        print(f"⚠️  {label} directory exists but is empty: {dir_path}")


def validate_marketplace(plugin_dir: Path, plugin_name: str) -> None:
    marketplace = plugin_dir / ".claude-plugin" / "marketplace.json"
    if not marketplace.exists():
        return
    data = load_json(marketplace)
    plugins = data.get("plugins") or []
    if not any(entry.get("name") == plugin_name for entry in plugins):
        print("⚠️  Marketplace stub does not reference the plugin by name.")


def validate_readme(plugin_dir: Path) -> None:
    readme = plugin_dir / "README.md"
    if not readme.exists():
        print("⚠️  README.md not found – consider adding installation instructions.")
    else:
        content = readme.read_text(encoding="utf-8")
        if "/plugin install" not in content:
            print("⚠️  README.md missing plugin installation snippet.")


def ensure_paths_exist(paths: Iterable[Path], description: str) -> None:
    missing = [str(path) for path in paths if not path.exists()]
    if missing:
        raise SystemExit(f"❌ Missing {description}: {', '.join(missing)}")


def manifest_reference_paths(plugin_dir: Path, relative_paths: Iterable[str]) -> list[Path]:
    paths = []
    for rel in relative_paths:
        candidate = plugin_dir / rel
        paths.append(candidate)
    return paths


def validate_manifest_references(plugin_dir: Path, manifest: dict) -> None:
    commands = manifest.get("commands") or []
    if commands:
        ensure_paths_exist(manifest_reference_paths(plugin_dir, commands), "command files referenced in manifest")

    skills = manifest.get("skills") or []
    if skills:
        ensure_paths_exist(manifest_reference_paths(plugin_dir, skills), "skill resources referenced in manifest")

    hooks = manifest.get("hooks") or []
    if hooks:
        ensure_paths_exist(manifest_reference_paths(plugin_dir, hooks), "hook files referenced in manifest")


def candidate_command_paths(raw: str, plugin_dir: Path) -> list[Path]:
    if not raw:
        return []

    candidates = []
    value_path = Path(raw)
    if value_path.is_absolute():
        candidates.append(value_path)

    if raw.startswith("./"):
        candidates.append(plugin_dir / raw[2:])
    else:
        candidates.append(plugin_dir / raw)
        candidates.append(plugin_dir / "hooks" / raw)
        candidates.append(plugin_dir / "mcp" / raw)

    return candidates


def validate_hooks_config(plugin_dir: Path) -> None:
    hooks_config = plugin_dir / "hooks" / "hooks.json"
    if not hooks_config.exists():
        return

    data = load_json(hooks_config)
    hooks = data.get("hooks") or []
    missing_scripts = []

    for hook in hooks:
        actions = hook.get("actions") or []
        for action in actions:
            if action.get("type") == "shell":
                command = action.get("command")
                candidates = candidate_command_paths(command, plugin_dir)
                if not any(path.exists() for path in candidates):
                    missing_scripts.append(command)

    if missing_scripts:
        raise SystemExit(
            "❌ Shell hook commands reference non-existent files: " + ", ".join(missing_scripts)
        )


def validate_mcp_configs(plugin_dir: Path) -> None:
    mcp_dir = plugin_dir / "mcp"
    if not mcp_dir.exists():
        return

    warnings = []
    for config_path in mcp_dir.glob("*.json"):
        config = load_json(config_path)
        args = config.get("args") or []

        candidate_files = []
        for arg in args:
            arg_path = Path(arg)
            if arg_path.is_absolute():
                candidate_files.append(arg_path)
            elif any(arg.startswith(prefix) for prefix in ("./", "../")):
                candidate_files.append((config_path.parent / arg).resolve())
            else:
                candidate_files.append(config_path.parent / arg)

        if candidate_files and not any(path.exists() for path in candidate_files):
            warnings.append(f"⚠️  MCP config {config_path.name} references a script that was not found (checked {candidate_files!r})")

    for warning in warnings:
        print(warning)


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python scripts/plugin_validator.py path/to/plugin-directory")
        raise SystemExit(1)

    plugin_dir = Path(sys.argv[1]).resolve()
    if not plugin_dir.exists() or not plugin_dir.is_dir():
        raise SystemExit(f"❌ Plugin directory not found: {plugin_dir}")

    print(f"🔍 Validating plugin: {plugin_dir}")
    manifest = validate_manifest(plugin_dir)
    plugin_name = manifest["name"]
    print("✅ Manifest OK")

    validate_manifest_references(plugin_dir, manifest)
    validate_hooks_config(plugin_dir)
    validate_mcp_configs(plugin_dir)

    warn_if_empty(plugin_dir / "commands", "Commands")
    warn_if_empty(plugin_dir / "agents", "Agents")
    warn_if_empty(plugin_dir / "skills", "Skills")
    warn_if_empty(plugin_dir / "hooks", "Hooks")
    warn_if_empty(plugin_dir / "mcp", "MCP")

    validate_marketplace(plugin_dir, plugin_name)
    validate_readme(plugin_dir)

    print("✅ Plugin scaffolding looks good. Test with /plugin marketplace add + /plugin install.")


if __name__ == "__main__":
    main()

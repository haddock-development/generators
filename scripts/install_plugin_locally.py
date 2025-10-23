#!/usr/bin/env python3
"""Copy a generated plugin into ~/.claude/plugins/<name> for local testing."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

CLAIUDE_PLUGINS = Path.home() / ".claude" / "plugins"


def load_manifest(plugin_dir: Path) -> dict:
    manifest_path = plugin_dir / ".claude-plugin" / "plugin.json"
    if not manifest_path.exists():
        raise SystemExit(f"Missing manifest: {manifest_path}")
    return json.loads(manifest_path.read_text(encoding="utf-8"))


def copy_plugin(plugin_dir: Path, target_root: Path, plugin_name: str) -> Path:
    target_dir = target_root / plugin_name
    if target_dir.exists():
        shutil.rmtree(target_dir)
    shutil.copytree(plugin_dir, target_dir)
    return target_dir


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python scripts/install_plugin_locally.py plugin_output/unpacked/<plugin-name>")
        raise SystemExit(1)

    plugin_dir = Path(sys.argv[1]).resolve()
    if not plugin_dir.exists() or not plugin_dir.is_dir():
        raise SystemExit(f"Plugin directory not found: {plugin_dir}")

    manifest = load_manifest(plugin_dir)
    plugin_name = manifest.get("name")
    if not plugin_name:
        raise SystemExit("Manifest missing plugin 'name'")

    CLIUDE_PLUGINS.mkdir(parents=True, exist_ok=True)
    target_dir = copy_plugin(plugin_dir, CLIUDE_PLUGINS, plugin_name)
    print(f"✅ Copied plugin to {target_dir}")
    print("You can now add it via:")
    print(f"  /plugin marketplace add {target_dir/ '.claude-plugin' / 'marketplace.json'}")

if __name__ == "__main__":
    main()

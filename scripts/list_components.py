#!/usr/bin/env python3
"""List generated components that can be reused by the plugin generator."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT_ROOT = ROOT / "component_output"

CATEGORIES = {
    "skills": "SKILL bundles",
    "mcp": "MCP server configs",
    "hooks": "Hook bundles",
    "output_styles": "Output styles",
    "slash_commands": "Slash command bundles",
    "agents": "Agent/Subagent bundles",
}

def describe_component(path: Path) -> dict:
    info = {"name": path.name}
    key_files = []
    for filename in ("SKILL.md", "hooks.json", "catalog-monitor.mcp.json", "ecommerce-longform.md"):
        matches = list(path.rglob(filename))
        if matches:
            key_files.append(str(matches[0].relative_to(path)))
    if key_files:
        info["key_files"] = key_files
    return info

def collect() -> dict:
    result = {}
    for category, label in CATEGORIES.items():
        folder = COMPONENT_ROOT / category
        if not folder.exists():
            continue
        items = [describe_component(path) for path in folder.iterdir() if path.is_dir()]
        if items:
            result[category] = {
                "label": label,
                "entries": items,
            }
    return result

def main() -> None:
    data = collect()
    if not data:
        print("{}")
        return
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()

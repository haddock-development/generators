# Claude Code Plugin Generator

Use this generator to scaffold complete Claude Code plugins without touching the skills factory prompt. Es setzt auf den Komponenten aus `component_generators/` (Skills, MCP-Server etc.) und integriert sie automatisch, wenn sie in `component_output/` bereitliegen.

## What it produces
- `.claude-plugin/plugin.json` with metadata, commands, skills, hooks, agents, and MCP servers as requested.
- Optional `commands/`, `agents/`, `skills/`, `hooks/`, and `mcp/` directories populated from lightweight templates.
- Local marketplace stub (`.claude-plugin/marketplace.json`) for testing.
- README and installation notes tailored to your plugin.

## How to use
1. Generiere zunächst optional Skills/MCP-Server via `component_generators/*` und speichere sie unter `component_output/<type>/`.
   Ein schneller Überblick über vorhandene Komponenten:
   ```bash
   python scripts/list_components.py
   ```
   (Der Plugin Generator kann diese Bausteine automatisch einbinden.)
2. Öffne `plugin-generator-prompt.md` in Claude Code.
3. Folge den sequenziellen Fragen – wähle optional ein Profil (Monitoring, Content, Automation, Custom). Der Generator erkennt vorhandene Komponenten und bindet sie ein.
4. Nach dem Lauf findest du den Scaffold unter `plugin_output/unpacked/<plugin-name>/` sowie das ZIP in `plugin_output/zip/`.
5. Installiere das Plugin (`/plugin marketplace add` + `/plugin install`), teste und iteriere.
   Optional kannst du das Plugin mit
   ```bash
   python scripts/install_plugin_locally.py plugin_output/unpacked/<plugin-name>
   ```
   direkt nach `~/.claude/plugins/<plugin-name>/` kopieren.

## Dependencies & references
- Plugin authoring guide: `claude_code_plugins_instructions/plugins.md`
- Example plugins: `claude_code_hooks_examples/monitoring-hooks-demo/plugins/`
- Skill examples for plugins: `claude_code_agent_skill_examples/`
- Component generators (Skills/MCP): https://github.com/haddock-development/generators

## Validation
Run the helper validator once the plugin is built (it now checks for manifest references, hook scripts, MCP targets, etc.):
```bash
python scripts/plugin_validator.py plugin_output/unpacked/<plugin-name>
```
Contribution ideas: add component templates, generator presets für typische Workflows, weitere Validator-Regeln oder automatische Post-Install-Skripte.

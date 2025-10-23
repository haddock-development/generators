# Component Generators

This folder collects reusable sub-generators that feed into the Plugin Generator (and other composable workflows).

## Available Generators
- `skills/skills-generator.md` – meta-prompt for building standalone Claude Skills (sourced from haddock-development/generators).
- `mcp/mcp-generator.md` – meta-prompt for Model Context Protocol servers (sourced from haddock-development/generators).
- `hooks/hooks-generator.md` – meta-prompt for monitoring & automation hooks.
- `output_styles/output-style-generator.md` – meta-prompt for reusable Claude Code output styles.
- `slash_commands/slash-command-generator.md` – meta-prompt for single + combined slash-command workflows.
- `agents/agent-generator.md` – meta-prompt für Claude Code agents/subagents.

Each generator produces output under `component_output/<type>/<name>/`. The Plugin Generator looks for these outputs when composing plugins.

### Usage Pattern
1. Open the desired generator prompt in Claude Code.
2. Follow the interactive steps to build a component.
3. Save the resulting directory under `component_output/<type>/<component-name>/`.
4. Run the Plugin Generator to assemble a plugin; it will detect and embed any prepared components.

Feel free to add more component generators (hooks, slash commands, tests, etc.) following the same structure.

Tipp: `python scripts/list_components.py` zeigt eine Zusammenfassung aller erzeugten Komponenten an.

# Agent/Subagent Component Generator

Use `agent-generator.md` to define reusable agents/subagents.

Outputs should include:
- `agents/<agent-name>.md`
- Optional `.claude/agents/<agent-name>.json`
- `reference/subagents-notes.md`
- Optional helper scripts or playbooks.

Store everything under `component_output/agents/<agent-name>/`. Der Plugin Generator bindet die Agenten ein, wenn entsprechende Optionen aktiviert sind.

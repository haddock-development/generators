# Hooks Component Generator

1. Use `hooks-generator.md` (or your own prompt) in Claude Code to collect hook requirements.
2. Output goes to `component_output/hooks/<hook-name>/`.
3. Include `hooks.json`, a README, and optional helper scripts/tests.
4. The Plugin Generator will import these hooks when requested.

Templates: `templates/log_failure.sh` ist ein simples Logging-Skript, das du als Ausgangspunkt verwenden kannst.

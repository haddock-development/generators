# Output Style Component Generator

Use the prompt in `output-style-generator.md` to capture formatting requirements and generate styles under `component_output/output_styles/<style-name>/`.

Each style should include:
- `<style-name>.md` with YAML frontmatter + detailed instructions.
- `reference/output-style-notes.md` summarizing usage.
- Optional `examples/` with before/after snippets.

Der Ordner `templates/` enthält eine Basisschablone (`style.md`), die du als Copy & Paste Ausgang nutzen kannst.

The Plugin Generator can import these styles when the Output Style option is enabled.

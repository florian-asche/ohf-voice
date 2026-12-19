<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Behavior

A documentation-only repository, no application code. Focus: the applications, their connections and how they work.

- `docs/architecture/connections.md`: how the applications are connected.
- `docs/components/<name>/behavior.md`: brief facts (links, latest version), connections and how it works.
- Two branches: `main` describes what exists today. `proposals` describes what should change (overview of topics and issues in the README; `docs/improvements/`: one page per topic, today vs. proposed, suggestions with their source).
- `main` has nothing about the future except the links to the other branches.
- How far each app and API is documented and checked is tracked in issues with the label `deep-dive`; open tasks have the label `todo`.
- Changes to the current state go to `main` and are merged from there into `proposals`.
- Versions and behavior are a snapshot. When a page is updated, the snapshot date and [docs/sources.md](docs/sources.md) are updated with it.
- `scripts/branch-switch.py` writes the switch between `main` and `proposals` at the top of the shared pages; the only code in the repository.

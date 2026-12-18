# Behavior

A documentation-only repository, no application code. Focus: the applications, their connections and how they work.

- `docs/architecture/connections.md`: how the applications are connected.
- `docs/components/<name>/behavior.md`: brief facts (links, latest version), connections and how it works.
- Three branches: `main` describes what exists today. `proposals` describes what should change (`docs/improvements/`: issues with status, today vs. proposed, suggestions with their source). `design/future-architecture` holds the overall design.
- `main` has nothing about the future except the links and the epic overview in the README (summary table, then topics per epic).
- Changes to the current state go to `main` and are merged from there into `proposals`.
- Versions and behavior are a snapshot. When a page is updated, the snapshot date and [docs/sources.md](docs/sources.md) are updated with it.

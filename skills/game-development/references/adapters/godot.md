# Adapter: Godot (detection-first stub)

Read when profile detects `project.godot`. Flesh out from the project's pinned
Godot version (check `project.godot` / `export_presets.cfg`) before using APIs —
Godot 3→4 renamed much of the API; examples must state their target version.

## Detect

- Version: `config_version` + feature tags in `project.godot`; language mix by
  files present (`.gd` GDScript, `.cs` C#/.NET, GDExtension folders).
- Layout: scenes (`.tscn`), resources (`.tres`), autoloads in project settings,
  code root recorded in profile (no universal `src/` assumption).

## Gate / checks (adapt to profile's recorded commands)

- Headless import/open: `godot --headless --import`
- Script check: `godot --headless --check-only` (4.x) on the project/scenes
- Tests: project's runner (GUT/gdUnit/headless script with non-zero exit on failure)

## Boundaries to map

Pure logic (plain objects/Resources holding numbers) vs nodes/scenes vs UI
(`Control`) vs audio buses. Keep tuning values in `.tres`/data resources, not
hardcoded in scenes/scripts (CCGS data-driven rule). Signals/groups for
cross-node events; avoid UI→rules calls.

## Version notes

- Stub status: detection + boundaries only. Before a Godot implementation
  task, expand this file (or a project-local adapter) with pinned-version
  patterns, verified against official docs for that version. Last reviewed 2026-12-28.

# Architecture

Update this file to match the actual project layout; do not force the template structure.

## Crate layout

- `src/main.rs` — app bootstrap
- `src/game/` — pure game rules and state
- `<engine adapters>/` — engine-facing systems layer (adapt paths to your engine)
- `src/ui/` — menus, HUD, overlays
- `src/audio/` — sound and music management
- `src/save/` — persistence
- `src/components/`, `src/resources/`, `src/states/` — ECS types

## Boundaries

- Gameplay rules must not depend on UI or rendering.
- Systems should be small and composable.
- Rendering reads game state; it does not mutate game rules.
- UI sends events/commands; it does not implement game logic.
- Audio reacts to events instead of owning game state.

## Dependency policy

- Pin compatible crate versions.
- Prefer official engine modules/features; add dependencies only with approval.
- Avoid unnecessary dependencies.
- Record significant dependency decisions in `docs/progress/DECISIONS.md`.

## Testing strategy

- Unit-test pure rules.
- Integration-test system behavior where practical.
- Verify manual gameplay behavior before completing visual/input tasks.

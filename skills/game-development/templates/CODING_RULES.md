# Coding Rules

## Language / engine

- Use the pinned engine/language versions from the project profile; check lockfiles before using newer APIs.
- Write modular code; avoid putting game logic in `main.rs`.
- Prefer clear types, small functions, and explicit state transitions.
- Avoid unnecessary crates and unsafe code.

## Engine ECS / scene rules (adapt to your engine)

- Follow ECS principles: resources for global state, components for data, systems for behavior.
- Separate gameplay logic, rendering, UI, and audio.
- Avoid creating entities every frame.
- Use events for cross-cutting notifications such as score, achievements, and audio.
- Keep input disabled while paused.

## Quality

- No TODO-only implementations or fake buttons.
- Every UI control must perform its intended action.
- Write unit tests for important rules and logic.
- Run the full test gate before marking work complete.
- Handle resizing, focus loss, corrupted saves, and missing assets gracefully.
- Prefer procedural/temporary assets over broken interfaces.

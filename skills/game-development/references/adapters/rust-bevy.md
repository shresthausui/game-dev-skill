# Adapter: Rust / Bevy

Read when the profile detects Cargo + Bevy. This adapter supplies the stack
facts the generic skills deliberately omit. **Check the pinned version first**
(manifest + `Cargo.lock`) — APIs differ across Bevy releases.

Contents: Layout pattern · Test gate · ECS rules · Headless/runtime checks

## Layout pattern (the separation other skills assume)

```text
src/
  game/        PURE RULES — no Bevy/UI/render imports (serde/plain types ok)
  systems/     Bevy ECS adapters: read resources, mutate via rules, emit events
  ui/          screens/HUD; emit events, never implement rules
  components/  marker/data components
  resources/   global state, stores (save IO lives here or a save/ module)
  states/      app/game state enums
  audio/       reacts to events; never owns game state
  save/, progression/   (when phases reach them)
main.rs        bootstrap/plugins/camera only — no rules dumped here
```

If a project instead uses one folder per feature, map onto the same
*boundaries* (rules/render/ui/audio separated) rather than forcing paths.

## Test gate

```sh
cargo fmt --check
cargo check
cargo test            # full; targeted: cargo test <name>
cargo build           # before any runtime launch
```

Pure-rule changes need unit tests beside the rules. Systems/UI changes need a
runtime smoke even when unit tests pass — Bevy query conflicts (B0001) and
state-gating bugs only panic/misbehave at runtime.

## ECS rules of thumb

- Resources = global state; components = data; systems = behaviour; events =
  cross-cutting notifications (feedback, sound, landing/clear hooks).
- Disjoint queries: overlapping `&mut`/`&` access over the same component type
  needs `With`/`Without` filters or split queries — verify with a startup run.
- Avoid spawn/despawn churn per frame; reuse sprites/entities; despawn
  hierarchies recursively for UI trees.
- Timers: gameplay on virtual time (`delta_secs`, pauses with the game);
  measurement only on real time. Never phase math on raw elapsed-after-pause.
- Input ignored outside the playing state; pause clears held/latched input.
- Resize/focus-loss handled gracefully; corrupted/missing saves load as defaults.

## Headless vs runtime checks

- Headless: `cargo test` for rules; deterministic seeds for bot playthroughs
  (drive rules directly or via the real event pipeline, labelled `seeded-run`).
- Runtime: `cargo run` (release for pacing), window-only capture, synthetic
  or real HID input, clean stderr. See `qa` skill for the full protocol.

## Version notes

- Written from a Bevy 0.15 / Rust 2024 project. Newer Bevy (0.16+) renamed
  several APIs (bundles, observers, UI layout details) — upstream Bevy skill
  examples targeting newer releases must be adapted, not pasted. When in
  doubt, check the project's lockfile and the matching Bevy docs/release notes.
- Last verified in this suite: 2026-12-27.

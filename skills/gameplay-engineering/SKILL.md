---
name: gameplay-engineering
description: >
  Implements game rules as a pure, testable core behind thin engine adapters:
  state machines, entities/spawning, movement/collision, scoring/economy,
  AI, camera, procedural generation, and deterministic seeded simulation.
  Use when writing or changing gameplay logic, game state, or systems code in
  any engine. Not for input binding devices (use input-and-controls), visual
  feel/juice (use gameplay-animation-smoothness), HUD/layout (use game-ui),
  or balance intent/numbers design (use game-design).
---

# Gameplay Engineering — rules pure, adapters thin

The pattern that makes every other skill cheaper: **game rules live in one
testable core with no rendering/UI/engine-scene dependencies; the engine
layer only translates input/events/state to and from that core.** Logic
tests then run headless, bots can play seeded runs, and feel/UI/audio work
can never silently change scoring or collision.

## When to use

- New/changed rules, state transitions, spawning, collision, scoring, AI,
  camera behaviour, procedural generation, save-state shape (with
  `save-and-progression` for IO).
- Refactors to restore the rules/adapters boundary.

**Not this skill:** device bindings (`input-and-controls`), tween/juice
presentation (`gameplay-animation-smoothness`), menus/HUD (`game-ui`),
*deciding* balance values (`game-design` — implement them as data here).

## Workflow

### 1. Inspect before editing

Locate: rules modules, adapter systems, event flow, existing tests, tuning
data files. Confirm the boundary map from the profile/adapter reference.
If rules are entangled with rendering/UI, state the smallest disentangling
step as part of the task (don't silently refactor beyond it).

### 2. Write the rule as pure state + transition

- Explicit state types + small transition functions; no hidden globals.
- Determinism where it matters: seeded RNG injected, not wall-clock/global
  random; same seed + inputs ⇒ same outcome (your bot-playtest foundation).
- Tuning values from data (design tables), with units; clamp/floor curves
  checked at max level, not just level 1.
- Events out (landed/cleared/scored) for presentation/audio; rules never
  import presentation to emit them.

### 3. Wire the thinnest adapter

Adapters translate: device input → action events (via `input-and-controls`),
tick (fixed timestep for simulation; interpolate rendering), state → scene.
Gameplay input gated by game state; timers pause with the game; restart
resets *all* pending state (timers, pending clears/spawns, latched input).

### 4. Test beside the rules, then exercise the wiring

Unit tests for every rule change (bounds, transitions, edge/spawn-blocked,
multi-event ordering). Then a runtime smoke — wiring bugs (query conflicts,
state gating, stale pending state) are invisible to unit tests. For balance
or AI changes add a seeded bot run: paired seeds before/after, report deltas
(see `references/SEEDED-BOTS.md`).

### 5. Performance sanity in the hot path

No per-frame allocation/spawn churn for long-lived things; pooled/reused
where the loop is hot. Measure before optimising (`game-performance`).

## Patterns

- **State machine first:** enumerate states + allowed transitions (incl.
  paused/restarting/game-over inputs) before systems code.
- **One owner per clock:** simulation time owned in one place; hit-stop/
  slow-mo, if any, modifies that owner and restores the pre-effect value.
- **Snapshot for presentation:** effects animate a snapshot of state at
  event time; rules move on immediately (or via an explicit phase timer in
  the rules — never via animation completion).
- **Idempotent settlement:** applying the same event twice (restart spam,
  double clicks, replayed prediction) must not double-score/double-spawn;
  guard with "already recorded" flags cleared only on reset.

## Gotchas

- **Rules in the scene/UI layer:** symptom untestable scoring, balance bugs
  only visible by playing → cause: logic in views/adapters → fix: extract
  pure transition + tests, adapter calls it.
- **Elapsed-time phase math:** animation/phase jumps after pause → cause:
  wall-clock elapsed instead of pausable delta → fix: virtual clock.
- **Stale pending state on restart:** ghost clears/spawns after reset →
  cause: reset missed a pending queue/timer → fix: enumerate pending state,
  reset test with restart-during-effect.
- **Unseeded randomness in rules:** flaky tests, unreproducible bugs →
  inject seeded RNG; log seed in every bot run.
- **Two systems writing one field:** flicker/order bugs → single owner +
  explicit ordering, verify at runtime.
- **Collision body = visual body:** juice moves the visual, physics breaks →
  presentation transforms never feed collision (see animation skill).

## Version notes

- Engine API specifics live in `game-development` adapters
  (the `game-development` skill's Rust/Bevy adapter is the worked example: `src/game/` pure
  rules, `src/systems/` ECS adapters, events between). Check pinned versions
  before using any API from memory. Reviewed 2026-12-28.

## Supporting files

- `references/SEEDED-BOTS.md` — deterministic bot playthroughs + paired-seed balance A/B.
- `references/CAMERA.md` — follow/deadzone/look-ahead/anti-clip patterns.
- `references/GAME-AI.md` — FSM vs behaviour tree vs utility/GOAP selection, steering/pathfinding.
- `references/PROCEDURAL-GEN.md` — seeded generation with reachability guarantees.
- `references/examples-blocky.md` — worked example: pure falling-block rules + ECS adapters.

## Definition of done

- [ ] Rule change is pure/testable; adapter is thin; values live in data.
- [ ] Unit tests cover transitions + edges; restart/pause pending-state tested.
- [ ] Runtime smoke exercised the wired path; bot/seeded run added if balance/AI changed.
- [ ] Test gate green (profile commands); evidence labelled.

# Worked example: falling-block rules core (BLOCKY ADVENTURE)

Illustrative patterns extracted 2026-12-28 from a Bevy 0.15 falling-block
game. Copy the *boundaries*, not the constants.

- **Pure core (`game/`)**: board (bounds/occupancy/line detection), pieces
  (7-bag shuffle), rotation+kicks, scoring (combo/level), game state
  (next-queue of 3, hold-once, lock delay with capped resets, difficulty
  gravity curves floored per profile). No Bevy imports; unit-tested.
- **Adapters (`systems/`)**: input latch (DAS), gravity owning the
  `Phase::Clearing` countdown (220–380ms honest pause so clears read before
  the next spawn), line-clear settlement, views/previews/animation timers.
  Restart clears pending clears + timers + latches — tested.
- **Events between layers**: UI emits actions (Play/Restart/SetDifficulty…);
  systems emit landed/cleared/level-up/game-over; audio reacts to a sound
  event channel and owns no state.
- **Determinism hooks ready for bots**: bag RNG injectable; gravity clamps
  catch-up to one step/frame (hitch backlog discarded) so headless and
  windowed runs agree.

Lesson: nearly every later fix (combo reset, stale-piece reuse, HUD gating)
was a one-line pure-rule change + test — because the boundary already existed.

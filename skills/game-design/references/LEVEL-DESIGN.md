# Level & campaign design

Contents: Player metrics · Gating & soft-locks · Pacing · Teaching beats

## Player metrics first

Measure the avatar verb in world units and write them down before placing
anything: speed, jump height/apex time (or grid-move timings), interaction
radius, camera bounds. Levels are built *from* these numbers; a level that
only works with assist/tech (coyote time, pixel-perfect inputs) is gated by
accident — test the no-assist path.

## Gating & soft-locks

- List every gate (door, ability, key, score threshold) and the verb/state
  it requires. Prove reachability: each required state is obtainable inside
  the level or guaranteed by earlier content.
- Soft-lock audit: enumerate fail states (stuck, resource-starved, one-way
  drops). Every soft-lock needs an escape (restart-to-checkpoint, reset,
  consumable) that needs no debug tools.
- Blockout first (greybox metrics), dress later; play the blockout blind.

## Pacing

Alternate tension/recovery; escalate one variable at a time so failures are
attributable in playtests. Teach each new verb on the safe side of its gate,
then use it for real, then combine it. Rhythm breaks (hubs, shops, quiet
rooms) are pacing tools, not filler.

## Puzzle/grid levels (see genres/puzzle.md)

Solver-check every authored level: solvable, intended solution length within
band, no unintended shortcuts (or intended ones recorded).

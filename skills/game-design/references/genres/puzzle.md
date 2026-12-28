# Genre cartridge: puzzle

Load only for puzzle/grid/match games. Adds invariants on top of `game-design`.

## Invariants

- **Deterministic rules core:** board/state transitions pure and unit-testable;
  rendering/animation never own rules (clear flashes animate a snapshot, they
  don't decide clears).
- **Fair randomness:** bag/shuffle/deal guarantees stated and tested over many
  draws (e.g. 7-bag style fairness beats raw RNG streaks for kids).
- **Solver-checked content:** authored levels proven solvable; intended
  solution exists, difficulty metadata (par moves/time) recorded.
- **Exact undo where promised:** undo restores full prior state (score,
  RNG/bag position, timers) — test undo-after-clear, undo-after-game-over-edge.
- **Cascade/scored events are data:** points/combos from one scoring function;
  simultaneous events resolved in a stated order, tested with multi-line/multi-
  match cases.
- **Hints don't lie:** hint solves from current state or says none exists.

## Worked example (this suite's origin project)

A falling-block game: 10×20 board, hidden spawn rows, ghost piece, hold-once,
lock delay with capped resets, line-clear flash over intact rows before
collapse, per-difficulty gravity curves with floors that must not flatline,
danger tint near top-out. Lessons extracted: pause/resume must freeze the
clear countdown safely; restart during a pending clear must leave no stale
state. (Origin: BLOCKY ADVENTURE — example only, not requirements.)

## Version notes

- Authored 2026-12-28 as the reference cartridge other genres imitate.

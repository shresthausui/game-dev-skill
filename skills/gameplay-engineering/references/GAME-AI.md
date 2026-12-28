# Game AI — choosing the smallest model that works

Contents: Selection · Perception & steering · Pathfinding · Debugging

## Selection (pick deliberately, state why in the spec)

| Model | Fits | Avoid when |
| --- | --- | --- |
| Finite-state machine | Few behaviours, clear phases (patrol/chase/stunned) | Combinatorial reactions |
| Behaviour tree | Reusable priority logic, designers authoring | Tiny one-off actors (FSM simpler) |
| Utility AI | Graded trade-offs (hunger vs danger vs goal) | Hard guarantees needed (thresholds must be hard) |
| GOAP/planner | Open-ended task composition | Budget/simplicity constraints of most indie games |

One job per body: an enemy with three behaviours tuned beats one with nine
foggy ones. Tune tell → recovery → cooldown before damage/HP (design rule).

## Perception & steering

Sensors (sight cone/range, hearing radius, last-seen memory with decay) feed
decisions; steering (seek/flee/arrive/separation) moves bodies through the
same collision rules as players. Debug-draw perception in dev builds
(labelled debug evidence only).

## Pathfinding

Navigation data generated/validated offline where possible; runtime A*/flow
with budgeted searches (stagger across frames, cache by target cell).
Moving-platform/dynamic-door changes must invalidate or version nav data —
stale nav is a classic soft-lock source (see `game-design` LEVEL-DESIGN).

## Debugging

Log decision inputs per tick on demand (why this action: winning scores/
states), replay by seed. "AI feels dumb" triage order: perception wrong →
state transitions wrong → steering/pathing wrong → tuning. Fix in that order.

# Seeded bot playthroughs & paired-seed A/B

Contents: When · Harness shape · Paired comparison · Reporting

## When

Balance/difficulty/AI/procgen changes; regression nets for rules too
stateful for unit tests; "did tuning help?" questions. Bots prove *logic*
outcomes under a seed — they never prove a human finds it fun (`natural-play`
still required for feel claims).

## Harness shape

1. Seed injected into rules RNG; bot drives the **real input/action pipeline**
   (actions, not teleports) where feasible — else label `debug-run`.
2. Fixed timestep; same scenario script (seed list, tick budget, bot policy).
3. Collect outcomes: win/lose, score/time distribution, soft-lock hits,
   invariant violations (assertions inside the run).

## Paired comparison

Same seed set before/after the change (paired seeds cancel shotgun variance):
report per-seed deltas + aggregate (mean, spread/standard error). A mean
improvement driven by 1 seed is a regression risk, not a win. Keep the seed
set fixed in the repo so future changes compare against the same baseline.

## Reporting

Every bot claim states: seeds, ticks/seed, bot policy version, evidence label
(`seeded-run`), and what a human still must check. Label altered-unlock/debug
sessions honestly — a teleported bot clear is not a natural clear.

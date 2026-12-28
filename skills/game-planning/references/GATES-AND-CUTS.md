# Gates, cuts, retros

Contents: Phase gate checklist · Cut-list format · Retro (5 lines)

## Phase gate checklist

Verdicts: **PASS / CONCERNS / FAIL / NOT ASSESSED** — if anything FAILs or is
NOT ASSESSED, the gate does not pass (rank FAIL > NOT ASSESSED > PASS).

- [ ] Every `[x]` task has gate output + observed behaviour (labelled evidence).
- [ ] Core loop playable start-to-finish by natural input (or labelled seeded/debug run + blocker).
- [ ] No fake buttons/TODO-only features reachable by players.
- [ ] Performance smoke on target profile (no obvious spikes in core path).
- [ ] Docs updated same-phase: status, roadmap, decisions changed.
- [ ] Cut list reviewed: deferred items still deferred for the stated reason?
- [ ] Next phase's first task is small + has acceptance criteria.

## Cut-list format

One row per cut: item · pain it removes · revive trigger (date, milestone, or
evidence). Review at every gate. A cut without a trigger is a deletion — say so.

## Retro (5 lines, in progress docs)

1. Shipped: …  2. Surprised us: …  3. Cut/changed: …
4. Biggest risk now: …  5. One process change for next phase: …

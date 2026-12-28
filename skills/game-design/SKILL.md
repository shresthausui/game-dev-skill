---
name: game-design
description: >
  Designs the player-facing rules of a game: core loop, mechanics specs,
  balance and difficulty curves, controls intent, progression, level/campaign
  structure, and accessibility requirements — written as a living one-page GDD
  plus a feature index synced to the code. Use when a mechanic, system,
  level, economy, or difficulty curve needs specifying, tuning intent, or a
  design review. Not for production phasing (use game-planning), implementing
  rules in code (use gameplay-engineering), or feel/juice polish (use
  gameplay-animation-smoothness).
---

# Game Design — rules the player feels, specified before they're coded

Design answers *what the player experiences and why it works*; planning
answers *when*, engineering answers *how in code*. A spec here is complete
when an implementer needs no chat history: inputs, rules, edge cases,
numbers-as-data, and how we'll know it works.

## When to use

- New/changed mechanic, system, level, economy, difficulty, progression.
- "This is too easy/hard/confusing" tuning requests needing intent, not guesses.
- Design review of an existing system or a proposed change's cascade.

**Not this skill:** roadmap/estimates (`game-planning`), code (`gameplay-engineering`),
input binding implementation (`input-and-controls` — this skill states intent,
that skill binds devices), juice/animation execution.

## Design lenses (use deliberately, name them in the spec)

- **MDA:** Mechanics (rules) → Dynamics (emergent behaviour in play) →
  Aesthetics (felt experience). Spec the target aesthetic, derive mechanics.
- **Flow:** challenge must track skill; state where boredom/frustration
  cliffs are and what ramps between them.
- **Competence/autonomy/relatedness (SDT):** why the player continues —
  mastery growth, meaningful choices, social/belonging hooks (online optional).
- **Audience reality:** age, motor/visual/cognitive constraints are design
  inputs with numbers (target sizes, reading level, session length), not vibes.

## Workflow

### 1. Spec the core loop and pillars' mechanical expression

Core loop diagram (verb → obstacle → reward → escalation) + failure state and
restart. Every pillar from the brief must appear as a *rule*, a *number*, or
a *presentation requirement* — otherwise it's decoration.

### 2. Write mechanics as data-ready specs

For each mechanic/system: purpose, inputs, rules, state transitions, edge
cases (pause, restart mid-effect, impossible states), tuning table (values
in a data file, with units), failure/soft-lock analysis, accessibility
alternatives, and the playtest hypothesis ("players will discover X within
Y seconds; measure Z"). Balance numbers live in data, never hardcoded.

### 3. Balance and difficulty explicitly

One scaler per difficulty axis (space, resources, or numbers — pick one
primary). Curves written down (table/formula + target times), tested with
seeded bot playthroughs or paired-seed comparisons where possible. Tune
*readability before numbers*: tell/recover/cooldown before damage/HP.
Difficulty profiles must not flatline (check late-game values, not level 2).

### 4. Levels/campaigns (if applicable)

Player metrics (speed/jump/tile size as applicable), gating logic with a
soft-lock check (every required path completable with granted verbs),
pacing/blockout order, teach-on-safe-side rule: introduce each verb where
failure is cheap. Reference: `references/LEVEL-DESIGN.md`.

### 5. Controls intent (handoffs to input-and-controls)

List actions (verbs), required properties (precision, simultaneity, repeat
behaviour), and audience constraints. Never bind devices here.

### 6. Living docs: one-page GDD + feature index

`templates/ONE_PAGE_GDD.md` stays ≤1 page per game (loop, pillars, systems
list, audience, platforms). Each system gets a short feature note
(`templates/FEATURE_NOTE.md`) in the project's design docs, indexed with
status (planned/spec'd/implemented/verified) and a link to its code/tests.
After implementing, update the note same-task; a spec that disagrees with
code is a bug in one of them — find out which.

### 7. Genre cartridge (load only if it fits)

`references/genres/` holds conditional genre rules. Load at most one primary
genre reference per task; it *adds* invariants, it doesn't replace this skill.
Authored now: `puzzle.md`. Others listed as stubs to grow from real projects.

## Gotchas

- **Spec by numbers alone:** "enemy HP 120" with no TTK/fantasy intent →
  fix: state the intended time-to-kill/readability, derive numbers.
- **Soft-lock by design:** gating assumes a verb/state the player may lack →
  fix: enumerate reachable states; test the no-coyote/no-assist path.
- **Difficulty flatline:** decay/floor math kills escalation by mid-game →
  plot the curve to max level before shipping values.
- **Hardcoded tuning:** numbers buried in code → untestable, untunable →
  data table + seeded comparisons.
- **Tutorial text instead of teaching:** mechanic explained, never practised
  safely → design the safe practice beat + the first real use.
- **Copying a reference game's numbers/art:** inspiration informs feel targets
  only; derive your own values/layouts (and note sources).

## Version notes

- Genre references carry their own version notes. Balance/math claims here are
  method, not engine facts. Adapted 2026-12-28 from CCGS (MDA/flow, data-driven
  values) and awesome-gamedev discipline/genre boundaries. Re-verify platform
  certification/accessibility requirements at design time for target stores.

## Supporting files

- `templates/ONE_PAGE_GDD.md`, `templates/FEATURE_NOTE.md`
- `references/LEVEL-DESIGN.md` — metrics, gating, pacing, soft-lock checks.
- `references/genres/puzzle.md` — puzzle cartridge (cascades, unique solution, undo, solver checks).

## Definition of done

- [ ] Spec states intent + rules + edge cases + tuning-as-data + playtest hypothesis.
- [ ] Difficulty/balance curve plotted to its end; scaler chosen explicitly.
- [ ] No reachable soft-lock; accessibility alternatives named.
- [ ] Feature index/status updated; spec↔code disagreements flagged.

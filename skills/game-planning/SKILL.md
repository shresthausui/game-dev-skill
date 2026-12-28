---
name: game-planning
description: >
  Turns a rough game idea or an undefined phase into a one-page brief, a cut
  list, and a phased roadmap of small tasks each with acceptance criteria —
  before any code is written. Use to brainstorm a concept, scope an MVP or
  vertical slice, plan a jam entry, define the next phase's tasks, estimate or
  cut scope, or run a phase gate verdict. Not for system/mechanic specifications
  (use game-design) or implementing tasks (use game-development routing).
---

# Game Planning — idea to roadmap, before code

Planning decides *what* gets built and in what order. Output is always a
written brief + phased task list another session can execute without
re-asking the big questions. Playable-first: the smallest playable beat
comes before map/system growth.

## When to use

- New idea (possibly one sentence), jam entry, or "make me a game" brief.
- A roadmap phase is a placeholder (`T4.* add stuff`) and needs real tasks.
- Scope creep, deadline pressure, or a feature needs a keep/cut decision.
- Phase/milestone gate review (ready to advance or not).

**Not this skill:** mechanical specs and balance numbers (`game-design`),
implementation (`gameplay-engineering` etc. via router), verification (`qa`).

## Workflow

### 1. Intake — one round of questions, defaults included

Genre + fantasy ("what does the player *do* feeling like?"), audience/age,
platforms + inputs, session length, goal (jam/hobby/sell/learn), rigor
(from profile). Each question gets a usual answer so "you pick" works.
Vague idea → offer 2–3 one-line pitches first; user picks or mixes.
Record answers verbatim where they matter (their words become the brief).

### 2. One-page brief (template: `templates/GAME_BRIEF.md`)

Pillars (3 max, testable — e.g. "every action reads in <100ms"), core loop
in one line (verb → goal → reward → escalation), first-minute experience,
must-have vs later features, look/sound in one line each, explicit non-goals.
Get sign-off on the brief before roadmap tasks (collaborative protocol).

### 3. Scope to a playable slice

- **MVP loop:** the smallest end-to-end playable loop (start → core verb →
  goal/fail → restart). Everything else is later.
- **Vertical slice:** one polished path through all layers (real art/audio/UI
  on the core loop) — proves the stack and the feel; scope it like a task list.
- **Cut list, written down:** deferred features with the trigger that would
  revive them. Unwritten cuts become creep.

### 4. Prototype-fast when the fun is unproven

Throwaway build answering ONE question ("is this mechanic fun?", "does the
tuning read?"). Isolate it from production code, hardcode freely, timebox
it, and end with a keep/kill verdict + the numbers learned. A prototype that
answers its question at 20% polish beats a polished wrong game. (Jam entries:
same, scoped to the clock + rules read first.)

### 5. Game-loop-lite (idea → playable → refine, capped)

For a whole new game: choose stack → brief → playable loop → then capped
refinement passes (Quick ≤3: controls+retry; Arcade ≤8: challenge/art/sound;
more only by explicit user limit, with time/token stop). Each pass: change
one thing, replay the same seeded/natural run, keep or revert, journal the
verdict in `docs/CURRENT_STATUS.md`/progress notes so a fresh session resumes
from the last good build. Never uncapped autonomous loops.

### 6. Phased roadmap (template: `templates/ROADMAP_PHASE.md`)

Phases = player-visible milestones (prototype → core loop → feel/polish →
content → release), each expanded into **one small task at a time** with:
title, why now, acceptance criteria (observable, testable), layer/files
touched, verification method, status `[ ]/[~]/[x]` per router rules.
Order by feel/dependency impact, not by technical neatness. Only the current
phase is expanded; later phases stay one-line placeholders.

### 7. Phase gate (before advancing)

Verdict per gate: **PASS / CONCERNS / FAIL / NOT ASSESSED** (rank
FAIL > NOT ASSESSED > PASS). Check: gate criteria met with labelled evidence
(see `game-development` CONVENTIONS), blockers listed, cut list updated,
next phase's first task small enough. `NOT ASSESSED` blocks `[x]` claims the
same as FAIL — record the blocker and manual steps instead.

## Estimates and retros (lightweight)

Estimate in task-relative sizes (S/M/L) tied to acceptance criteria, never
fake precision. After a phase: 5-line retro in progress docs (what shipped,
what surprised, what to cut/change) — feeds the next plan, no ceremony beyond.

## Gotchas

- **Plan-shaped fog:** a 30-page plan before anything playable → cause:
  planning substituting for prototyping → fix: brief + prototype-fast first;
  documents earn their existence by decisions they unlock.
- **Placeholder phases:** `T4.*` carried for months → fix: run this skill
  when the previous phase closes; a phase without tasks is not started.
- **Pillars that don't discriminate:** "fun, polished, accessible" fits every
  game → fix: pillars must let you say no to a real feature.
- **Scope by addition:** every review adds a feature → fix: cut list + gate;
  additions swap against the brief, not append.
- **Uncapped loops:** "keep improving" with no pass/time stop → fix: capped
  passes + journal (§5); user limits always win.
- **Estimates as promises:** S/M/L read as dates → state ranges + assumptions.

## Version notes

- Adapted 2026-12-28 from CCGS (brief→prototype→grow, phase gates, rigor) and
  awesome-gamedev workflows (`prototype-fast`, capped game-loop passes).
  No engine assumptions; store/deadline facts (jam rules, platform fees)
  must be re-verified at planning time, not remembered here.

## Supporting files

- `templates/GAME_BRIEF.md` — one-page brief.
- `templates/ROADMAP_PHASE.md` — phase with acceptance-criteria tasks.
- `references/GATES-AND-CUTS.md` — gate checklist, cut-list format, retro template.

## Definition of done

- [ ] Brief signed off (pillars discriminate, non-goals explicit).
- [ ] MVP playable-slice scope + written cut list.
- [ ] Current phase expanded into small tasks with acceptance criteria.
- [ ] Each past gate has a verdict with labelled evidence or NOT ASSESSED + blocker.

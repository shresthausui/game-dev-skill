---
name: qa
description: >
  Runs evidence-based QA and verification for a game: project test gate,
  acceptance-criteria mapping, static/boundary audit, runtime smoke,
  gameplay/UI scenario matrices, bot/seeded playtests, severity-ranked bug
  reports, and gate verdicts (PASS/CONCERNS/FAIL/NOT ASSESSED). Use when
  asked to verify, test, playtest, bug-hunt, or judge whether a task or
  build is done. Not for implementing features (use game-development routing)
  or deep animation feel audits (use gameplay-animation-smoothness); QA
  verifies, it fixes only when explicitly asked, one finding at a time.
---

# Game QA — evidence or it didn't happen

QA proves (with labelled evidence) that the build runs, follows its rules,
and meets acceptance criteria. It never marks work done from code reading
alone, never weakens tests/criteria to get green, and records blockers as
results — NOT ASSESSED beats a comfortable guess.

## When to use

- Task acceptance, regression after a change, playtest/bug hunt, release gate.
- "Is it done/fixed/working?" — answer with evidence or an honest NOT VERIFIED.

**Not this skill:** feature implementation, design decisions, deep feel
audits. Fix only on explicit request, via the §Fix loop.

## Ground rules

1. **Evidence labels** (from `game-development` CONVENTIONS): natural-play /
   seeded-run / debug-run / headless / screenshot / not-assessed. A debug or
   teleported session is never reported as a natural clear.
2. **Boundary respect:** audit the rules↔adapters↔presentation separation
   from the profile; a violated boundary is a finding, not a taste issue.
3. **Target window only** for capture evidence (see animation skill recipes).
4. **Preserve user work:** audit-only by default; no destructive git, no
   drive-by refactors, no new dependencies to make tests pass.
5. **Kids/audience bar from profile:** no fake buttons/TODO-only features;
   controls discoverable; pause/reset/fail states clear and recoverable.

## Workflow

### 1. Scope & criteria

Quote acceptance criteria exactly (roadmap/user). Record commit + working
tree (`git status`), environment, rigor (decides depth). Map criteria →
checklist rows (`references/QA-CHECKLIST.md`); note impossible checks upfront.

### 2. Automated gate (profile commands, exact output recorded)

Run the recorded gate (e.g. Cargo fmt/check/test; npm test/build; Godot
headless checks) + targeted tests for changed rules. Record counts
(`N passed, M failed, K ignored`), distinguish pre-existing third-party
warnings from project failures. Failing gate ⇒ cannot PASS acceptance.

### 3. Static audit

Boundaries (rules purity), state/input gating, reset/restart completeness
(all pending state), button wiring (every control → real action, hidden UI
inert), hygiene (no `todo!`/unimplemented reachable, no per-frame churn,
no unbounded growth), docs-vs-behaviour truthfulness. Use
`references/REVIEWS.md` for the review suite (design/code/balance/asset/
scope/tech-debt) when asked for a review rather than verification.

### 4. Runtime smoke

Launch the real build (release for pacing/visual claims); confirm window,
no panic in logs, clean exit. Exercise changed areas + core loop with real
or approved synthetic input. Window-only captures under the project's
evidence folder; artifacts verified non-empty before citing.

### 5. Scenarios & bot playtests

Run the touched rows of the scenario matrix + core smoke at the rigor level
(minimal: gate + touched path; standard: + matrix for touched systems;
full: + seeded bot runs/perf). Bot/seeded runs follow
`gameplay-engineering` SEEDED-BOTS reporting (seeds, policy, label).

### 6. Verdicts & findings

Per criterion: **PASS / CONCERNS / FAIL / NOT ASSESSED** (NOT ASSESSED ranks
above PASS — it blocks `[x]`). Findings: severity (Critical crash/data-loss ·
High core action/criterion broken · Medium defect with workaround · Low
cosmetic), repro steps, expected vs actual, evidence (label+path or
`file:line`), scope (new vs pre-existing), smallest next step.
Roadmap: `[x]` only gate-green + behaviour verified; `[~]` otherwise.

### 7. Report & handoff

Fill `templates/QA-REPORT.md`; durable standalone passes save to the
project's progress docs. Include gate table, criteria→verdict→evidence,
findings, what must be preserved, blockers/NOT VERIFIED list, next step.
Task-integrated QA updates status docs per `game-development` handoff rules;
audit-only QA changes no code and marks nothing `[x]`.

## Fix loop (only when fixes are requested)

Reproduce → smallest fix in the correct layer → tests → gate → re-run
affected scenarios → before/after evidence → update report. One finding at
a time; never silence failures or loosen criteria/tests without approval.

## Independence (visual-critic pattern)

At standard/full rigor, visual/UI claims get a second pass by a reviewer who
didn't author the change (subagent or human), scoring captures blind to the
author's claims. Self-graded screenshots are CONCERNS at best.

## Gotchas

- **Tests-green theatre:** unit tests pass, runtime panics (query conflicts,
  gating) → fix: smoke-run after every wiring change; tests ≠ behaviour.
- **Debug-session laundering:** teleported clear reported as player-verified →
  fix: evidence labels, natural-play row still owed.
- **Scope-blind regression:** only the changed feature tested → fix: core
  smoke rows always run at minimal rigor.
- **Warning blindness:** real new warnings buried in known noise → fix:
  diff warnings against baseline, list new ones as findings.
- **Screenshot of the wrong window:** evidence shows editor/desktop → fix:
  frontmost verification + window-only capture (§4).
- **Pass by inspection:** `[x]` from reading code → fix: §6 verdict rules.

## Version notes

- Gate commands, capture recipes, and scenario IDs come from the project
  profile/checklist — re-derive per stack (this skill's origin was a
  Rust/Bevy project; its checklist is generalised in `references/`).
  Reviewed 2026-12-28.

## Supporting files

- `references/QA-CHECKLIST.md` — gate, static audit, scenario matrix, evidence rules.
- `references/REVIEWS.md` — design/code/balance/asset/scope/tech-debt review modes.
- `templates/QA-REPORT.md`

## Definition of done

- [ ] Criteria quoted; gate run + recorded; static audit for touched areas done.
- [ ] Runtime smoke + required scenarios run or explicitly NOT ASSESSED with blocker.
- [ ] Every criterion has a verdict + labelled evidence; findings severity-ranked.
- [ ] Report saved/linked; no unsupported pass claims; next step recorded.

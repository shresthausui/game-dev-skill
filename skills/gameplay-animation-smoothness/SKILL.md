---
name: gameplay-animation-smoothness
description: >
  Audits and improves how a game moves and feels: falling/moving/rotating
  actors, landing, clears and rewards, UI transitions, frame pacing, and
  reduced-motion accessibility — for any genre, benchmarked only on feel,
  never on copied assets. Use for animation reviews, juice/polish passes,
  "feels flat/floaty/janky" fixes, or animation acceptance criteria. Not for
  the rules being animated (use gameplay-engineering), input timing itself
  (use input-and-controls), or layout of screens (use game-ui).
---

# Gameplay Animation Smoothness — feel, measured

Evaluate how the game *feels* while it moves. Produce evidence (captures,
frame traces, reproducible observations), a prioritised fix list, and — only
if asked — the fixes, one at a time, presentation layer only. Benchmarks
like Candy Crush calibrate *feel* (snappy, readable, proportional reward);
never copy any game's art, layout, branding, or sounds.

## When to use

- Animation review, polish/juice pass, "is it smooth?" checks.
- Motion for core actions, events, landing, rewards, menus needs design/verify.
- Regression check after gameplay/render/UI changes.

**Not this skill:** pure rules/scoring, static asset creation (`game-art-assets`),
audio design (`game-audio`), screen layout (`game-ui`).

## Ground rules

1. **Logic is authoritative.** Animation never owns collision/scoring/spawning;
   a dropped frame must not change state. Effects animate snapshots.
2. **Audit before changing** unless fixes were asked. One fix at a time.
3. **Measure.** No "looks smoother" without capture/trace/observation.
4. **Clarity beats spectacle**, scaled to audience: short, predictable,
   gentle where the audience needs gentle. Kids-first when the profile says so.
5. **Accessibility gates:** no flashing >3Hz, no mandatory shake/strobe,
   reduced-motion path that still communicates outcomes.
6. **Respect the stack:** presentation layer only; verify engine-version
   animation APIs from the project's pin, not from memory.

## Quality model (score each, with evidence)

Continuity (no pops/teleports) · Coherence (matches physics/grid/state) ·
Responsiveness (input→visible fast) · Readability (player can tell what
happened and why) · Satisfaction (tactile, proportional) · Restraint ·
Consistency (same event, same motion) · Performance (steady frames).

## Workflow

### 1. Load & learn the triggers

Read profile/AGENTS/status + animation-relevant code. Map controls → motion
triggers (move, rotate, drop, land, hit, clear, reward, pause, restart,
menu transitions). Confirm the app runs; note actions needing live input and
plan capture (real play, scripted HID/playtest harness, or labelled debug hook).

### 2. Capture (target window only, always)

Launch the real build (release for pacing claims). Bring the game window
frontmost; verify it (title/process), record only that window — never the
desktop. Verify artifacts exist/non-empty/playable. No capture permission →
record BLOCKED, mark visual claims NOT VERIFIED, give manual steps.
(Platform recipes: `references/CAPTURE.md`.)

### 3. Exercise & inventory

Play a real pass over the scenario matrix (`references/AUDIT-CHECKLIST.md`):
core verbs repeatedly, rewards at each tier, pause/resume, restart, resize,
focus change. Inventory every animation: trigger, what moves, duration,
easing, blocks-input?, owner file, evidence.

### 4. Static audit (common causes)

Direct transform/colour writes from state (snap), animations blocking input
or state changes, phase math on raw elapsed (jumps after pause), values not
scaled by delta (frame-rate dependent), two systems writing one property,
per-frame spawn/layout churn, missing cancellation (stacked tweens),
logic waiting on animation completion.

### 5. Review evidence & measure

Slow-motion/frame-step the captures; measure durations, input→visible
latency, frame-time p95/spikes (temporary probe, removed after). Feedback
tiers from the juice model (small/medium/large bundles — `references/RUBRIC.md`):
proportional trauma/particles/hit-stop per event size; hit-stop & strong
shake reserved for large tiers, decaying on real time, never blocking input
buffers, always returning exactly to rest.

### 6. Score, report, backlog

Score with `references/RUBRIC.md` (hard gates first, then weighted areas;
every score needs ≥1 evidence item + confidence). Report via
`templates/ANIMATION-AUDIT.md`: scorecard, findings (severity, repro,
expected vs actual, audience impact, suggested fix, effort), what works and
must be preserved, prioritised Now/Next/Later tasks with acceptance criteria.
Tasks follow the project's existing system (roadmap/progress docs) — no parallel tracker.

### 7. Implement only if asked

Smallest presentation-layer change per finding; preserve grid/physics
alignment and input responsiveness; tests for any logic-adjacent change;
re-capture the same scenario before/after; run the project gate.

## Quantitative targets (tune per profile/audience, record deviations)

| Metric | Target |
| --- | --- |
| Frame rate / p95 frame time | 60 fps / ≤16.7ms on reference device |
| Spikes during peak effects | none >33ms |
| Input→visible response | ≤100ms (aim ≤50ms) |
| Core action visuals (move/rotate) | respond immediately; tween 60–100ms if any |
| Impact/landing feedback | ≤120ms, no added gameplay delay |
| Reward celebration | 180–450ms by tier, non-blocking input |
| Screen transitions | 150–300ms |
| Flashing | ≤3Hz, no full-screen strobe |

## Gotchas

- **Juice on the body, not a visual pivot:** symptom collision/aim desync →
  cause: effects transform the physics/visual owner → fix: shake camera
  offset or a visual-only child; collision unchanged.
- **Hit-stop never ends:** symptom frozen game → cause: timer scaled by the
  frozen clock → fix: real-time deadline, restore pre-effect speed, one owner.
- **Effect never returns to rest:** scale/offset drift → fix: snap to rest
  value at effect end; assert in headless check.
- **Blocking celebrations:** input eaten by a 1s reward animation → fix:
  buffer input through freezes; keep freezes ≲150ms, celebrations skippable.
- **Random-per-frame shake:** static buzz → fix: noise/summed sines under
  decaying trauma, strength-scaled, reducible to 0 without losing meaning.
- **Layout-property animation:** jank from reflow → fix: transform/opacity
  paths; measure first (engine UI varies by version).

## Version notes

- Targets/tiers adapted 2026-12-28 from awesome-gamedev `game-feel` discipline
  (trauma tiers, real-time decay) generalised to all genres, plus this suite's
  origin rubric (kids-first gates retained when profile requires). Engine
  tween/timer APIs: verify against pinned version (see project adapter).

## Supporting files

- `references/RUBRIC.md` — gates, areas/weights, bands, feedback tiers.
- `references/AUDIT-CHECKLIST.md` — per-area observation + scenario matrix.
- `references/CAPTURE.md` — window-only capture recipes (macOS + generic).
- `templates/ANIMATION-AUDIT.md` — report + task format.

## Definition of done

- [ ] All in-scope animations inventoried with evidence; gates checked.
- [ ] Scores backed by captures/measurements; unverified claims labelled.
- [ ] Backlog prioritised by impact/effort with acceptance criteria.
- [ ] If code changed: gate green + before/after captures compared.

# Animation Audit Checklist

> Generalised 2026-12-28 from a falling-block project's rubric. Terms like board/clear map to your genre's core actors/events; scenario IDs (S13…) resolve in AUDIT-CHECKLIST.md. Re-verify weights/targets against your profile.


Use with `SKILL.md`. For every item, record: observation, evidence (timestamp, frame number, or file:line), verdict, and severity if it fails.

## Contents

Gates/areas and checklist sections below — jump by heading.

## How to observe

- Capture at 60 fps minimum; 120 fps for frame stepping. Review at 0.25× and frame-by-frame.
- Test both debug and release builds. Use release for frame-pacing conclusions.
- Test at 1280×720 and one resized window. Note the display refresh rate.
- Test the default difficulty. If Young Players is selectable, test it too.
- Record the piece sequence when randomness matters. If you add a temporary seed or debug board, remove it before committing.
- Separate *visual* defects from *logic* defects. A visual bug that does not change state is usually a view-layer fix.

## Scenario matrix

| ID | Scenario | What to watch |
| --- | --- | --- |
| S1 | Cold start → main menu → PLAY | first-frame pop, transition, input readiness |
| S2 | Idle fall for 15 s at level 1 | cadence, spawn, ghost, top-out |
| S3 | Single left/right taps ×10 | latency, one-cell-per-tap, overshoot |
| S4 | Hold left/right for 2 s | repeat/DAS, stutter, stuck input |
| S5 | Rotate 4× CW at spawn, left wall, right wall, floor | clarity, kicks, flicker |
| S6 | Rotate into a narrow well | overlap, snap, illegal state |
| S7 | Soft-drop tap, hold, release, re-press | speed, score, burst, lock |
| S8 | Hard drop from top, mid, near floor | snap, trail, impact, lock |
| S9 | Hold empty → hold swap → double-hold | swap feedback, rejection clarity |
| S10 | Single / double / triple / Tetris | clear readability, reward, timing |
| S11 | Back-to-back clears and combo 2–5 | escalation, overlap, score pop |
| S12 | Reach level 2 | level-up feedback, pacing |
| S13 | Pause during fall, lock delay, clear, feedback; resume | freeze, resume, timer jump |
| S14 | Top-out → game over → restart → main menu | gentleness, transition, reset |
| S15 | Hover/press/release every button; rapid clicks | feedback, double actions, stuck state |
| S16 | Resize during fall and during a clear | layout jump, sprite scale, alignment |
| S17 | Focus loss/regain | auto-pause, input latch, timer jump |
| S18 | Reduced-motion mode (if present) | essential feedback remains, no shake |

## A. Falling block animations

**Observe**

- Gravity cadence at level 1 and high level; soft drop; hard drop.
- Whether the active piece is always centered in its grid cell.
- Ghost position and visibility.
- Spawn: does the piece appear cleanly or pop inside the stack?
- Multi-row catch-up at low frame rate.
- Z-order: active above locked, ghost below active, grid below both.
- Flicker when a piece locks and the next spawns.

**Pass criteria**

- Motion is either visually continuous or cleanly quantized to the grid.
- No sub-pixel shimmer, no half-cell resting positions.
- Soft drop is immediate and does not award phantom points.
- Hard drop reaches the ghost position immediately; impact is cosmetic only.
- Ghost is stable and never overlaps the active piece.
- No unexpected jumps, flicker, or teleporting.
- Spawn is readable and never hidden under existing blocks.

**Common defects**

- `sync_board_view` assigns `Transform` directly, so the piece jumps one cell per gravity step.
- Gravity loop catches up multiple rows in one frame after a hitch, producing a teleport.
- Active sprite drawn under locked sprites or ghost drawn above active.
- Ghost and active both visible at the same cells near the floor.
- Spawn happens during clear effects and is visually lost.
- Resize changes cell size but not every sprite's position in the same frame.

**Tests**

- S2, S7, S8, S16.
- If possible, simulate a 20–30 fps frame for 2 s and observe catch-up.

**Evidence**

- 120 fps clip of fall, soft drop, hard drop, and spawn; note frame numbers.
- Frame log for catch-up behavior.

## B. Block movement and rotation

**Observe**

- Key-down to first visible movement.
- Single tap vs held direction.
- Rapid alternating taps.
- Rotation clarity: does the shape read immediately?
- Wall kicks and floor kicks: is the offset visible or confusing?
- Movement during lock delay.
- Hold swap: does the new piece appear clearly?
- Repeated rotation at a wall; repeated hold.
- Any double-move, skipped cell, or overlap.

**Pass criteria**

- Visible response ≤ 100 ms (target ≤ 50 ms).
- One tap = one cell; no double moves.
- Repeated input does not glitch, stack tweens, or move through blocks.
- Rotation is instantaneous or smoothly animated, with a clear final orientation.
- Wall kicks are readable; the piece never appears inside a block.
- Hold swap has a clear visual handoff.
- If lock-delay movement is allowed, it feels forgiving and does not extend indefinitely.

**Common defects**

- `just_pressed` only: holding a direction never repeats (no DAS/ARR).
- Movement blocked in `Phase::Locking`, so the piece feels stuck before locking.
- Instant cell snap with no ease; rapid taps look like teleporting.
- Rotation has no visual cue; T/L/J flips are hard to read.
- Multiple events processed in one frame cause a double move.
- A tween retargets late and lags one cell behind input.
- Hold swap shows the new piece before the old one disappears.

**Tests**

- S3, S4, S5, S6, S9, S13.
- Tap 10 times in 1 s; hold for 2 s; alternate left/right rapidly.

**Evidence**

- Input log or capture with visible key presses; frame counts.

## C. Line-clearing animations (highest priority)

**Observe**

- What happens on the frame the line completes.
- Whether cleared rows are identifiable before they vanish.
- Flash, glow, scale, fade, particles, and sound-ready beats.
- Collapse of rows above: smooth or instant jump.
- Board state after the animation: does it match the model?
- Multi-line escalation: 1 vs 2 vs 3 vs 4 rows.
- Combo and score feedback.
- New piece spawn timing relative to the effect.
- Pause/resize during a clear.
- Input during and after the clear.

**Pass criteria**

- Cleared rows visibly flash/scale/fade or otherwise read as removed.
- Above rows settle without a jarring jump.
- Total clear sequence 180–350 ms (Tetris ≤ 450 ms).
- Multi-line clears feel more rewarding than singles.
- Board matches the model immediately after the visual sequence.
- No softlock, no lost input, no double spawn.
- Effects clarify the clear; they do not obscure the board.
- New piece is readable when control returns.

**Common defects**

- Board clears instantly; rows disappear with no effect.
- A `clear_animation` timer squashes the wrong entity (e.g., the new active piece).
- Cleared rows and collapse happen in the same frame; the eye cannot follow.
- Particles cover the board or the next piece.
- Clear effect blocks input or spawns the next piece in the middle of the effect.
- Multi-line uses the same intensity as a single line.
- `pending_clear_lines` is populated but never consumed.
- Pause during clear leaves a timer or overlay stuck.

**Suggested frame budget**

| Time | Beat |
| --- | --- |
| 0 ms | Lock; snapshot cleared cells; logic clears and scores |
| 0–60 ms | Cleared rows flash white/bright, slight scale-up |
| 60–220 ms | Fade/scale out; particles/glow peak |
| 120–260 ms | Rows above settle into new positions |
| 220–350 ms | Cleanup; next piece clearly readable |
| Multi-line | Add ~20 ms per extra row, cap 450 ms |

**Tests**

- S10, S11, S13, S16.
- Clear 1, 2, 3, and 4 rows; clear with blocks above; clear at the top; clear on the same frame as game over.
- Pause at 50 ms into the effect, wait, resume.

**Evidence**

- 120 fps clip, frame-by-frame; before/after board screenshot; frame log.

## D. Landing and locking

**Observe**

- The moment a piece can no longer fall.
- Lock delay length and whether the player can still move/rotate.
- Squash, bounce, glow, dust, or impact feedback.
- Hard-drop impact vs gentle landing.
- Overlap with line-clear effects.
- Repeated fast locks.
- Lock during pause or resize.
- Whether feedback delays the next piece.

**Pass criteria**

- Landing has subtle, satisfying feedback (80–150 ms) without extending the lock delay.
- Hard drop has a slightly stronger impact than gravity landing.
- Effects are anchored to the landing cells, not the screen origin.
- No overlapping or conflicting animations.
- Next piece spawns on time; gameplay is not delayed.
- Feedback is gentle enough for children.

**Common defects**

- No landing feedback at all.
- Feedback applied to the next piece instead of the locked piece.
- Squash/bounce extends the lock delay or blocks input.
- Hard drop has no impact and feels weightless.
- Clear and landing effects fire together and fight.
- Lock feedback continues after the piece is gone.

**Tests**

- S7, S8, S13.
- Drop from max height, near floor, during soft drop, and immediately after a clear.

**Evidence**

- 120 fps clip; lock-delay timing; frame numbers.

## E. Game feedback animations

**Observe**

- Score increment: instant text change, count-up, pop, or none.
- Combo: appearance, escalation, duration, placement.
- Level-up: effect, duration, whether it blocks play.
- Achievement/celebration: presence, restraint, clarity.
- Game over: transition, tone, summary readability.
- Pause/resume: overlay transition, input freeze, resume readiness.
- Buttons: hover, press, release, disabled state.
- Feedback text: placement, float, fade, scale, overlap.

**Pass criteria**

- Score changes are noticeable without staring at the HUD.
- Combo feedback escalates but does not overwhelm.
- Level-up is celebratory and short (≤ 1.2 s), non-blocking.
- Game over is gentle and readable; restart is obvious.
- Pause/resume is clear and does not lose input.
- Buttons respond within one frame and settle smoothly.
- Feedback appears near the action or the relevant HUD value.

**Common defects**

- HUD text is the only feedback; no pop or emphasis.
- Feedback text spawns at the world origin, far from the action.
- Text floats forever or disappears abruptly.
- Combo text is static in the HUD; no escalation.
- Level-up has no effect.
- Game over/pause overlays appear instantly with no transition.
- Button color snaps; no press/release feel.
- Rapid clicks trigger duplicate actions.

**Tests**

- S10, S11, S12, S13, S14, S15.

**Evidence**

- Capture of score/combo/level/game-over/pause; button interaction capture.

## F. UI and menu animations

**Observe**

- Main menu entrance and exit.
- Menu → play, play → pause, pause → resume, game over → restart/menu.
- Modal entrance/exit: fade, scale, slide, or instant.
- Button hover/press/release; focus/keyboard navigation.
- Mascot idle motion.
- Text readability during motion.
- Window resize and focus loss.
- Transition input blocking: too long, too short, or stuck.

**Pass criteria**

- Screen transitions 150–300 ms, with the state change at a sensible midpoint.
- No layout jank, text reflow, or flicker.
- Input is blocked only during the transition and is ready immediately after.
- Buttons have clear hover/press/release states and do not move surrounding layout.
- Mascot motion is smooth, subtle, and does not reflow the menu every frame.
- Resize keeps text and buttons readable.
- Focus loss pauses or safely freezes gameplay.

**Common defects**

- `Visibility` toggles instantly; no transition.
- Full-screen overlay appears with no fade.
- Button colors snap; no press scale/offset.
- Mascot animates `margin`, forcing layout reflow each frame.
- Transition blocks input for too long or never releases.
- Resize during a transition leaves elements misaligned.
- Focus loss lets the game continue unseen.

**Tests**

- S1, S13, S14, S15, S16, S17.

**Evidence**

- Capture of every screen transition; resize/focus notes.

## G. Performance and frame pacing

**Observe**

- FPS and frame time during idle, fall, clear, and menus.
- p50/p95/p99 frame time; spikes > 16.7 ms and > 33 ms.
- Entity count and spawn/despawn churn.
- Per-frame allocations (especially string formatting).
- UI layout reflow (margin/width/height changes).
- Particle count and draw calls.
- Debug vs release build.

**Pass criteria**

- 60 fps stable on the reference machine.
- p95 ≤ 16.7 ms; no spikes > 33 ms during clears.
- Stable entity count during idle play.
- No per-frame allocation storms.
- Particle count capped (150–300 live).
- Release build measured for final conclusions.

**Common defects**

- HUD string reformatted every frame.
- Mascot margin animation reflows the menu.
- Feedback text spawns/despawns rapidly without pooling.
- Unbounded particles.
- Measuring only the debug build.
- Frame spikes on the first clear due to asset/texture creation.

**Tests**

- 60 s idle; 60 s repeated clears; 60 s menu; resize; release build.

**Evidence**

- Frame log with p50/p95/p99 and spike counts; capture.

## H. Accessibility and kids-first gates

**Observe**

- Flashing frequency and intensity.
- Screen shake, zoom, and camera motion.
- Color-only feedback.
- Contrast and text size.
- Duration of forced animations.
- Failure tone and game-over messaging.
- Reduced-motion path.
- Overstimulation: overlapping particles, sounds, and text.

**Pass criteria**

- No flashing above 3 Hz; no full-screen strobe.
- No mandatory shake or zoom.
- Color is never the only cue.
- Text is readable at the target window size.
- Essential feedback remains in reduced-motion mode.
- Game over is warm and encouraging.
- No long forced animation before control returns.

**Common defects**

- Rapid white flashes on clears.
- Full-screen shake on hard drop.
- Color-only line-clear feedback.
- Tiny HUD text at small window sizes.
- Punishing game-over copy or sound.
- No reduced-motion path.

**Tests**

- Review captures at 0.25×; toggle reduced motion if available; test a small window; simulate color-vision deficiency if tools are available.

**Evidence**

- Notes and captures; list of gate pass/fail/conditional.

## Reporting reminders

- Distinguish **blocker**, **high**, **medium**, **low**, and **delight** findings.
- Every finding needs a repro and evidence.
- Record what works; do not let a fix regress it.
- If you cannot verify visually, mark the item unverified and say why.
- Do not score a 5 without responsiveness, readability, consistency, restraint, and performance all holding up.

# Animation Scoring Rubric

> Generalised 2026-12-28 from a falling-block project's rubric. Terms like board/clear map to your genre's core actors/events; scenario IDs (S13…) resolve in AUDIT-CHECKLIST.md. Re-verify weights/targets against your profile.


Use this rubric with `SKILL.md` and `AUDIT-CHECKLIST.md`. Check gates first, then score areas A–G, then compute the weighted result. Every score needs evidence.

## Contents

Gates/areas and checklist sections below — jump by heading.

## 1. Hard gates

A gate is **pass**, **conditional**, or **fail**. Any release-blocking failure means the overall status is **Not ready**, regardless of the weighted score. Conditional gates may be open during a prototype but must close before release.

| Gate | Release-blocking | Pass condition | Evidence |
| --- | --- | --- | --- |
| G1. Logic independence | Yes | No game rule, collision, score, spawn, or state transition depends on an animation finishing. | Code trace + pause/clear tests |
| G2. Board coherence | Yes | Visual board matches the model after every animation, including pause, resize, and clear. | Before/after screenshots + state check |
| G3. No softlock | Yes | Pause/resume, clear, game over, restart, and menu transitions always resolve. | Scenario S13/S14 |
| G4. Input responsiveness | Yes | Input-to-visible response ≤ 100 ms in normal play; no dropped or stuck input. | 120/240 fps capture or timestamp log |
| G5. Frame pacing | Yes | 60 fps target on the reference machine; p95 ≤ 16.7 ms; no spike > 33 ms during clears. | Release-build frame log |
| G6. Motion safety | Yes | No flashing above 3 Hz; no full-screen strobe; no mandatory shake. | 0.25× capture review |
| G7. Cancellation | Yes | Repeated triggers replace/reset cleanly; no stacked tweens, duplicate effects, or orphan entities. | Spam tests |
| G8. State transitions | Yes | Pause/resume/game over/restart never wait on cosmetic animation; UI never gets stuck. | Scenario S13/S14/S15 |
| G9. Reduced motion | Conditional | A reduced-motion path exists, or is scheduled before release, and defaults are safe. | Settings/code + capture |
| G10. Color independence | Conditional | Essential feedback is not conveyed by color alone. | Capture + design review |

## 2. Area anchors

Use whole or half points. A 5 requires all five qualities: responsiveness, readability, consistency, restraint, and performance. Do not award a 5 for spectacle alone.

### A. Falling blocks — weight 15%

| Score | Anchor |
| ---: | --- |
| 5 | Motion is continuous or cleanly quantized; always grid-aligned; soft/hard drop feel immediate; no flicker, jumps, or teleporting; ghost is stable; spawn is readable; holds 60 fps. |
| 4 | Minor cadence harshness or a rare sub-frame hitch; no functional issue. |
| 3 | Functional but visibly choppy; pieces snap cell-to-cell with no smoothing; occasional multi-row catch-up; ghost usable. |
| 2 | Frequent stutter or teleporting; ghost/active overlap; spawn pops into the stack. |
| 1 | Broken, desynced, or unplayable. |

### B. Movement and rotation — weight 15%

| Score | Anchor |
| ---: | --- |
| 5 | ≤ 50 ms visible response; 60–100 ms eased slide or crisp snap; rotation is instantly readable; repeated input never glitches; wall kicks read clearly; lock-delay movement feels fair. |
| 4 | ≤ 100 ms; minor snap or repeat roughness; rotation mostly clear. |
| 3 | Instant cell snap; holding a direction does not repeat; rotation has little visual cue; lock-delay movement blocked but usable. |
| 2 | Laggy or double-moving; repeated input causes overlap/jumps; rotation is confusing. |
| 1 | Unresponsive or glitchy. |

### C. Line clearing — weight 25%

| Score | Anchor |
| ---: | --- |
| 5 | 180–350 ms sequence; cleared rows flash/scale/fade; particles/glow clarify; rows above settle; multi-line escalates proportionally; board matches the model; no softlock; control returns cleanly. |
| 4 | One polish layer missing (e.g., no particles) or slightly long, but clear and satisfying. |
| 3 | Rows disappear instantly; a timer squashes something unrelated; no multi-line escalation; the board snaps. |
| 2 | Jarring collapse; effects obscure the board; input blocked too long; new piece lost in the effect. |
| 1 | Softlock, desync, or broken clear. |

### D. Landing and locking — weight 15%

| Score | Anchor |
| ---: | --- |
| 5 | 80–150 ms squash/bounce/glow anchored to the landing cells; hard drop has a stronger but brief impact; no added lock delay; no conflicting effects. |
| 4 | Subtle feedback with minor timing or placement issues. |
| 3 | No landing feedback; lock is silent; hard drop snaps with no weight. |
| 2 | Feedback delays play or fights the clear effect; duplicate effects. |
| 1 | Broken or missing lock feedback that affects state. |

### E. Game feedback — weight 10%

| Score | Anchor |
| ---: | --- |
| 5 | Score pops/counts; combo escalates; level-up celebrates briefly; game over is gentle; pause/resume is smooth; buttons respond; feedback appears near the action. |
| 4 | Most feedback present; one or two minor gaps. |
| 3 | HUD text updates only; combo is static; level-up has no effect; game over/pause are instant. |
| 2 | Feedback is distracting, misplaced, or inconsistent. |
| 1 | Missing or broken feedback. |

### F. UI and menu — weight 10%

| Score | Anchor |
| ---: | --- |
| 5 | 150–300 ms screen transitions; modals enter/exit; buttons have hover/press/release; no layout jank; text stays readable; resize/focus are safe. |
| 4 | Minor transition or button roughness; no usability issue. |
| 3 | Instant `Visibility` toggles; color-only buttons; mascot or layout reflow; usable. |
| 2 | Janky transitions, long input blocks, or misalignment on resize. |
| 1 | Broken or stuck UI. |

### G. Frame pacing — weight 10%

| Score | Anchor |
| ---: | --- |
| 5 | 60 fps stable; p95 ≤ 16.7 ms; no spikes > 33 ms; stable entity count; capped particles; no per-frame allocation storms. |
| 4 | Occasional spike < 50 ms; otherwise stable. |
| 3 | Dips during clears; p95 > 16.7 ms; measurable churn. |
| 2 | Frequent stutter or frame spikes. |
| 1 | Unplayable frame rate. |

## 3. Weighted score

```text
overall = A×0.15 + B×0.15 + C×0.25 + D×0.15 + E×0.10 + F×0.10 + G×0.10
```

Example: A=4.0, B=3.0, C=3.0, D=3.0, E=3.0, F=3.0, G=4.0

```text
0.60 + 0.45 + 0.75 + 0.45 + 0.30 + 0.30 + 0.40 = 3.25
```

Status: **Playable but needs polish** (3.0–3.79), assuming all release-blocking gates pass.

## 4. Bands

| Weighted score | Band | Meaning |
| ---: | --- | --- |
| 4.50–5.00 | Benchmark quality | Candy Crush-caliber feel; ship-ready polish. |
| 3.80–4.49 | Polished | Ship-ready with minor polish gaps. |
| 3.00–3.79 | Playable, needs polish | Functional and fun; noticeable roughness. |
| 2.00–2.99 | Rough | Distracting defects; core feel needs work. |
| < 2.00 | Not acceptable | Broken or unplayable. |

If a release-blocking gate fails, report **Not ready** even if the weighted score is high. Show the score and the gate failure separately.

## 5. Severity

| Severity | Definition | Examples |
| --- | --- | --- |
| Blocker | Prevents play, loses input/state, or fails a release gate. | Softlock after clear; board desync; stuck pause; > 33 ms spikes every clear. |
| High | Core-loop animation is visibly janky or confusing. | Teleporting fall; instant line clear; > 100 ms input lag; no landing feedback. |
| Medium | Secondary feedback or UI polish is missing. | No score pop; instant menu transition; color-only buttons. |
| Low | Minor timing/easing/placement issue. | Feedback text 20 px off; hover settles 20 ms late. |
| Delight | Optional enhancement beyond the quality bar. | Mascot reaction; extra particle flourish; rare celebration. |

## 6. Confidence

- **High:** capture + frame log + code trace agree.
- **Medium:** capture or code trace alone, with a clear repro.
- **Low:** static inspection only, or visual verification blocked.

State the confidence next to every score. Low-confidence scores should not drive large rewrites.

## 7. Benchmark calibration

Candy Crush is a feel reference, not an art reference.

| Score | Calibration |
| ---: | --- |
| 5 | Comparable to Candy Crush in responsiveness, clarity, satisfaction, consistency, and restraint. |
| 4 | Polished indie game; close, with a few rough edges. |
| 3 | Functional prototype; the mechanic reads but the polish is missing. |
| 2 | Rough; players notice the jank before the gameplay. |
| 1 | Broken; animation interferes with play. |

Do not award a 5 for particle count, screen shake, or length. A 5 is calm, readable, and responsive first.

## 8. Re-audit rules

- Keep the previous report and compare area scores.
- Mark each finding fixed / improved / unchanged / regressed.
- Re-run the same scenarios and hardware; note any changes.
- A fix that raises one area but lowers another is not complete.
- Do not close a gate without evidence.
